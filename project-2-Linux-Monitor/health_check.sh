#!/bin/bash
LOG_FILE="$HOME/server_health.log"
TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")
CPU_LOAD=$(uptime | awk -F'load average:' '{ print $2 }' | xargs)
MEM_USAGE=$(free -m | awk 'NR==2{printf "%s/%sMB (%.2f%%)", $3,$2,$3*100/$2 }')
DISK_USAGE=$(df -h / | awk 'NR==2{print $5}')
NGINX_STATUS=$(systemctl is-active nginx)
SSH_STATUS=$(systemctl is-active ssh)

echo "[$TIMESTAMP] | CPU Load: $CPU_LOAD | RAM: $MEM_USAGE | Disk: $DISK_USAGE | Nginx: $NGINX_STATUS | SSH: $SSH_STATUS" >> "$LOG_FILE"
