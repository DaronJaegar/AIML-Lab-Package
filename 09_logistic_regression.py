"""Logistic Regression (gradient descent, from scratch) on Iris - interactive.

You choose which two species to separate, 2 or 4 features, learning rate,
iterations and test split. With 2 features the decision boundary is plotted.
Then you can type measurements to classify.
"""
import os
import numpy as np
import matplotlib
if not (os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")):
    matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

FEATURES = ["sepal length", "sepal width", "petal length", "petal width"]


def read_num(prompt, default, cast=float):
    text = input(prompt).strip()
    try:
        return cast(text) if text else default
    except ValueError:
        return default


def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))


def train(X, y, lr, iters):
    w, b = np.zeros(X.shape[1]), 0.0
    for i in range(iters):
        h = sigmoid(X @ w + b)
        w -= lr * X.T @ (h - y) / len(y)
        b -= lr * np.mean(h - y)
        if (i + 1) % max(1, iters // 5) == 0:
            h = np.clip(h, 1e-12, 1 - 1e-12)
            loss = -np.mean(y * np.log(h) + (1 - y) * np.log(1 - h))
            print(f"  iter {i + 1:5d}: loss = {loss:.4f}")
    return w, b


if __name__ == "__main__":
    print("LOGISTIC REGRESSION (Iris, binary)")
    iris = load_iris()
    for i, n in enumerate(iris.target_names):
        print(f"  {i}: {n}")
    print("  3: setosa vs ALL others")
    pair = input("Which classes? e.g. '0 1' (setosa vs versicolor) or '3' [0 1]: ").split() or ["0", "1"]

    if pair == ["3"]:
        X, y = iris.data, (iris.target != 0).astype(int)
        names = ["setosa", "not setosa"]
    else:
        a, c = int(pair[0]), int(pair[1])
        mask = np.isin(iris.target, [a, c])
        X, y = iris.data[mask], (iris.target[mask] == c).astype(int)
        names = [iris.target_names[a], iris.target_names[c]]

    nfeat = 2 if input("Use 2 features (sepal only, with plot) or 4? [4]: ").strip() == "2" else 4
    X = X[:, :nfeat]
    lr = read_num("Learning rate [0.1]: ", 0.1)
    iters = read_num("Iterations [1000]: ", 1000, int)
    test = read_num("Test size fraction [0.2]: ", 0.2)

    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=test, random_state=42)
    mean, std = X_tr.mean(axis=0), X_tr.std(axis=0)          # manual standardisation
    X_tr_s, X_te_s = (X_tr - mean) / std, (X_te - mean) / std

    w, b = train(X_tr_s, y_tr, lr, iters)
    acc = np.mean((sigmoid(X_te_s @ w + b) >= 0.5) == y_te)
    print(f"\nWeights = {np.round(w, 3)}, bias = {b:.3f}")
    print(f"Test accuracy: {acc:.4f}")

    if nfeat == 2:
        xx, yy = np.meshgrid(np.arange(X_tr_s[:, 0].min() - 1, X_tr_s[:, 0].max() + 1, 0.05),
                             np.arange(X_tr_s[:, 1].min() - 1, X_tr_s[:, 1].max() + 1, 0.05))
        Z = (sigmoid(np.c_[xx.ravel(), yy.ravel()] @ w + b) >= 0.5).reshape(xx.shape)
        plt.contourf(xx, yy, Z, alpha=0.3)
        plt.scatter(X_tr_s[:, 0], X_tr_s[:, 1], c=y_tr, edgecolors="k")
        plt.xlabel("sepal length (std)"); plt.ylabel("sepal width (std)")
        plt.title(f"Decision boundary: {names[0]} vs {names[1]}")
        plt.savefig("logistic_plot.png")
        print("Plot saved to logistic_plot.png")
        if matplotlib.get_backend().lower() != "agg":
            plt.show()

    print("Features:", ", ".join(FEATURES[:nfeat]), "(cm)")
    while True:
        text = input(f"Enter {nfeat} measurements, or Enter to quit: ").strip()
        if not text:
            break
        try:
            x = np.array([float(v) for v in text.replace(",", " ").split()])
            assert x.size == nfeat
        except (ValueError, AssertionError):
            print(f"  Enter exactly {nfeat} numbers.")
            continue
        p = sigmoid(((x - mean) / std) @ w + b)
        print(f"-> {names[1] if p >= 0.5 else names[0]}   (P({names[1]}) = {p:.4f})")
