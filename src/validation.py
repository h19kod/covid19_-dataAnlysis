"""
Data Validation Module using Pandera
وحدة التحقق من صحة البيانات
"""

import pandas as pd
import pandera as pa
from pandera import Column, Check, DataFrameSchema
import logging

logger = logging.getLogger(__name__)


# Define schemas
CovidDataSchema = DataFrameSchema({
    "date": Column(pa.DateTime, nullable=False),
    "location": Column(pa.String, nullable=False),
    "total_cases": Column(pa.Float, nullable=True, checks=Check.greater_than_or_equal_to(0)),
    "new_cases": Column(pa.Float, nullable=True, checks=Check.greater_than_or_equal_to(0)),
    "total_deaths": Column(pa.Float, nullable=True, checks=Check.greater_than_or_equal_to(0)),
    "new_deaths": Column(pa.Float, nullable=True, checks=Check.greater_than_or_equal_to(0)),
})


def validate_dataframe(df: pd.DataFrame) -> tuple:
    """
    Validate DataFrame against schema
    
    Returns:
        (bool, DataFrame or None): (is_valid, validated_df)
    """
    try:
        validated_df = CovidDataSchema.validate(df, lazy=True)
        logger.info("✓ Data validation passed")
        return True, validated_df
    except pa.errors.SchemaError as e:
        logger.error(f"✗ Data validation failed: {e}")
        return False, None


def check_data_quality(df: pd.DataFrame) -> dict:
    """
    Perform comprehensive data quality checks
    """
    checks = {
        'total_rows': len(df),
        'unique_countries': df['location'].nunique(),
        'date_range': f"{df['date'].min()} to {df['date'].max()}",
        'missing_percentage': (df.isnull().sum() / len(df) * 100).to_dict(),
        'duplicate_rows': df.duplicated().sum(),
        'negative_values': {
            col: (df[col] < 0).sum() 
            for col in df.select_dtypes(include=['float64', 'int64']).columns
        }
    }
    return checks


def validate_business_rules(df: pd.DataFrame) -> list:
    """
    Validate logical business rules
    
    Returns list of violations
    """
    violations = []
    
    # Rule 1: total_deaths <= total_cases
    if 'total_deaths' in df.columns and 'total_cases' in df.columns:
        invalid = df[df['total_deaths'] > df['total_cases']]
        if len(invalid) > 0:
            violations.append(f"Rule 1 Violation: {len(invalid)} rows where deaths > cases")
    
    # Rule 2: new_cases should be reasonable
    if 'new_cases' in df.columns:
        outliers = df[df['new_cases'] > df['new_cases'].quantile(0.999)]
        if len(outliers) > 0:
            violations.append(f"Rule 2 Warning: {len(outliers)} potential outliers in new_cases")
    
    return violations
