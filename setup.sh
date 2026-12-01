#!/usr/bin/env bash
# One-time setup on Ubuntu: installs Python + creates a private virtual env
# with numpy, scikit-learn and matplotlib inside this folder (.venv).
set -e
cd "$(dirname "$0")"

echo ">> Installing system packages (needs sudo password)..."
sudo apt-get update
sudo apt-get install -y python3 python3-venv python3-pip python3-tk

echo ">> Creating virtual environment in .venv ..."
python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install -r requirements.txt

chmod +x run.sh
echo
echo ">> Setup complete. Start the program menu with:  bash run.sh"
