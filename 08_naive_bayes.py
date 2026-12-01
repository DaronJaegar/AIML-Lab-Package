"""Gaussian Naive Bayes from scratch on Iris (interactive version).

You choose the test split and seed; then you can type flower measurements and
see the predicted species with the probability of each class.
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


class NaiveBayes:
    def fit(self, X, y):
        self.classes = np.unique(y)
        self.mean = np.array([X[y == c].mean(axis=0) for c in self.classes])
        self.var = np.array([X[y == c].var(axis=0) for c in self.classes]) + 1e-9
        self.priors = np.array([np.mean(y == c) for c in self.classes])

    def log_posteriors(self, x):
        log_pdf = -0.5 * np.log(2 * np.pi * self.var) - (x - self.mean) ** 2 / (2 * self.var)
        return np.log(self.priors) + log_pdf.sum(axis=1)

    def predict(self, X):
        return np.array([self.classes[np.argmax(self.log_posteriors(x))] for x in X])

    def proba(self, x):
        lp = self.log_posteriors(x)
        p = np.exp(lp - lp.max())
        return p / p.sum()


if __name__ == "__main__":
    print("GAUSSIAN NAIVE BAYES (Iris)")
    iris = load_iris()
    test = read_num("Test size fraction [0.3]: ", 0.3)
    seed = read_num("Random seed [1]: ", 1, int)

    X_tr, X_te, y_tr, y_te = train_test_split(iris.data, iris.target, test_size=test, random_state=seed)
    nb = NaiveBayes()
    nb.fit(X_tr, y_tr)
    y_pred = nb.predict(X_te)

    print(f"\nAccuracy: {np.mean(y_pred == y_te):.4f}")
    print("\nConfusion Matrix:\n", confusion_matrix(y_te, y_pred))
    print("\nClassification Report:\n", classification_report(y_te, y_pred, target_names=iris.target_names))

    print("Features: sepal length, sepal width, petal length, petal width (cm)")
    while True:
        text = input("Enter 4 measurements (e.g. 6.3 2.9 5.6 1.8), or Enter to quit: ").strip()
        if not text:
            break
        try:
            x = np.array([float(v) for v in text.replace(",", " ").split()])
            assert x.size == 4
        except (ValueError, AssertionError):
            print("  Enter exactly 4 numbers.")
            continue
        p = nb.proba(x)
        print("-> Predicted:", iris.target_names[np.argmax(p)])
        for name, prob in zip(iris.target_names, p):
            print(f"     P({name}) = {prob:.4f}")
