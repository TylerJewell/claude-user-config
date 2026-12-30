#!/usr/bin/env bash
# Optional for a fresh, dedicated Ubuntu station. Run as the SSH user.
set -euo pipefail
cd "$(dirname "$0")"
if systemctl is-active --quiet feedback-stop.timer || systemctl is-enabled --quiet feedback-stop.timer 2>/dev/null; then
  echo 'Existing feedback-stop timer detected. Use "timer": "feedback-stop" in the laptop config.'
  exit 1
fi
if [[ $(id -u) == 0 ]]; then
  echo 'Run as the workstation user with sudo privileges.'
  exit 1
fi
sudo install -o root -g root -m 0644 worker.py /usr/local/sbin/dev-station.py
sudo tee /etc/tmpfiles.d/dev-station.conf >/dev/null <<EOF
d /run/dev-station 0755 root root -
f /run/dev-station/last-use 0600 $(id -un) $(id -gn) -
EOF
sudo systemd-tmpfiles --create /etc/tmpfiles.d/dev-station.conf
touch /run/dev-station/last-use
sudo tee /etc/systemd/system/dev-station.service >/dev/null <<'EOF'
[Unit]
Description=Stop the dedicated workstation after 30 idle minutes
[Service]
Type=oneshot
ExecStart=/usr/bin/python3 -I /usr/local/sbin/dev-station.py --idle
EOF
sudo tee /etc/systemd/system/dev-station.timer >/dev/null <<'EOF'
[Unit]
Description=Check the workstation activity file once per minute
[Timer]
OnBootSec=60
OnUnitActiveSec=60
AccuracySec=1
[Install]
WantedBy=timers.target
EOF
sudo systemctl daemon-reload
sudo systemctl enable --now dev-station.timer
systemctl is-active dev-station.timer
