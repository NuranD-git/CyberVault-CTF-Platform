"""Offline control-plane tests. No sockets, Docker or vulnerable service execution."""
import importlib.util
import os
from pathlib import Path
import secrets
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]

class ControlPlaneTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.env = patch.dict(os.environ, {"FLASK_SECRET_KEY": secrets.token_hex(32)})
        self.env.start()
        self.addCleanup(self.env.stop)
        spec = importlib.util.spec_from_file_location("cybervault_control", ROOT / "app.py")
        self.module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.module)
        self.module.DB_PATH = str(Path(self.tmp.name) / "test.db")
        self.module.app.config.update(TESTING=True)
        self.module.init_db()
        self.client = self.module.app.test_client()

    def register(self, username="test-participant"):
        return self.client.post("/register", data={"username": username, "password": "local-test-only"}, follow_redirects=True)

    def login(self):
        self.register()
        return self.client.post("/login", data={"username":"test-participant","password":"local-test-only"}, follow_redirects=True)

    def db(self, query, args=()):
        with sqlite3.connect(self.module.DB_PATH) as conn:
            return conn.execute(query, args).fetchall()

    def flag(self, stage):
        return self.db("SELECT flag FROM challenges WHERE id=?", (stage,))[0][0]

    def solve(self, stage):
        return self.client.post(f"/submit/{stage}", data={"flag": self.flag(stage)}, follow_redirects=True)

    def score(self):
        return self.db("SELECT score FROM users WHERE username=?", ("test-participant",))[0][0]

    def test_seed_idempotent(self):
        self.module.init_db()
        self.assertEqual(self.db("SELECT COUNT(*) FROM challenges")[0][0], 6)

    def test_unauthenticated_routes(self):
        for path in ("/", "/scoreboard", "/download/1"):
            with self.subTest(path=path):
                self.assertEqual(self.client.get(path).status_code, 302)
        self.assertEqual(self.client.post("/submit/1", data={"flag":"wrong"}).status_code, 302)
        self.assertEqual(self.client.post("/hint/1").status_code, 302)

    def test_registration_password_hash_and_duplicate(self):
        self.register()
        self.register()
        rows = self.db("SELECT password_hash FROM users")
        self.assertEqual(len(rows), 1)
        self.assertNotEqual(rows[0][0], "local-test-only")
        self.assertTrue(self.module.check_password_hash(rows[0][0], "local-test-only"))

    def test_invalid_and_valid_login_logout(self):
        self.register()
        self.client.post("/login", data={"username":"test-participant","password":"wrong"})
        with self.client.session_transaction() as sess:
            self.assertNotIn("user_id", sess)
        response = self.client.post("/login", data={"username":"test-participant","password":"local-test-only"})
        self.assertEqual(response.status_code, 302)
        with self.client.session_transaction() as sess:
            self.assertIn("user_id", sess)
        self.client.get("/logout")
        with self.client.session_transaction() as sess:
            self.assertNotIn("user_id", sess)

    def test_initial_stage_and_locked_stage(self):
        response = self.login()
        self.assertIn(b"CV-01", response.data)
        self.assertNotIn(b"CV-02", response.data)
        self.solve(2)
        self.assertEqual(self.db("SELECT COUNT(*) FROM solves")[0][0], 0)
        self.assertEqual(self.score(), 20)

    def test_wrong_correct_duplicate_and_progression(self):
        self.login()
        self.client.post("/submit/1", data={"flag":"wrong"})
        self.assertEqual(self.score(), 20)
        response = self.solve(1)
        self.assertIn(b"CV-02", response.data)
        self.assertEqual(self.score(), 120)
        self.solve(1)
        self.assertEqual(self.score(), 120)
        self.assertEqual(self.db("SELECT COUNT(*) FROM solves")[0][0], 1)

    def test_hint_cost_and_duplicate(self):
        self.login()
        self.client.post("/hint/2")
        self.assertEqual(self.score(), 20)
        self.client.post("/hint/1")
        self.assertEqual(self.score(), 0)
        self.client.post("/hint/1")
        self.assertEqual(self.score(), 0)
        self.assertEqual(self.db("SELECT COUNT(*) FROM hints_used")[0][0], 1)

    def test_scoreboard(self):
        self.login()
        response = self.client.get("/scoreboard")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"test-participant", response.data)

    def test_artifacts_private_and_available(self):
        self.assertEqual(self.client.get("/static/challenge-files/nexacore_office.jpg").status_code, 404)
        self.login()
        response = self.client.get("/download/1")
        self.assertEqual(response.status_code, 200)
        self.assertIn("attachment", response.headers["Content-Disposition"])
        response.close()
        self.assertEqual(self.client.get("/download/4").status_code, 302)

    def test_missing_cv05_asset_handled(self):
        self.login()
        # Seed prerequisite state directly to test missing-file handling only.
        # This is not a gameplay or challenge-solution test.
        with sqlite3.connect(self.module.DB_PATH) as conn:
            uid = conn.execute("SELECT id FROM users").fetchone()[0]
            conn.executemany("INSERT INTO solves(user_id, challenge_id) VALUES (?,?)", [(uid, x) for x in range(1,5)])
        response = self.client.get("/download/5", follow_redirects=True)
        self.assertIn(b"optional challenge artifact is not included", response.data)

if __name__ == "__main__":
    unittest.main()
