"""Project constants."""

from __future__ import annotations

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
SCREENSHOT_DIR = PROJECT_ROOT / "assets" / "screenshots"

EXPECTED_FILES = {
    "accounts.csv": ("account", "sector", "year_established", "revenue", "employees", "office_location", "subsidiary_of"),
    "products.csv": ("product", "series", "sales_price"),
    "sales_teams.csv": ("sales_agent", "manager", "regional_office"),
    "sales_pipeline.csv": ("opportunity_id", "sales_agent", "product", "account", "deal_stage", "engage_date", "close_date", "close_value"),
}

OPEN_STAGES = ("Prospecting", "Engaging")
CLOSED_STAGES = ("Won", "Lost")

COMPONENT_LABELS = {
    "historical_win_signal": "Historical win signal",
    "stage_momentum": "Stage momentum",
    "account_fit": "Account fit",
    "freshness_score": "Freshness",
    "focus_capacity": "Rep focus capacity",
}

COMPONENT_WEIGHTS = {
    "historical_win_signal": 0.30,
    "stage_momentum": 0.23,
    "account_fit": 0.20,
    "freshness_score": 0.15,
    "focus_capacity": 0.12,
}

STAGE_MOMENTUM = {
    "Prospecting": 0.48,
    "Engaging": 0.82,
}

PRIORITY_BANDS = (
    (75, "Act Now"),
    (60, "Focus This Week"),
    (0, "Nurture"),
)
