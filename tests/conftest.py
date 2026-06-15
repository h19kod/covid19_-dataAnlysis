"""
Pytest configuration and fixtures
إعدادات Pytest
"""

import pytest
import pandas as pd
import numpy as np


@pytest.fixture
def sample_covid_data():
    """Sample COVID-19 dataset for testing"""
    return pd.DataFrame({
        'date': pd.to_datetime(['2020-01-01', '2020-01-02', '2020-01-03'] * 3),
        'location': ['World'] * 3 + ['USA'] * 3 + ['UK'] * 3,
        'total_cases': [100, 200, 300, 50, 150, 250, 30, 80, 180],
        'total_deaths': [5, 10, 15, 2, 7, 12, 1, 4, 9],
        'population': [1000000, 1000000, 1000000, 500000, 500000, 500000, 400000, 400000, 400000]
    })


@pytest.fixture
def empty_dataframe():
    """Empty DataFrame for testing edge cases"""
    return pd.DataFrame()


@pytest.fixture
def world_data_only():
    """World data only for trend testing"""
    return pd.DataFrame({
        'date': pd.date_range('2020-01-01', periods=30, freq='D'),
        'location': ['World'] * 30,
        'total_cases': np.cumsum(np.random.randint(100, 1000, 30)),
        'total_deaths': np.cumsum(np.random.randint(5, 50, 30))
    })
