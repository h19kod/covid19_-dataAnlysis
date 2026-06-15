"""
COVID-19 Data Analysis Package

A comprehensive data science project for analyzing COVID-19 global data.

Modules:
    - data_collection: Data extraction and loading
    - data_cleaning: Data preprocessing and quality control
    - eda: Exploratory data analysis
    - modeling: Machine learning models
    - utils: Utility functions
"""

__version__ = "1.0.0"
__author__ = "Data Analysis Team"

from . import data_collection
from . import data_cleaning
from . import eda
from . import modeling
from . import utils

__all__ = ['data_collection', 'data_cleaning', 'eda', 'modeling', 'utils']
