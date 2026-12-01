"""K-Nearest Neighbours from scratch on Iris (interactive version).

You choose k, the distance metric, the test split and seed; then you can type
flower measurements and the model predicts the species.
"""
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, classification_report


def read_num(prompt, default, cast=float):
    text = input(prompt).strip()
    try:
        return cast(text) if text else default
    except ValueError:
        return default


def knn_predict(X_train, y_train, x, k, metric):
    if metric == "manhattan":
        d = np.sum(np.abs(X_train - x), axis=1)
    else:
        d = np.linalg.norm(X_train - x, axis=1)
    nearest = y_train[np.argsort(d)[:k]]
    return np.bincount(nearest).argmax()


if __name__ == "__main__":
    print("K-NEAREST NEIGHBOURS (Iris)")
    iris = load_iris()
    k = read_num("k (number of neighbours) [3]: ", 3, int)
    metric = "manhattan" if input("Distance: 1 = Euclidean, 2 = Manhattan [1]: ").strip() == "2" else "euclidean"
    test = read_num("Test size fraction [0.3]: ", 0.3)
    seed = read_num("Random seed [1]: ", 1, int)

    X_tr, X_te, y_tr, y_te = train_test_split(iris.data, iris.target, test_size=test, random_state=seed)
    y_pred = np.array([knn_predict(X_tr, y_tr, x, k, metric) for x in X_te])

    print(f"\nAccuracy: {np.mean(y_pred == y_te):.4f}")
    print("\nConfusion Matrix:\n", confusion_matrix(y_te, y_pred))
    print("\nClassification Report:\n", classification_report(y_te, y_pred, target_names=iris.target_names))

    print("Features: sepal length, sepal width, petal length, petal width (cm)")
    while True:
        text = input("Enter 4 measurements (e.g. 5.1 3.5 1.4 0.2), or Enter to quit: ").strip()
        if not text:
            break
        try:
            x = np.array([float(v) for v in text.replace(",", " ").split()])
            assert x.size == 4
        except (ValueError, AssertionError):
            print("  Enter exactly 4 numbers.")
            continue
        print("-> Predicted:", iris.target_names[knn_predict(X_tr, y_tr, x, k, metric)])
