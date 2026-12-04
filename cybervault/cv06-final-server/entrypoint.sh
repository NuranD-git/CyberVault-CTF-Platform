#!/bin/sh
set -eu
: "${CV06_LAB_PASSWORD:?Set a fresh, lab-only password}"
printf '%s\n' "analyst:${CV06_LAB_PASSWORD}" | chpasswd
unset CV06_LAB_PASSWORD
exec /usr/sbin/sshd -D
