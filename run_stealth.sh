#!/bin/bash
echo "🥷 Iniciando en modo stealth..."
nohup python3 keylogger_pro.py > /dev/null 2>&1 &
echo "✅ Keylogger ejecutándose en background"
echo "🔍 PID: $!"
