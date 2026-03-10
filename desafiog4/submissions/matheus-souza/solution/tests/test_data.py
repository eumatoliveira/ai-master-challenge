from __future__ import annotations

from io import BytesIO
from pathlib import Path

import pytest

from lead_scorer.constants import DATA_DIR
from lead_scorer.data import DatasetValidationError, load_bundled_dataset, load_uploaded_dataset


def test_bundled_dataset_smoke_loads() -> None:
    bundle = load_bundled_dataset(DATA_DIR)
    assert len(bundle.sales_pipeline) == 8800
    assert len(bundle.accounts) == 85
    assert bundle.source_label == "Bundled Kaggle demo dataset"


def test_uploaded_dataset_requires_expected_columns(uploaded_files) -> None:
    broken = BytesIO(b"account,sector\nAcme,medical\n")
    broken.name = "accounts.csv"
    with pytest.raises(DatasetValidationError):
        load_uploaded_dataset([broken] + uploaded_files[1:])


def test_bundled_dataset_requires_all_files(tmp_path: Path) -> None:
    (tmp_path / "accounts.csv").write_text("account,sector,year_established,revenue,employees,office_location,subsidiary_of\n", encoding="utf-8")
    with pytest.raises(DatasetValidationError):
        load_bundled_dataset(tmp_path)
