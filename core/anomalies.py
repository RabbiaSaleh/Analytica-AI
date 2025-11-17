import pandas as pd
import numpy as np
from utils.logger import Logger
from utils.helpers import get_numeric_columns

class AnomalyDetector:
    """Detect anomalies in data using IQR method"""
    
    def __init__(self, df):
        self.df = df.copy()
        self.logger = Logger()
        self.anomalies = {}
    
    def detect(self, method='iqr'):
        """Detect anomalies using specified method"""
        self.logger.info(f"Detecting anomalies using {method} method...")
        
        numeric_cols = get_numeric_columns(self.df)
        
        if method == 'iqr':
            self.anomalies = self._iqr_method(numeric_cols)
        else:
            self.logger.warning(f"Unknown method: {method}, using IQR")
            self.anomalies = self._iqr_method(numeric_cols)
        
        total_anomalies = sum(v['count'] for v in self.anomalies.values())
        self.logger.info(f"Detected {total_anomalies} total anomalies across all columns")
        
        return self.anomalies
    
    def _iqr_method(self, columns):
        """Detect outliers using Interquartile Range method"""
        results = {}
        
        for col in columns:
            series = self.df[col].dropna()
            
            if len(series) < 4:
                continue
            
            Q1 = series.quantile(0.25)
            Q3 = series.quantile(0.75)
            IQR = Q3 - Q1
            
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            
            outliers = series[(series < lower_bound) | (series > upper_bound)]
            
            results[col] = {
                'count': len(outliers),
                'percentage': (len(outliers) / len(series)) * 100,
                'lower_bound': float(lower_bound),
                'upper_bound': float(upper_bound),
                'outlier_values': outliers.tolist()[:10],
                'Q1': float(Q1),
                'Q3': float(Q3),
                'IQR': float(IQR)
            }
        
        return results
    
    def get_anomaly_indices(self, column):
        """Get indices of anomalies for a specific column"""
        if column not in self.anomalies:
            return []
        
        bounds = self.anomalies[column]
        series = self.df[column]
        
        anomaly_mask = (series < bounds['lower_bound']) | (series > bounds['upper_bound'])
        
        return self.df[anomaly_mask].index.tolist()
    
    def get_summary(self):
        """Get anomaly detection summary"""
        if not self.anomalies:
            return "No anomaly detection performed"
        
        summary = []
        summary.append("Anomaly Detection Summary (IQR Method):")
        summary.append("=" * 50)
        
        for col, data in self.anomalies.items():
            if data['count'] > 0:
                summary.append(f"\n{col}:")
                summary.append(f"  Anomalies found: {data['count']} ({data['percentage']:.2f}%)")
                summary.append(f"  Valid range: [{data['lower_bound']:.2f}, {data['upper_bound']:.2f}]")
        
        total = sum(v['count'] for v in self.anomalies.values())
        summary.append(f"\nTotal anomalies: {total}")
        
        return "\n".join(summary)
