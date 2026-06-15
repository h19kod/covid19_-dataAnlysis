"""
Data Cleaning Module for COVID-19 Analysis
"""

import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)


def clean_data(df):
    """Main data cleaning pipeline"""
    logger.info("Starting data cleaning pipeline")
    
    # Remove rows with missing critical values
    df = df.dropna(subset=['date', 'location'])
    
    # Convert date
    df['date'] = pd.to_datetime(df['date'])
    
    # Remove duplicates
    df = df.drop_duplicates(subset=['location', 'date'], keep='last')
    
    # Fill missing numeric values
    numeric_cols = ['total_cases', 'new_cases', 'total_deaths', 'new_deaths']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = df.groupby('location')[col].transform(
                lambda x: x.fillna(method='ffill').fillna(method='bfill')
            )
    
    logger.info(f"Cleaning complete: {len(df)} rows remaining")
    return df


def handle_outliers(df, columns, method='cap', percentile=99):
    """Handle outliers in specified columns"""
    for col in columns:
        if col in df.columns:
            upper_limit = df[col].quantile(percentile/100)
            if method == 'cap':
                df[col] = df[col].clip(upper=upper_limit)
            elif method == 'remove':
                df = df[df[col] <= upper_limit]
    return df


def save_cleaned_data(df, output_path='processed_data/covid_data_cleaned.csv'):
    """Save cleaned dataset"""
    import pathlib
    pathlib.Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    logger.info(f"Cleaned data saved to {output_path}")
