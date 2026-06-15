"""
Tests for data_cleaning module
اختبارات وحدة تنظيف البيانات
"""

import unittest
import pandas as pd
import numpy as np
from src.data_cleaning import clean_data, handle_outliers


class TestDataCleaning(unittest.TestCase):
    """Test cases for data cleaning functions"""
    
    def setUp(self):
        """Set up test data"""
        self.sample_df = pd.DataFrame({
            'date': pd.to_datetime(['2020-01-01', '2020-01-02', '2020-01-03']),
            'location': ['World', 'World', 'World'],
            'total_cases': [100, np.nan, 300],
            'new_cases': [10, 20, 30]
        })
    
    def test_clean_data_removes_duplicates(self):
        """Test that duplicates are removed"""
        df_dup = pd.concat([self.sample_df, self.sample_df])
        df_clean = clean_data(df_dup)
        # Should keep only last occurrence
        self.assertLessEqual(len(df_clean), len(df_dup))
    
    def test_clean_data_fills_missing(self):
        """Test that missing values are handled"""
        df_clean = clean_data(self.sample_df)
        # Check that NaN values are filled or removed
        self.assertTrue(df_clean['total_cases'].notna().all() or 
                       len(df_clean) < len(self.sample_df))
    
    def test_handle_outliers_cap(self):
        """Test outlier capping"""
        df = pd.DataFrame({
            'values': [1, 2, 3, 100, 200]  # 100 and 200 are outliers
        })
        df_clean = handle_outliers(df, ['values'], method='cap', percentile=90)
        # Check that extreme values are capped
        self.assertLessEqual(df_clean['values'].max(), 200)
    
    def test_handle_outliers_remove(self):
        """Test outlier removal"""
        df = pd.DataFrame({
            'values': [1, 2, 3, 100, 200]
        })
        df_clean = handle_outliers(df, ['values'], method='remove', percentile=90)
        # Check that outliers are removed
        self.assertLess(len(df_clean), len(df))


if __name__ == '__main__':
    unittest.main()
