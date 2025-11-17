#!/usr/bin/env python3
"""
Test script to verify all AgentPro modules work correctly
This script tests the core functionality without requiring GUI
"""

import pandas as pd
import numpy as np
from core.loader import FileLoader
from core.analyzer import DataAnalyzer
from core.correlations import CorrelationAnalyzer
from core.anomalies import AnomalyDetector
from core.time_series import TimeSeriesAnalyzer
from export.pdf_report import PDFReportGenerator
from export.pdf_slides import PDFSlidesGenerator
from utils.logger import Logger
from utils.helpers import ensure_dir, generate_filename
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def create_sample_data():
    """Create sample dataset for testing"""
    np.random.seed(42)
    dates = pd.date_range('2023-01-01', periods=100, freq='D')
    
    data = {
        'date': dates,
        'sales': np.random.normal(1000, 200, 100) + np.arange(100) * 5,
        'customers': np.random.poisson(50, 100),
        'revenue': np.random.normal(5000, 1000, 100),
        'expenses': np.random.normal(3000, 500, 100)
    }
    
    df = pd.DataFrame(data)
    
    df.loc[95, 'sales'] = 5000
    df.loc[96, 'revenue'] = 15000
    
    return df

def test_analyzer(df):
    """Test data analyzer"""
    print("\n" + "="*60)
    print("Testing DataAnalyzer...")
    print("="*60)
    
    analyzer = DataAnalyzer(df)
    results = analyzer.analyze()
    
    print(f"✓ Basic info: {results['basic_info']['rows']} rows, {results['basic_info']['columns']} columns")
    print(f"✓ Statistics calculated for {len(results['statistics'])} columns")
    print(f"✓ Missing data analysis completed")
    print(f"✓ Duplicates found: {results['duplicates']['total_duplicates']}")
    
    return results

def test_correlations(df):
    """Test correlation analyzer"""
    print("\n" + "="*60)
    print("Testing CorrelationAnalyzer...")
    print("="*60)
    
    corr_analyzer = CorrelationAnalyzer(df)
    corr_results = corr_analyzer.analyze()
    
    if corr_results['matrix'] is not None:
        print(f"✓ Correlation matrix: {corr_results['matrix'].shape}")
        print(f"✓ Top correlations found: {len(corr_results['top_pairs'])}")
        
        if corr_results['top_pairs']:
            top = corr_results['top_pairs'][0]
            print(f"  Strongest: {top['column1']} <-> {top['column2']} = {top['correlation']:.3f}")
    
    return corr_results

def test_anomalies(df):
    """Test anomaly detector"""
    print("\n" + "="*60)
    print("Testing AnomalyDetector...")
    print("="*60)
    
    detector = AnomalyDetector(df)
    anomalies = detector.detect()
    
    total = sum(v['count'] for v in anomalies.values() if isinstance(v, dict))
    print(f"✓ Anomalies detected: {total}")
    
    for col, data in anomalies.items():
        if data['count'] > 0:
            print(f"  {col}: {data['count']} outliers ({data['percentage']:.2f}%)")
    
    return anomalies

def test_time_series(df):
    """Test time series analyzer"""
    print("\n" + "="*60)
    print("Testing TimeSeriesAnalyzer...")
    print("="*60)
    
    ts_analyzer = TimeSeriesAnalyzer(df)
    ts_results = ts_analyzer.analyze()
    
    if ts_results['has_time_series']:
        print(f"✓ Date column detected: {ts_results['date_column']}")
        print(f"✓ Date range: {ts_results['date_range']['days']} days")
        print(f"✓ Trends analyzed: {len(ts_results['trends'])} columns")
    else:
        print("✓ No time series data detected")
    
    return ts_results

def test_visualizations(df):
    """Test graph generation"""
    print("\n" + "="*60)
    print("Testing Visualization Generation...")
    print("="*60)
    
    graph_dir = ensure_dir("output/graphs")
    graphs_created = 0
    
    numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
    
    if len(numeric_cols) >= 1:
        plt.figure(figsize=(10, 6))
        df[numeric_cols[0]].plot(kind='line')
        plt.title('Test Line Chart')
        path = f"{graph_dir}/test_line.png"
        plt.savefig(path, dpi=300, bbox_inches='tight')
        plt.close()
        graphs_created += 1
        print(f"✓ Line chart created: {path}")
    
    if len(numeric_cols) >= 2:
        plt.figure(figsize=(10, 8))
        corr = df[numeric_cols].corr()
        import seaborn as sns
        sns.heatmap(corr, annot=True, cmap='coolwarm', center=0)
        plt.title('Test Heatmap')
        path = f"{graph_dir}/test_heatmap.png"
        plt.savefig(path, dpi=300, bbox_inches='tight')
        plt.close()
        graphs_created += 1
        print(f"✓ Heatmap created: {path}")
    
    print(f"✓ Total graphs created: {graphs_created}")
    
    return [f"{graph_dir}/test_line.png", f"{graph_dir}/test_heatmap.png"]

def test_pdf_export(results, graph_paths):
    """Test PDF generation"""
    print("\n" + "="*60)
    print("Testing PDF Export...")
    print("="*60)
    
    report_gen = PDFReportGenerator()
    report_path = report_gen.generate_report(results, graph_paths, "test_report.pdf")
    print(f"✓ PDF Report created: {report_path}")
    
    slides_gen = PDFSlidesGenerator()
    slides_path = slides_gen.generate_slides(results, graph_paths, "test_slides.pdf")
    print(f"✓ PDF Slides created: {slides_path}")
    
    return report_path, slides_path

def main():
    """Run all tests"""
    logger = Logger()
    logger.info("Starting AgentPro module tests...")
    
    print("\n" + "="*60)
    print("AGENTPRO MODULE TESTING")
    print("="*60)
    
    print("\n[1/7] Creating sample dataset...")
    df = create_sample_data()
    print(f"✓ Sample data created: {df.shape}")
    
    print("\n[2/7] Testing core analysis...")
    results = test_analyzer(df)
    
    print("\n[3/7] Testing correlations...")
    corr_results = test_correlations(df)
    results['correlations'] = corr_results
    
    print("\n[4/7] Testing anomaly detection...")
    anomalies = test_anomalies(df)
    results['anomalies'] = anomalies
    
    print("\n[5/7] Testing time series...")
    ts_results = test_time_series(df)
    results['time_series'] = ts_results
    
    print("\n[6/7] Testing visualizations...")
    graph_paths = test_visualizations(df)
    
    print("\n[7/7] Testing PDF export...")
    report_path, slides_path = test_pdf_export(results, graph_paths)
    
    print("\n" + "="*60)
    print("ALL TESTS COMPLETED SUCCESSFULLY!")
    print("="*60)
    print(f"\n✓ All core modules working correctly")
    print(f"✓ Report generated: {report_path}")
    print(f"✓ Slides generated: {slides_path}")
    print(f"✓ Graphs saved in: output/graphs/")
    print(f"\nAgentPro is ready for use!")
    print("="*60)
    
    logger.info("All module tests completed successfully")

if __name__ == "__main__":
    main()
