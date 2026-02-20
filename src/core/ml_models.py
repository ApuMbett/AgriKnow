from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Tuple
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import GridSearchCV, RepeatedStratifiedKFold
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import LabelEncoder, StandardScaler

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

from src.config.settings import (
    CV_REPEATS,
    CV_SPLITS,
    DATASET_PATH,
    KNN_NEIGHBORS,
    KNN_WEIGHTS,
    ML_METRICS_FILENAME,
    RESULTS_DIR,
    RF_CRITERION,
    RF_MAX_DEPTH,
    RF_N_ESTIMATORS,
    SEED,
)


def multiclass_brier_score(
    y_true: np.ndarray,
    y_proba: np.ndarray,
    classes_pred: np.ndarray,
    classes_all: np.ndarray,
) -> float:
    class_to_index = {label: idx for idx, label in enumerate(classes_all)}
    y_true_onehot = np.zeros((len(y_true), len(classes_all)), dtype=float)

    for row_idx, label in enumerate(y_true):
        y_true_onehot[row_idx, class_to_index[label]] = 1.0

    y_proba_full = np.zeros((len(y_true), len(classes_all)), dtype=float)
    for local_idx, label in enumerate(classes_pred):
        y_proba_full[:, class_to_index[label]] = y_proba[:, local_idx]

    return float(np.mean(np.sum((y_proba_full - y_true_onehot) ** 2, axis=1)))


def evaluate_models(
    X: Any, y: Any, n_repeats: int = CV_REPEATS, random_state: int = SEED
) -> Tuple[Dict[str, Dict[str, float]], List[Tuple[str, float]]]:
    X_df = pd.DataFrame(X).copy()
    y_series = pd.Series(y).copy()

    label_encoder = LabelEncoder()
    y_encoded = label_encoder.fit_transform(y_series)
    class_labels = label_encoder.classes_

    cv = RepeatedStratifiedKFold(
        n_splits=CV_SPLITS,
        n_repeats=n_repeats,
        random_state=random_state,
    )

    models = {
        "Random Forest": RandomForestClassifier(
            random_state=random_state,
        ),
        "KNN": Pipeline(
            steps=[
                ("scaler", StandardScaler()),
                (
                    "knn",
                    KNeighborsClassifier(
                        n_neighbors=KNN_NEIGHBORS,
                        weights=KNN_WEIGHTS,
                    ),
                ),
            ]
        ),
        "Naive Bayes": GaussianNB(),
    }

    rf_param_grid = {
        "n_estimators": [100],
        "max_depth": [8, 12, 16],
        "criterion": ["gini", "entropy"],
    }

    results: Dict[str, Dict[str, float]] = {}
    rf_feature_importances: list[np.ndarray] = []
    ranking: List[Tuple[str, float]] = []

    for model_name, model in models.items():
        accuracies = []
        f1_scores = []
        brier_scores = []

        for train_idx, test_idx in cv.split(X_df, y_encoded):
            X_train, X_test = X_df.iloc[train_idx], X_df.iloc[test_idx]
            y_train, y_test = y_encoded[train_idx], y_encoded[test_idx]

            if model_name == "Random Forest":
                clf = GridSearchCV(
                    estimator=clone(model),
                    param_grid=rf_param_grid,
                    scoring="f1_macro",
                    cv=3,
                    n_jobs=-1,
                )
            else:
                clf = clone(model)

            clf.fit(X_train, y_train)

            y_pred = clf.predict(X_test)
            y_proba = clf.predict_proba(X_test)

            if model_name == "Random Forest":
                best_rf = clf.best_estimator_
                classes_pred = best_rf.classes_
                rf_feature_importances.append(best_rf.feature_importances_)
            else:
                classes_pred = clf.classes_

            accuracies.append(accuracy_score(y_test, y_pred))
            f1_scores.append(f1_score(y_test, y_pred, average="macro"))
            brier_scores.append(
                multiclass_brier_score(
                    y_true=y_test,
                    y_proba=y_proba,
                    classes_pred=classes_pred,
                    classes_all=np.arange(len(class_labels)),
                )
            )

        results[model_name] = {
            "accuracy_mean": float(np.mean(accuracies)),
            "accuracy_std": float(np.std(accuracies, ddof=1)),
            "f1_mean": float(np.mean(f1_scores)),
            "f1_std": float(np.std(f1_scores, ddof=1)),
            "brier_mean": float(np.mean(brier_scores)),
            "brier_std": float(np.std(brier_scores, ddof=1)),
        }

    print("\n=== Repeated Stratified 10-Fold CV Results ===")
    print(f"Repeats: {n_repeats} | Total runs per model: {10 * n_repeats}")
    for model_name, metrics in results.items():
        print(f"\nModel: {model_name}")
        print(
            f"Accuracy: {metrics['accuracy_mean']:.4f} ± {metrics['accuracy_std']:.4f}"
        )
        print(f"F1-Score (Macro): {metrics['f1_mean']:.4f} ± {metrics['f1_std']:.4f}")
        print(f"Brier Score: {metrics['brier_mean']:.4f} ± {metrics['brier_std']:.4f}")

    if rf_feature_importances:
        mean_importance = np.mean(np.vstack(rf_feature_importances), axis=0)
        ranking = sorted(
            zip(X_df.columns.tolist(), mean_importance.tolist()),
            key=lambda item: item[1],
            reverse=True,
        )
        print("\n=== Random Forest Feature Importance (media sui fold) ===")
        for rank, (feature_name, score) in enumerate(ranking, start=1):
            print(f"{rank}. {feature_name}: {score:.6f}")

    return results, ranking


def plot_feature_importance(ranking: list, output_path: Path) -> Path:
    if not ranking:
        raise ValueError("Ranking vuoto: impossibile generare il grafico feature importance.")

    features = [item[0] for item in ranking]
    scores = [item[1] for item in ranking]

    plt.figure(figsize=(9, 5))
    plt.barh(features[::-1], scores[::-1])
    plt.xlabel("Importance Score")
    plt.ylabel("Feature")
    plt.title("Random Forest Feature Importance (media sui fold)")
    plt.tight_layout()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_path, dpi=150)
    plt.close()
    return output_path


def save_results_to_csv(
    results: Dict[str, Dict[str, float]], output_path: str | Path
) -> Path:
    rows = []
    for model_name, metrics in results.items():
        rows.append(
            {
                "model": model_name,
                "accuracy_mean": metrics["accuracy_mean"],
                "accuracy_std": metrics["accuracy_std"],
                "f1_mean": metrics["f1_mean"],
                "f1_std": metrics["f1_std"],
                "brier_mean": metrics["brier_mean"],
                "brier_std": metrics["brier_std"],
            }
        )

    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(output, index=False)
    return output


if __name__ == "__main__":
    data = pd.read_csv(DATASET_PATH)

    X_data = data.drop(columns=["label"])
    y_data = data["label"]

    metrics_results, feature_ranking = evaluate_models(X_data, y_data)
    saved_path = save_results_to_csv(metrics_results, RESULTS_DIR / ML_METRICS_FILENAME)
    print(f"\nCSV salvato in: {saved_path}")

    feature_plot_path = plot_feature_importance(
        feature_ranking,
        RESULTS_DIR / "feature_importance.png",
    )
    print(f"Grafico feature importance salvato in: {feature_plot_path}")
