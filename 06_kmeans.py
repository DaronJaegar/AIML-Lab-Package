"""K-Means clustering from scratch (interactive version).

Data: the Iris dataset, or your own CSV file of numbers.
You choose k, iterations, initialisation, which 2 features to plot, and can
then type new points to see which cluster they fall in.
"""
import os
import numpy as np
import matplotlib
if not (os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")):
    matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris


def read_int(prompt, default):
    text = input(prompt).strip()
    return int(text) if text.isdigit() else default


def load_data():
    path = input("CSV file path (numbers only, header row allowed) [Enter = Iris]: ").strip()
    if not path:
        iris = load_iris()
        return iris.data, ["sepal length", "sepal width", "petal length", "petal width"]
    with open(path) as fh:
        first = fh.readline().strip().split(",")
    try:
        [float(v) for v in first]
        X = np.loadtxt(path, delimiter=",", ndmin=2)
        names = [f"feature {i}" for i in range(X.shape[1])]
    except ValueError:
        X = np.loadtxt(path, delimiter=",", skiprows=1, ndmin=2)
        names = first
    return X, names


def kmeans(X, k, iters, random_init, seed):
    rng = np.random.default_rng(seed)
    idx = rng.choice(len(X), k, replace=False) if random_init else np.arange(k)
    centroids = X[idx].astype(float)
    for it in range(1, iters + 1):
        labels = np.argmin(np.linalg.norm(X[:, None] - centroids, axis=2), axis=1)
        new = np.array([X[labels == i].mean(axis=0) if np.any(labels == i) else centroids[i]
                        for i in range(k)])
        if np.allclose(new, centroids):
            return new, labels, it
        centroids = new
    return centroids, labels, iters


if __name__ == "__main__":
    print("K-MEANS CLUSTERING")
    X, names = load_data()
    print(f"Loaded {X.shape[0]} points with {X.shape[1]} features.")
    k = read_int("Number of clusters k [3]: ", 3)
    iters = read_int("Max iterations [100]: ", 100)
    random_init = input("Initial centroids: 1 = first k points, 2 = random [1]: ").strip() == "2"
    seed = read_int("Random seed [42]: ", 42)

    centroids, labels, used = kmeans(X, k, iters, random_init, seed)
    sse = sum(np.sum((X[labels == i] - centroids[i]) ** 2) for i in range(k))
    print(f"\nConverged after {used} iterations. SSE = {sse:.3f}")
    for i in range(k):
        print(f"Cluster {i + 1}: {np.sum(labels == i):3d} points, centroid = {np.round(centroids[i], 3)}")

    if X.shape[1] >= 2:
        for i, n in enumerate(names):
            print(f"  {i}: {n}")
        fx = read_int("Feature for x-axis [0]: ", 0)
        fy = read_int("Feature for y-axis [1]: ", 1)
        for i in range(k):
            plt.scatter(X[labels == i, fx], X[labels == i, fy], label=f"Cluster {i + 1}")
        plt.scatter(centroids[:, fx], centroids[:, fy], marker="x", c="black", s=120, label="Centroids")
        plt.xlabel(names[fx]); plt.ylabel(names[fy])
        plt.title(f"K-Means (k={k})"); plt.legend()
        plt.savefig("kmeans_plot.png")
        print("Plot saved to kmeans_plot.png")
        if matplotlib.get_backend().lower() != "agg":
            plt.show()

    while True:
        text = input(f"\nEnter a point ({X.shape[1]} numbers) to assign, or Enter to quit: ").strip()
        if not text:
            break
        try:
            p = np.array([float(v) for v in text.replace(",", " ").split()])
            c = np.argmin(np.linalg.norm(centroids - p, axis=1))
            print(f"-> belongs to Cluster {c + 1}")
        except ValueError:
            print(f"  Enter exactly {X.shape[1]} numbers.")
