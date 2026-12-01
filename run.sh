#!/usr/bin/env bash
# Menu to run any lab program.  Usage:  bash run.sh            (menu)
#                                       bash run.sh <file.py>  (run one file directly)
cd "$(dirname "$0")"
ROOT="$(pwd)"
mkdir -p outputs              # plots / output files are written here

if [ -x .venv/bin/python ]; then PY="$ROOT/.venv/bin/python"; else PY=python3; fi

run() {
    echo "------------------------------------------------------------"
    echo "Running: $1"
    echo "------------------------------------------------------------"
    (cd "$ROOT/outputs" && "$PY" "$ROOT/$1")
    echo
    read -rp "Press Enter to return to the menu..." _
}

if [ -n "$1" ]; then (cd "$ROOT/outputs" && "$PY" "$ROOT/$1"); exit; fi

# Interactive versions (01_..09_) first, then the original programs
mapfile -t FILES < <(ls [0-9][0-9]_*.py; ls *.py | grep -v -e '^[0-9][0-9]_' -e '^newtest.py$')

while true; do
    clear
    echo "================= AIML LAB PROGRAMS ================="
    for i in "${!FILES[@]}"; do printf "%2d) %s\n" "$((i + 1))" "${FILES[$i]}"; done
    echo " q) Quit"
    echo "====================================================="
    read -rp "Choose a program: " c
    [ "$c" = "q" ] && break
    if [[ "$c" =~ ^[0-9]+$ ]] && [ "$c" -ge 1 ] && [ "$c" -le "${#FILES[@]}" ]; then
        run "${FILES[$((c - 1))]}"
    fi
done
