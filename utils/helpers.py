import os
from datetime import datetime
import pandas as pd
import numpy as np

def ensure_dir(directory):
    """Create directory if it doesn't exist"""
    if not os.path.exists(directory):
        os.makedirs(directory)
    return directory

def generate_filename(prefix, extension):
    """Generate unique filename with timestamp"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    return f"{prefix}_{timestamp}.{extension}"

def detect_date_columns(df):
    """Detect potential date columns in dataframe"""
    date_columns = []
    for col in df.columns:
        if df[col].dtype == 'object':
            try:
                pd.to_datetime(df[col], errors='coerce')
                non_null_ratio = df[col].notna().sum() / len(df)
                if non_null_ratio > 0.5:
                    date_columns.append(col)
            except:
                pass
        elif pd.api.types.is_datetime64_any_dtype(df[col]):
            date_columns.append(col)
    return date_columns

def clean_numeric_data(series):
    """Clean and convert series to numeric"""
    if series.dtype == 'object':
        series = pd.to_numeric(series, errors='coerce')
    return series

def get_numeric_columns(df):
    """Get list of numeric columns from dataframe"""
    return df.select_dtypes(include=[np.number]).columns.tolist()

def format_number(num, decimals=2):
    """Format number for display"""
    if pd.isna(num):
        return "N/A"
    if abs(num) >= 1000000:
        return f"{num/1000000:.{decimals}f}M"
    elif abs(num) >= 1000:
        return f"{num/1000:.{decimals}f}K"
    else:
        return f"{num:.{decimals}f}"

def safe_division(a, b):
    """Perform safe division avoiding division by zero"""
    if b == 0 or pd.isna(b):
        return 0
    return a / b
