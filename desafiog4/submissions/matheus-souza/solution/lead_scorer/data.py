"""Dataset loading and validation. / Carregamento e validacao do dataset."""

from __future__ import annotations

from dataclasses import dataclass, field
from io import BytesIO
from pathlib import Path
from typing import BinaryIO, Iterable, Mapping

import pandas as pd

from .constants import EXPECTED_FILES


class DatasetValidationError(ValueError):
    """Raised when the dataset contract is not satisfied."""


@dataclass(slots=True)
class DatasetBundle:
    accounts: pd.DataFrame
    products: pd.DataFrame
    sales_teams: pd.DataFrame
    sales_pipeline: pd.DataFrame
    source_label: str
    warnings: list[str] = field(default_factory=list)

    def as_dict(self) -> dict[str, pd.DataFrame]:
        return {
            "accounts.csv": self.accounts,
            "products.csv": self.products,
            "sales_teams.csv": self.sales_teams,
            "sales_pipeline.csv": self.sales_pipeline,
        }


def _normalize_column_name(name: str) -> str:
    return name.strip().lower().replace(" ", "_")


def _normalize_columns(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
    frame.columns = [_normalize_column_name(str(column)) for column in frame.columns]
    return frame


def _read_csv(source: str | Path | BinaryIO) -> pd.DataFrame:
    if hasattr(source, "seek"):
        source.seek(0)
    return pd.read_csv(source)


def _coerce_dtypes(filename: str, frame: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    warnings: list[str] = []
    frame = frame.copy(deep=True)

    if filename == "accounts.csv":
        frame = frame.assign(
            year_established=pd.to_numeric(frame["year_established"], errors="coerce"),
            employees=pd.to_numeric(frame["employees"], errors="coerce"),
            revenue=pd.to_numeric(frame["revenue"], errors="coerce"),
        )
    elif filename == "products.csv":
        frame = frame.assign(sales_price=pd.to_numeric(frame["sales_price"], errors="coerce"))
    elif filename == "sales_pipeline.csv":
        frame = frame.assign(
            engage_date=pd.to_datetime(frame["engage_date"], errors="coerce"),
            close_date=pd.to_datetime(frame["close_date"], errors="coerce"),
            close_value=pd.to_numeric(frame["close_value"], errors="coerce"),
        )
        engage_expected = frame["deal_stage"].isin(("Engaging", "Won", "Lost"))
        close_expected = frame["deal_stage"].isin(("Won", "Lost"))
        invalid_engage = int((frame.loc[engage_expected, "engage_date"]).isna().sum())
        invalid_close = int((frame.loc[close_expected, "close_date"]).isna().sum())
        if invalid_engage:
            warnings.append(f"{invalid_engage} row(s) have empty or invalid engage_date.")
        if invalid_close:
            warnings.append(f"{invalid_close} row(s) have empty or invalid close_date.")

    string_columns = {
        column: frame[column].astype("string").str.strip()
        for column in frame.columns
        if frame[column].dtype == object
    }
    if string_columns:
        frame = frame.assign(**string_columns)

    return frame, warnings


def _validate_frame(filename: str, frame: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    frame = _normalize_columns(frame)
    expected_columns = set(EXPECTED_FILES[filename])
    missing_columns = sorted(expected_columns - set(frame.columns))
    if missing_columns:
        raise DatasetValidationError(
            f"{filename} is missing required column(s): {', '.join(missing_columns)}"
        )
    frame = frame.loc[:, list(EXPECTED_FILES[filename])]
    return _coerce_dtypes(filename, frame)


def _build_bundle(frames: Mapping[str, pd.DataFrame], source_label: str) -> DatasetBundle:
    missing_files = sorted(set(EXPECTED_FILES) - set(frames))
    if missing_files:
        raise DatasetValidationError(
            f"Dataset source is missing required file(s): {', '.join(missing_files)}"
        )

    # EN: Validate everything first so the UI can fail fast with file-specific messages.
    # PT: Validamos tudo antes para a UI falhar cedo com mensagens especificas por arquivo.
    warnings: list[str] = []
    validated: dict[str, pd.DataFrame] = {}
    for filename in EXPECTED_FILES:
        frame, frame_warnings = _validate_frame(filename, frames[filename])
        validated[filename] = frame
        warnings.extend(frame_warnings)

    return DatasetBundle(
        accounts=validated["accounts.csv"],
        products=validated["products.csv"],
        sales_teams=validated["sales_teams.csv"],
        sales_pipeline=validated["sales_pipeline.csv"],
        source_label=source_label,
        warnings=warnings,
    )


def load_bundled_dataset(data_dir: str | Path) -> DatasetBundle:
    """Load the bundled dataset from ./data."""

    data_path = Path(data_dir)
    frames: dict[str, pd.DataFrame] = {}
    for filename in EXPECTED_FILES:
        file_path = data_path / filename
        if not file_path.exists():
            raise DatasetValidationError(
                f"Bundled dataset is missing {filename} in {data_path}."
            )
        frames[filename] = _read_csv(file_path)

    return _build_bundle(frames, source_label="Bundled Kaggle demo dataset")


def _guess_filename(upload_name: str, frame: pd.DataFrame) -> str | None:
    normalized_name = Path(upload_name).name.strip().lower()
    if normalized_name in EXPECTED_FILES:
        return normalized_name

    normalized_columns = set(_normalize_columns(frame).columns)
    matches = [
        filename
        for filename, required_columns in EXPECTED_FILES.items()
        if set(required_columns).issubset(normalized_columns)
    ]
    if len(matches) == 1:
        return matches[0]
    return None


def load_uploaded_dataset(files: Iterable[BinaryIO]) -> DatasetBundle:
    """Load an uploaded dataset, inferring files by name or schema."""

    frames: dict[str, pd.DataFrame] = {}
    unmatched_files: list[str] = []
    for file in files:
        raw_bytes = file.getvalue() if hasattr(file, "getvalue") else file.read()
        frame = _read_csv(BytesIO(raw_bytes))
        # EN: Prefer filename matching, but fall back to schema inference for reviewer convenience.
        # PT: Preferimos o nome do arquivo, mas caimos para inferencia por schema por conveniencia do reviewer.
        guessed_filename = _guess_filename(getattr(file, "name", "uploaded.csv"), frame)
        if guessed_filename is None:
            unmatched_files.append(getattr(file, "name", "uploaded.csv"))
            continue
        frames[guessed_filename] = frame

    if unmatched_files:
        raise DatasetValidationError(
            "Could not map uploaded file(s) to the expected challenge schema: "
            + ", ".join(unmatched_files)
        )

    return _build_bundle(frames, source_label="Uploaded challenge dataset")
