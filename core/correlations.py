import pandas as pd
import numpy as np
from utils.logger import Logger
from utils.helpers import get_numeric_columns

class CorrelationAnalyzer:
    """Analyze correlations between variables"""
    
    def __init__(self, df):
        self.df = df.copy()
        self.logger = Logger()
        self.correlation_matrix = None
        self.top_correlations = []
    
    def analyze(self):
        """Perform correlation analysis"""
        self.logger.info("Starting correlation analysis...")
        
        numeric_cols = get_numeric_columns(self.df)
        
        if len(numeric_cols) < 2:
            self.logger.warning("Not enough numeric columns for correlation analysis")
            return {
                'matrix': None,
                'top_pairs': [],
                'message': 'Insufficient numeric columns for correlation analysis'
            }
        
        self.correlation_matrix = self.df[numeric_cols].corr()
        self.top_correlations = self._find_top_correlations()
        
        self.logger.info(f"Found {len(self.top_correlations)} significant correlations")
        
        return {
            'matrix': self.correlation_matrix,
            'top_pairs': self.top_correlations,
            'numeric_columns': numeric_cols
        }
    
    def _find_top_correlations(self, threshold=0.5, top_n=10):
        """Find top correlated pairs"""
        correlations = []
        
        for i in range(len(self.correlation_matrix.columns)):
            for j in range(i+1, len(self.correlation_matrix.columns)):
                col1 = self.correlation_matrix.columns[i]
                col2 = self.correlation_matrix.columns[j]
                corr_value = self.correlation_matrix.iloc[i, j]
                
                if abs(corr_value) >= threshold and not np.isnan(corr_value):
                    correlations.append({
                        'column1': col1,
                        'column2': col2,
                        'correlation': float(corr_value),
                        'strength': self._interpret_correlation(corr_value)
                    })
        
        correlations.sort(key=lambda x: abs(x['correlation']), reverse=True)
        
        return correlations[:top_n]
    
    def _interpret_correlation(self, corr):
        """Interpret correlation strength"""
        abs_corr = abs(corr)
        
        if abs_corr >= 0.9:
            return "Very Strong"
        elif abs_corr >= 0.7:
            return "Strong"
        elif abs_corr >= 0.5:
            return "Moderate"
        elif abs_corr >= 0.3:
            return "Weak"
        else:
            return "Very Weak"
    
    def get_summary(self):
        """Get correlation summary"""
        if self.correlation_matrix is None:
            return "No correlation analysis performed"
        
        summary = []
        summary.append(f"Correlation matrix size: {self.correlation_matrix.shape[0]}x{self.correlation_matrix.shape[1]}")
        summary.append(f"\nTop {len(self.top_correlations)} correlations:")
        
        for i, corr in enumerate(self.top_correlations[:5], 1):
            summary.append(
                f"{i}. {corr['column1']} <-> {corr['column2']}: "
                f"{corr['correlation']:.3f} ({corr['strength']})"
            )
        
        return "\n".join(summary)
