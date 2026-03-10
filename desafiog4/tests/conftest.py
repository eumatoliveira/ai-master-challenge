from __future__ import annotations

from io import BytesIO

import pandas as pd
import pytest

from lead_scorer.data import DatasetBundle


@pytest.fixture()
def sample_bundle() -> DatasetBundle:
    accounts = pd.DataFrame(
        [
            {"account": "Acme Health", "sector": "medical", "year_established": 1995, "revenue": 400.0, "employees": 1200, "office_location": "United States", "subsidiary_of": None},
            {"account": "Beta Retail", "sector": "retail", "year_established": 2010, "revenue": 150.0, "employees": 300, "office_location": "United States", "subsidiary_of": None},
            {"account": "Gamma Labs", "sector": "medical", "year_established": 2005, "revenue": 250.0, "employees": 600, "office_location": "Canada", "subsidiary_of": None},
        ]
    )
    products = pd.DataFrame(
        [
            {"product": "GTX Pro", "series": "GTX", "sales_price": 5000},
            {"product": "MG Special", "series": "MG", "sales_price": 900},
        ]
    )
    sales_teams = pd.DataFrame(
        [
            {"sales_agent": "Ana", "manager": "Dustin", "regional_office": "Central"},
            {"sales_agent": "Bruno", "manager": "Dustin", "regional_office": "Central"},
            {"sales_agent": "Carla", "manager": "Mia", "regional_office": "East"},
        ]
    )
    sales_pipeline = pd.DataFrame(
        [
            {"opportunity_id": "W1", "sales_agent": "Ana", "product": "GTX Pro", "account": "Acme Health", "deal_stage": "Won", "engage_date": "2017-01-01", "close_date": "2017-02-10", "close_value": 5200},
            {"opportunity_id": "W2", "sales_agent": "Ana", "product": "GTX Pro", "account": "Gamma Labs", "deal_stage": "Won", "engage_date": "2017-01-15", "close_date": "2017-02-20", "close_value": 5000},
            {"opportunity_id": "L1", "sales_agent": "Bruno", "product": "MG Special", "account": "Beta Retail", "deal_stage": "Lost", "engage_date": "2017-01-05", "close_date": "2017-03-02", "close_value": 0},
            {"opportunity_id": "O1", "sales_agent": "Ana", "product": "GTX Pro", "account": "Acme Health", "deal_stage": "Engaging", "engage_date": "2017-02-15", "close_date": None, "close_value": None},
            {"opportunity_id": "O2", "sales_agent": "Bruno", "product": "MG Special", "account": "Beta Retail", "deal_stage": "Prospecting", "engage_date": None, "close_date": None, "close_value": None},
            {"opportunity_id": "O3", "sales_agent": "Carla", "product": "GTX Pro", "account": "Gamma Labs", "deal_stage": "Won", "engage_date": "2017-02-01", "close_date": "2017-03-10", "close_value": 4900},
        ]
    )
    sales_pipeline = sales_pipeline.assign(
        engage_date=pd.to_datetime(sales_pipeline["engage_date"], errors="coerce"),
        close_date=pd.to_datetime(sales_pipeline["close_date"], errors="coerce"),
    )

    return DatasetBundle(
        accounts=accounts,
        products=products,
        sales_teams=sales_teams,
        sales_pipeline=sales_pipeline,
        source_label="pytest fixture",
        warnings=[],
    )


@pytest.fixture()
def uploaded_files() -> list[BytesIO]:
    payloads = {
        "accounts.csv": b"account,sector,year_established,revenue,employees,office_location,subsidiary_of\nAcme,medical,1995,120.0,250,US,\n",
        "products.csv": b"product,series,sales_price\nGTX Pro,GTX,5000\n",
        "sales_teams.csv": b"sales_agent,manager,regional_office\nAna,Dustin,Central\n",
        "sales_pipeline.csv": b"opportunity_id,sales_agent,product,account,deal_stage,engage_date,close_date,close_value\nOP1,Ana,GTX Pro,Acme,Engaging,2017-02-01,,\n",
    }
    files: list[BytesIO] = []
    for filename, payload in payloads.items():
        file_obj = BytesIO(payload)
        file_obj.name = filename
        files.append(file_obj)
    return files
