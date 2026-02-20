from __future__ import annotations

import json
from typing import Dict, List

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score
from sklearn.preprocessing import LabelEncoder

import src.config.settings as settings
from src.core.csp_solver import (
    build_adjacency_edges,
    parcel_id,
    print_solution,
    solve_allocation,
)
from src.core.reasoner import CropReasoner
from src.utils.preprocessing import DatasetManager


def build_parcel_ids(
    rows: int = settings.GRID_ROWS, cols: int = settings.GRID_COLS
) -> List[str]:
    return [parcel_id((r, c)) for r in range(rows) for c in range(cols)]


def top_k_domains_from_model(
    model: RandomForestClassifier,
    X_scaled: pd.DataFrame,
    kb_crops: set[str],
    label_encoder: LabelEncoder,
    top_k: int = 3,
) -> Dict[str, List[str]]:
    proba = model.predict_proba(X_scaled)
    classes_encoded = np.array(model.classes_, dtype=int)
    classes_decoded = np.array(label_encoder.inverse_transform(classes_encoded))

    kb_mask = np.array([label in kb_crops for label in classes_decoded], dtype=bool)
    kb_indices = np.where(kb_mask)[0]

    if len(kb_indices) == 0:
        raise ValueError("Nessuna classe del modello è presente nella KB Prolog.")

    parcel_domains: Dict[str, List[str]] = {}
    parcel_ids = build_parcel_ids(settings.GRID_ROWS, settings.GRID_COLS)

    for row_idx, parcel in enumerate(parcel_ids):
        kb_scores = proba[row_idx, kb_indices]
        kb_labels = classes_decoded[kb_indices]

        order = np.argsort(kb_scores)[::-1]
        selected_labels = [str(kb_labels[i]) for i in order[:top_k]]
        unique_selected = list(dict.fromkeys(selected_labels))

        if not unique_selected:
            fallback = str(kb_labels[order[0]])
            unique_selected = [fallback]

        parcel_domains[parcel] = unique_selected

    return parcel_domains


def infer_kb_rules(reasoner: CropReasoner, crop_a: str, crop_b: str) -> List[str]:
    rules: List[str] = []

    same_family = list(
        reasoner.prolog.query(
            f"belongs_to_family({crop_a}, F), belongs_to_family({crop_b}, F), {crop_a} \\= {crop_b}"
        )
    )
    if same_family:
        rules.append("R1 - Incompatibilità Tassonomica (stessa famiglia)")

    nutrient_conflict = list(reasoner.prolog.query(f"deplete_same_nutrient({crop_a}, {crop_b})"))
    if nutrient_conflict:
        rules.append("R3 - Esaurimento Nutrienti (heavy feeders)")

    allelopathic_conflict = list(reasoner.prolog.query(f"allelopathic({crop_a}, {crop_b})"))
    if allelopathic_conflict:
        rules.append("R2 - Antagonismo Chimico (allelopatia)")

    if not rules:
        rules.append("Regola KB generica (incompatible/2)")

    return rules


def build_conflict_explanations(
    reasoner: CropReasoner,
    ml_domains: Dict[str, List[str]],
    solution: Dict[str, str] | None,
    rows: int,
    cols: int,
) -> List[Dict[str, str]]:
    if solution is None:
        return []

    explanations: List[Dict[str, str]] = []
    seen: set[tuple[str, str, str]] = set()

    edges = build_adjacency_edges(rows, cols)
    neighbors: Dict[str, set[str]] = {}
    for left, right in edges:
        neighbors.setdefault(left, set()).add(right)
        neighbors.setdefault(right, set()).add(left)

    for parcel, assigned_crop in solution.items():
        candidate_crops = ml_domains.get(parcel, [])
        for candidate in candidate_crops:
            if candidate == assigned_crop:
                continue
            for neighbor in neighbors.get(parcel, set()):
                neighbor_crop = solution.get(neighbor)
                if neighbor_crop is None:
                    continue
                incompatible = list(reasoner.prolog.query(f"incompatible({candidate}, {neighbor_crop})"))
                if not incompatible:
                    continue

                key = (parcel, candidate, neighbor)
                if key in seen:
                    continue
                seen.add(key)

                rules = infer_kb_rules(reasoner, candidate, neighbor_crop)
                explanations.append(
                    {
                        "parcel": parcel,
                        "discarded_crop": candidate,
                        "neighbor_parcel": neighbor,
                        "neighbor_crop": neighbor_crop,
                        "rules": "; ".join(rules),
                        "message": (
                            f"Coltura {candidate} scartata in {parcel}: incompatibile con "
                            f"{neighbor_crop} in parcella adiacente {neighbor} ({'; '.join(rules)})."
                        ),
                    }
                )

    return explanations


def run_pipeline(top_k: int = settings.TOP_K_CANDIDATES) -> None:
    dataset_path = settings.DATASET_PATH
    kb_path = settings.KB_PATH

    print("=== AgriKnow Pipeline End-to-End ===")

    print("\n[Stage I] Data Ingestion & Preprocessing")
    manager = DatasetManager(
        dataset_path=dataset_path,
        n_splits=settings.CV_SPLITS,
        random_state=settings.SEED,
    )
    fold = next(manager.iter_folds())
    print(f"Fold usato: {fold.fold_index}")
    print(f"Train shape: {fold.X_train.shape} | Validation shape: {fold.X_val.shape}")

    print("\n[Stage II] Predictive Engine (Random Forest -> predict_proba)")
    model = RandomForestClassifier(
        n_estimators=settings.RF_N_ESTIMATORS,
        max_depth=settings.RF_MAX_DEPTH,
        criterion=settings.RF_CRITERION,
        random_state=settings.SEED,
    )
    model.fit(fold.X_train, fold.y_train)

    def multiclass_brier_score(y_true, y_proba):
        from sklearn.preprocessing import label_binarize

        y_true_onehot = label_binarize(y_true, classes=np.unique(y_true))
        return np.mean(np.sum((y_proba - y_true_onehot) ** 2, axis=1))

    y_val_pred = model.predict(fold.X_val)
    y_val_proba = model.predict_proba(fold.X_val)

    acc = accuracy_score(fold.y_val, y_val_pred)
    f1 = f1_score(fold.y_val, y_val_pred, average="macro")
    brier = multiclass_brier_score(fold.y_val.to_numpy(), y_val_proba)

    print(f"EVALUATION: Accuracy: {acc:.2f} | F1: {f1:.2f} | Brier Score: {brier:.2f}")

    print(f"\n[Stage III] Generazione scenario simulato (Seed: {settings.SEED})")
    reasoner = CropReasoner(kb_path)
    kb_crops = set(reasoner.list_crops())

    valid_mask = fold.y_val_decoded.isin(kb_crops)
    X_val_filtered = fold.X_val[valid_mask]
    n_parcels = settings.GRID_ROWS * settings.GRID_COLS

    if len(X_val_filtered) < n_parcels:
        raise ValueError(
            f"Il fold corrente non ha abbastanza dati validi per la KB (richiesti {n_parcels})."
        )

    sampled_idx = X_val_filtered.sample(
        n=n_parcels,
        random_state=settings.SEED,
    ).index
    parcels_X = fold.X_val.loc[sampled_idx].copy()

    output_payload = {
        "top_k": settings.TOP_K_CANDIDATES,
        "seed": settings.SEED,
        "sampled_validation_indices": sampled_idx.tolist(),
        "evaluation": {
            "accuracy": round(float(acc), 6),
            "f1_macro": round(float(f1), 6),
            "brier_score": round(float(brier), 6),
        },
        "domains": {},
        "solution": {},
        "kb_crops": sorted(list(kb_crops)),
    }

    print("\n[Stage III] Semantic Reasoning Engine (Prolog KB filter)")
    ml_domains = top_k_domains_from_model(
        model=model,
        X_scaled=parcels_X,
        kb_crops=kb_crops,
        label_encoder=fold.label_encoder,
        top_k=top_k,
    )
    incompatibility_map = reasoner.incompatibility_map(kb_crops)

    for parcel, domain in ml_domains.items():
        print(f"{parcel} -> {domain}")

    print("\nIncompatibilità note da KB (subset):")
    for crop, blocked in incompatibility_map.items():
        if blocked:
            print(f"- {crop}: {blocked}")

    print("\n[Stage IV] CSP Solver (allocazione finale)")
    solution = solve_allocation(
        ml_domains=ml_domains,
        reasoner=reasoner,
        rows=settings.GRID_ROWS,
        cols=settings.GRID_COLS,
    )
    print_solution(solution, rows=settings.GRID_ROWS, cols=settings.GRID_COLS)

    explanations = build_conflict_explanations(
        reasoner=reasoner,
        ml_domains=ml_domains,
        solution=solution,
        rows=settings.GRID_ROWS,
        cols=settings.GRID_COLS,
    )

    print("\n[FR-05] Traccia del ragionamento sui conflitti KB")
    if not explanations:
        print("Nessun conflitto esplicativo rilevato sulle candidature correnti.")
    else:
        for item in explanations:
            print(f"- {item['message']}")

    output_path = settings.RESULTS_DIR / settings.PIPELINE_RUN_FILENAME
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_payload["top_k"] = top_k
    output_payload["domains"] = ml_domains
    output_payload["solution"] = solution
    output_payload["explanations"] = explanations
    output_path.write_text(json.dumps(output_payload, indent=2), encoding="utf-8")
    print(f"\nSummary salvato in: {output_path}")


if __name__ == "__main__":
    run_pipeline(top_k=settings.TOP_K_CANDIDATES)
