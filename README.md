# AIML Lab Programs (IS353IA) – Ubuntu package

All lab programs from both repositories, plus an **interactive version of
every program** that takes your input (parameters, custom data, test samples).

Sources:
- https://github.com/99Aval/AIML-LAB  → `original/repo1_99Aval/`
- https://github.com/Hitme02/5th-SEM-CS-Cluster (AIML/Lab progs) → `original/repo2_Hitme02/`

## Contents

| # | Interactive version (`interactive/`) | What you can enter | Originals |
|---|---|---|---|
| 1 | `01_8puzzle_astar.py` | start + goal state, heuristic (misplaced / Manhattan); checks solvability | `8puzzle.py`, `EightPuzzleAstar.py` |
| 2 | `02_alpha_beta_pruning.py` | leaf values, branching factor, MAX/MIN root; shows pruned leaves | `alphabeta.py` |
| 3 | `03_game_of_n_minimax.py` | target (default 20), max per move, who starts | `GameOf20.py` |
| 4 | `04_hill_climbing.py` | any f(x) (sin, exp… allowed), start, step, iterations, max/min, step trace | `hillclimbing.py`, `HillClimbSearchEval.py` |
| 5 | `05_tic_tac_toe.py` | your symbol, who starts, squares 1-9, replay | `ttt.py`, `TicTacToe.py` |
| 6 | `06_kmeans.py` | Iris or **your own CSV**, k, iterations, init, plot axes, assign new points | `kmeans.py`, `Kmeans.py` |
| 7 | `07_knn.py` | k, Euclidean/Manhattan, test split, seed, classify your own flower | `knn.py`, `Knn.py` |
| 8 | `08_naive_bayes.py` | test split, seed, classify your own flower (with probabilities) | `naivebyes.py`, `NaiveBayes.py` |
| 9 | `09_logistic_regression.py` | class pair, 2 or 4 features (2 → boundary plot), learning rate, iterations, test split, classify your own flower | `logisticregression.py`, `LogisticRegression.py` |

Every prompt shows a default in `[brackets]` – just press **Enter** to accept it.
Plots are saved as PNG files in `outputs/` (and also open in a window on a desktop).

## Setup on Ubuntu (one time)

```bash
cd ~/Downloads                       # wherever you saved the file
tar -xzf AIML_Lab_Package.tar.gz     # or: unzip AIML_Lab_Package.zip
cd AIML_Lab_Package
bash setup.sh                        # installs python3, venv, numpy, scikit-learn, matplotlib
```

## Running

```bash
./run.sh                                         # menu of all 25 programs
./run.sh interactive/07_knn.py                   # run one program directly
./run.sh original/repo2_Hitme02/GameOf20.py
```

Without the menu script:
```bash
source .venv/bin/activate
python interactive/01_8puzzle_astar.py
```

## Notes
- `original/repo2_Hitme02/newtest.py` is included as-is but **does not run**: it imports a
  module `sklearnk` that does not exist. It is left out of the menu.
- `EightPuzzleAstar.py` (repo 2) orders the queue by h(n) only (greedy best-first, not true A*),
  so it finds a 31-move path for its example where the optimal is 9. The interactive version uses
  f = g + h and finds the optimal path.
- Originals are unchanged copies of the repositories.
