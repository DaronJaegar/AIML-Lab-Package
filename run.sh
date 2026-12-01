#!/usr/bin/env bash
# Menu to run any lab program.  Usage:  ./run.sh          (menu)
#                                       ./run.sh <file.py> (run one file directly)
cd "$(dirname "$0")"
ROOT="$(pwd)"

if [ -x .venv/bin/python ]; then PY="$ROOT/.venv/bin/python"; else PY=python3; fi

run() {                       # plots / output files are written to outputs/
    echo "------------------------------------------------------------"
    echo "Running: $1"
    echo "------------------------------------------------------------"
    (cd "$ROOT/outputs" && "$PY" "$ROOT/$1")
    echo
    read -rp "Press Enter to return to the menu..." _
}

if [ -n "$1" ]; then (cd "$ROOT/outputs" && "$PY" "$ROOT/$1"); exit; fi

mapfile -t FILES < <(ls interactive/*.py original/repo1_99Aval/*.py original/repo2_Hitme02/*.py \
                     | grep -v newtest.py)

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
