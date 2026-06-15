"""
Data Collection Module for COVID-19 Analysis
"""

import pandas as pd
import requests
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


def download_owid_data(url="https://covid.ourworldindata.org/data/owid-covid-data.csv",
                       output_path="raw_data/owid-covid-data.csv"):
    """Download OWID COVID-19 dataset"""
    try:
        logger.info(f"Downloading data from {url}")
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, 'wb') as f:
            f.write(response.content)
        
        logger.info(f"Data saved to {output_path}")
        return pd.read_csv(output_path, parse_dates=['date'])
    except Exception as e:
        logger.error(f"Error downloading data: {e}")
        return None


def load_local_data(filepath="owid-covid-data.csv"):
    """Load local CSV data"""
    try:
        logger.info(f"Loading data from {filepath}")
        df = pd.read_csv(filepath, parse_dates=['date'])
        logger.info(f"Loaded {len(df)} rows")
        return df
    except Exception as e:
        logger.error(f"Error loading data: {e}")
        return None


def verify_data_integrity(df):
    """Verify data quality"""
    checks = {
        'has_date_column': 'date' in df.columns,
        'has_location_column': 'location' in df.columns,
        'no_empty_df': len(df) > 0,
        'date_parsed': pd.api.types.is_datetime64_any_dtype(df['date'])
    }
    
    all_passed = all(checks.values())
    logger.info(f"Integrity checks: {checks}")
    return all_passed, checks
