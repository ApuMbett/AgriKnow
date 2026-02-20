from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Generator, Optional
import sys

import pandas as pd
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import LabelEncoder, StandardScaler

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

from src.config.settings import CV_SPLITS, DATASET_PATH, SEED


@dataclass
class FoldData:
    fold_index: int
    X_train: pd.DataFrame
    X_val: pd.DataFrame
    y_train: pd.Series
    y_val: pd.Series
    y_val_decoded: pd.Series
    scaler: StandardScaler
    label_encoder: LabelEncoder


class DatasetManager:
    def __init__(
        self,
        dataset_path: str | Path = DATASET_PATH,
        target_column: str = "label",
        n_splits: int = CV_SPLITS,
        shuffle: bool = True,
        random_state: int = SEED,
    ) -> None:
        self.dataset_path = Path(dataset_path)
        self.target_column = target_column
        self.n_splits = n_splits
        self.shuffle = shuffle
        self.random_state = random_state

        self._df: Optional[pd.DataFrame] = None
        self._X: Optional[pd.DataFrame] = None
        self._y: Optional[pd.Series] = None
        self.label_encoder = LabelEncoder()

    def load_dataset(self) -> pd.DataFrame:
        if not self.dataset_path.exists():
            raise FileNotFoundError(f"Dataset non trovato: {self.dataset_path}")

        df = pd.read_csv(self.dataset_path)
        if self.target_column not in df.columns:
            raise ValueError(
                f"Colonna target '{self.target_column}' non presente nel dataset. "
                f"Colonne trovate: {list(df.columns)}"
            )

        self._df = df
        self._X = df.drop(columns=[self.target_column])
        y_encoded = self.label_encoder.fit_transform(df[self.target_column])
        self._y = pd.Series(y_encoded, index=df.index, name=self.target_column)
        return df

    def get_kfold_splitter(self) -> StratifiedKFold:
        return StratifiedKFold(
            n_splits=self.n_splits,
            shuffle=self.shuffle,
            random_state=self.random_state,
        )

    def iter_folds(self) -> Generator[FoldData, None, None]:
        if self._X is None or self._y is None:
            self.load_dataset()

        assert self._X is not None and self._y is not None

        splitter = self.get_kfold_splitter()

        for fold_index, (train_idx, val_idx) in enumerate(
            splitter.split(self._X, self._y), start=1
        ):
            X_train = self._X.iloc[train_idx].copy()
            X_val = self._X.iloc[val_idx].copy()
            y_train = self._y.iloc[train_idx].copy()
            y_val = self._y.iloc[val_idx].copy()
            y_val_decoded = pd.Series(
                self.label_encoder.inverse_transform(y_val.to_numpy()),
                index=y_val.index,
                name=f"{self.target_column}_decoded",
            )

            scaler = StandardScaler()
            X_train_scaled = pd.DataFrame(
                scaler.fit_transform(X_train),
                columns=X_train.columns,
                index=X_train.index,
            )
            X_val_scaled = pd.DataFrame(
                scaler.transform(X_val),
                columns=X_val.columns,
                index=X_val.index,
            )

            yield FoldData(
                fold_index=fold_index,
                X_train=X_train_scaled,
                X_val=X_val_scaled,
                y_train=y_train,
                y_val=y_val,
                y_val_decoded=y_val_decoded,
                scaler=scaler,
                label_encoder=self.label_encoder,
            )


if __name__ == "__main__":
    manager = DatasetManager()

    total_folds = 0
    for fold in manager.iter_folds():
        total_folds += 1
        print(
            f"Fold {fold.fold_index}: "
            f"train={fold.X_train.shape}, val={fold.X_val.shape}"
        )

    print(f"Totale fold generati: {total_folds}")
