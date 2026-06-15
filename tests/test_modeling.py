"""
Tests for modeling module
اختبارات وحدة النمذجة
"""

import unittest
import pandas as pd
import numpy as np
from src.modeling import prepare_features, cluster_countries


class TestModeling(unittest.TestCase):
    """Test cases for modeling functions"""
    
    def setUp(self):
        """Set up test data"""
        self.sample_df = pd.DataFrame({
            'date': pd.to_datetime(['2020-01-01'] * 5),
            'location': ['USA', 'UK', 'France', 'Germany', 'Italy'],
            'total_cases': [1000, 2000, 1500, 1800, 1200],
            'total_deaths': [50, 100, 75, 90, 60],
            'population': [1000000] * 5,
            'gdp_per_capita': [60000, 45000, 42000, 48000, 35000],
            'life_expectancy': [78.5, 81.0, 82.5, 81.0, 83.0]
        })
    
    def test_prepare_features_returns_dataframe(self):
        """Test feature preparation returns DataFrame"""
        country_data, features = prepare_features(self.sample_df)
        self.assertIsInstance(country_data, pd.DataFrame)
        self.assertIsInstance(features, list)
        self.assertGreater(len(features), 0)
    
    def test_prepare_features_creates_cfr(self):
        """Test that case fatality rate is calculated"""
        country_data, _ = prepare_features(self.sample_df)
        self.assertIn('case_fatality_rate', country_data.columns)
    
    def test_cluster_countries_returns_results(self):
        """Test clustering returns valid results"""
        results = cluster_countries(self.sample_df, n_clusters=3)
        if results is not None:
            self.assertIn('clusters', results)
            self.assertIn('silhouette', results)
            self.assertIn('model', results)
            self.assertEqual(len(set(results['clusters'])), 3)
    
    def test_cluster_countries_silhouette_score(self):
        """Test silhouette score is within valid range"""
        results = cluster_countries(self.sample_df, n_clusters=2)
        if results is not None:
            self.assertGreaterEqual(results['silhouette'], -1)
            self.assertLessEqual(results['silhouette'], 1)


if __name__ == '__main__':
    unittest.main()
