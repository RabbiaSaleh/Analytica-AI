import pandas as pd
import numpy as np
from utils.logger import Logger
from utils.helpers import get_numeric_columns, clean_numeric_data

class DataAnalyzer:
    """Perform comprehensive data analysis"""
    
    def __init__(self, df):
        self.df = df.copy()
        self.logger = Logger()
        self.results = {}
    
    def analyze(self):
        """Run complete analysis pipeline"""
        self.logger.info("Starting data analysis...")
        
        self.results['basic_info'] = self._basic_info()
        self.results['statistics'] = self._statistical_analysis()
        self.results['missing_data'] = self._missing_data_analysis()
        self.results['duplicates'] = self._duplicate_analysis()
        self.results['data_types'] = self._data_type_analysis()
        
        self.logger.info("Analysis completed successfully")
        return self.results
    
    def _basic_info(self):
        """Get basic dataset information"""
        return {
            'rows': len(self.df),
            'columns': len(self.df.columns),
            'total_cells': len(self.df) * len(self.df.columns),
            'memory_usage': self.df.memory_usage(deep=True).sum() / 1024**2,
            'column_names': list(self.df.columns)
        }
    
    def _statistical_analysis(self):
        """Calculate comprehensive statistics"""
        stats = {}
        numeric_cols = get_numeric_columns(self.df)
        
        for col in numeric_cols:
            series = clean_numeric_data(self.df[col])
            
            stats[col] = {
                'mean': float(series.mean()) if not series.empty else 0,
                'median': float(series.median()) if not series.empty else 0,
                'std': float(series.std()) if not series.empty else 0,
                'variance': float(series.var()) if not series.empty else 0,
                'min': float(series.min()) if not series.empty else 0,
                'max': float(series.max()) if not series.empty else 0,
                'q25': float(series.quantile(0.25)) if not series.empty else 0,
                'q75': float(series.quantile(0.75)) if not series.empty else 0,
                'range': float(series.max() - series.min()) if not series.empty else 0,
                'count': int(series.count()),
                'unique': int(series.nunique())
            }
        
        return stats
    
    def _missing_data_analysis(self):
        """Analyze missing data"""
        missing = {}
        
        for col in self.df.columns:
            null_count = self.df[col].isnull().sum()
            null_percentage = (null_count / len(self.df)) * 100
            
            missing[col] = {
                'count': int(null_count),
                'percentage': float(null_percentage)
            }
        
        return missing
    
    def _duplicate_analysis(self):
        """Analyze duplicate rows"""
        duplicates = self.df.duplicated()
        
        return {
            'total_duplicates': int(duplicates.sum()),
            'duplicate_percentage': float((duplicates.sum() / len(self.df)) * 100),
            'unique_rows': int(len(self.df) - duplicates.sum())
        }
    
    def _data_type_analysis(self):
        """Analyze data types"""
        type_counts = self.df.dtypes.value_counts()
        
        return {
            str(dtype): int(count) 
            for dtype, count in type_counts.items()
        }
    
    def get_summary(self):
        """Get text summary of analysis"""
        if not self.results:
            self.analyze()
        
        summary = []
        summary.append(f"Dataset contains {self.results['basic_info']['rows']} rows and {self.results['basic_info']['columns']} columns")
        summary.append(f"Memory usage: {self.results['basic_info']['memory_usage']:.2f} MB")
        summary.append(f"Total duplicates: {self.results['duplicates']['total_duplicates']}")
        
        total_missing = sum(v['count'] for v in self.results['missing_data'].values())
        summary.append(f"Total missing values: {total_missing}")
        
        return "\n".join(summary)
