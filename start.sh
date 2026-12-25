#!/usr/bin/env bash
echo "Starting Clone Mind Local Agent..."
export OLLAMA_ORIGINS="*"

if command -v xdg-open >/dev/null; then
  xdg-open index.html
elif command -v open >/dev/null; then
  open index.html
fi

if command -v python3 >/dev/null; then
  echo "Python3 detected. Launching CLI agent..."
  python3 agent.py
else
  echo "Python3 not found. Use the opened browser Web UI!"
fi
