"""
Tests for data_collection module
اختبارات وحدة جمع البيانات
"""

import unittest
import pandas as pd
from src.data_collection import load_local_data, verify_data_integrity


class TestDataCollection(unittest.TestCase):
    """Test cases for data collection functions"""
    
    def test_load_local_data_success(self):
        """Test loading existing CSV file"""
        df = load_local_data('owid-covid-data.csv')
        self.assertIsNotNone(df)
        self.assertIsInstance(df, pd.DataFrame)
        self.assertGreater(len(df), 0)
    
    def test_load_local_data_failure(self):
        """Test loading non-existent file"""
        df = load_local_data('nonexistent.csv')
        self.assertIsNone(df)
    
    def test_verify_data_integrity_valid(self):
        """Test integrity check with valid data"""
        df = pd.DataFrame({
            'date': pd.to_datetime(['2020-01-01', '2020-01-02']),
            'location': ['World', 'USA'],
            'total_cases': [100, 200]
        })
        all_passed, checks = verify_data_integrity(df)
        self.assertTrue(all_passed)
        self.assertTrue(checks['has_date_column'])
        self.assertTrue(checks['has_location_column'])
    
    def test_verify_data_integrity_invalid(self):
        """Test integrity check with invalid data"""
        df = pd.DataFrame({
            'location': ['World', 'USA'],
            'total_cases': [100, 200]
        })
        all_passed, checks = verify_data_integrity(df)
        self.assertFalse(all_passed)
        self.assertFalse(checks['has_date_column'])


if __name__ == '__main__':
    unittest.main()
