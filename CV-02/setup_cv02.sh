#!/bin/bash
# CV-02 Network Trail: setup on a fresh Ubuntu Server 22.04
# Usage: sudo ./setup_cv02.sh 'CV{flag_value}'
set -e
FLAG="$1"
[ -z "$FLAG" ] && { echo "Usage: sudo $0 'CV{flag}'"; exit 1; }
BIND_IP="${CV02_BIND_IP:-127.0.0.1}"
python3 - "$BIND_IP" <<'PY'
import ipaddress, sys
ip = ipaddress.IPv4Address(sys.argv[1])
if not (ip.is_loopback or any(ip in ipaddress.IPv4Network(n) for n in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16"))):
    raise SystemExit("Use loopback or a verified isolated lab IPv4 address")
PY
hostnamectl set-hostname fileserver-02
sed -i 's/^127.0.1.1.*/127.0.1.1 fileserver-02/' /etc/hosts
apt update && apt install -y vsftpd
cp /etc/vsftpd.conf /etc/vsftpd.conf.bak
cp "$(dirname "$0")/vsftpd.conf" /etc/vsftpd.conf
sed -i "s/^listen_address=.*/listen_address=$BIND_IP/" /etc/vsftpd.conf
mkdir -p /srv/ftp
echo "$FLAG" > /srv/ftp/flag.txt
chmod 755 /srv/ftp
chmod 644 /srv/ftp/flag.txt
systemctl enable --now vsftpd
systemctl disable --now ssh 2>/dev/null || true
echo "CV-02 ready: anonymous FTP on port 21, SSH off."
