from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QLabel, QFileDialog, QTableWidget, 
                             QTableWidgetItem, QProgressBar, QTextEdit, QMessageBox,
                             QSplitter, QFrame)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtGui import QFont
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import os

from core.loader import FileLoader
from core.analyzer import DataAnalyzer
from core.correlations import CorrelationAnalyzer
from core.anomalies import AnomalyDetector
from core.time_series import TimeSeriesAnalyzer
from export.pdf_report import PDFReportGenerator
from export.pdf_slides import PDFSlidesGenerator
from utils.logger import Logger
from utils.helpers import ensure_dir, generate_filename

class AnalysisWorker(QThread):
    """Worker thread for data analysis"""
    progress = pyqtSignal(int, str)
    finished = pyqtSignal(dict)
    error = pyqtSignal(str)
    
    def __init__(self, file_path):
        super().__init__()
        self.file_path = file_path
        self.logger = Logger()
    
    def run(self):
        """Run analysis in background"""
        try:
            self.progress.emit(10, "Loading file...")
            loader = FileLoader()
            df = loader.load_file(self.file_path)
            
            self.progress.emit(20, "Analyzing data...")
            analyzer = DataAnalyzer(df)
            results = analyzer.analyze()
            
            self.progress.emit(40, "Detecting correlations...")
            corr_analyzer = CorrelationAnalyzer(df)
            corr_results = corr_analyzer.analyze()
            results['correlations'] = corr_results
            
            self.progress.emit(55, "Detecting anomalies...")
            anomaly_detector = AnomalyDetector(df)
            anomaly_results = anomaly_detector.detect()
            results['anomalies'] = anomaly_results
            
            self.progress.emit(70, "Analyzing time series...")
            ts_analyzer = TimeSeriesAnalyzer(df)
            ts_results = ts_analyzer.analyze()
            results['time_series'] = ts_results
            
            self.progress.emit(80, "Generating visualizations...")
            graph_paths = self._generate_graphs(df, results)
            results['graph_paths'] = graph_paths
            
            self.progress.emit(90, "Creating PDF reports...")
            report_gen = PDFReportGenerator()
            slides_gen = PDFSlidesGenerator()
            
            report_path = report_gen.generate_report(results, graph_paths)
            slides_path = slides_gen.generate_slides(results, graph_paths)
            
            results['report_path'] = report_path
            results['slides_path'] = slides_path
            results['dataframe'] = df
            
            self.progress.emit(100, "Analysis complete!")
            self.finished.emit(results)
            
        except Exception as e:
            self.logger.error(f"Analysis error: {str(e)}")
            self.error.emit(str(e))
    
    def _generate_graphs(self, df, results):
        """Generate all visualizations"""
        graph_dir = ensure_dir("output/graphs")
        graph_paths = []
        
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        
        if len(numeric_cols) == 0:
            self.logger.warning("No numeric columns found for visualization")
            return graph_paths
        
        if len(numeric_cols) >= 1:
            plt.figure(figsize=(10, 6))
            df[numeric_cols[0]].plot(kind='line')
            plt.title(f'{numeric_cols[0]} - Line Chart')
            plt.xlabel('Index')
            plt.ylabel('Value')
            plt.tight_layout()
            path = os.path.join(graph_dir, generate_filename('line_chart', 'png'))
            plt.savefig(path, dpi=300, bbox_inches='tight')
            plt.close()
            graph_paths.append(path)
        
        if len(numeric_cols) >= 1:
            plt.figure(figsize=(10, 6))
            df[numeric_cols[:5]].plot(kind='bar')
            plt.title('Bar Chart - Top Columns')
            plt.xlabel('Index')
            plt.ylabel('Value')
            plt.legend(loc='best')
            plt.tight_layout()
            path = os.path.join(graph_dir, generate_filename('bar_chart', 'png'))
            plt.savefig(path, dpi=300, bbox_inches='tight')
            plt.close()
            graph_paths.append(path)
        
        if len(numeric_cols) >= 2:
            plt.figure(figsize=(10, 8))
            corr_matrix = df[numeric_cols].corr()
            sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0, 
                       fmt='.2f', square=True, linewidths=1)
            plt.title('Correlation Heatmap')
            plt.tight_layout()
            path = os.path.join(graph_dir, generate_filename('heatmap', 'png'))
            plt.savefig(path, dpi=300, bbox_inches='tight')
            plt.close()
            graph_paths.append(path)
        
        if len(numeric_cols) >= 1:
            plt.figure(figsize=(10, 6))
            df[numeric_cols[:3]].boxplot()
            plt.title('Boxplot - Distribution Analysis')
            plt.ylabel('Value')
            plt.xticks(rotation=45)
            plt.tight_layout()
            path = os.path.join(graph_dir, generate_filename('boxplot', 'png'))
            plt.savefig(path, dpi=300, bbox_inches='tight')
            plt.close()
            graph_paths.append(path)
        
        if len(numeric_cols) >= 1:
            plt.figure(figsize=(10, 6))
            df[numeric_cols[0]].hist(bins=30, edgecolor='black')
            plt.title(f'{numeric_cols[0]} - Histogram')
            plt.xlabel('Value')
            plt.ylabel('Frequency')
            plt.tight_layout()
            path = os.path.join(graph_dir, generate_filename('histogram', 'png'))
            plt.savefig(path, dpi=300, bbox_inches='tight')
            plt.close()
            graph_paths.append(path)
        
        if len(numeric_cols) >= 2:
            plt.figure(figsize=(10, 6))
            plt.scatter(df[numeric_cols[0]], df[numeric_cols[1]], alpha=0.6)
            plt.title(f'Scatter Plot: {numeric_cols[0]} vs {numeric_cols[1]}')
            plt.xlabel(numeric_cols[0])
            plt.ylabel(numeric_cols[1])
            plt.tight_layout()
            path = os.path.join(graph_dir, generate_filename('scatter', 'png'))
            plt.savefig(path, dpi=300, bbox_inches='tight')
            plt.close()
            graph_paths.append(path)
        
        return graph_paths


class MainInterface(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.logger = Logger()
        self.current_theme = "light"
        self.results = None
        
        self.setWindowTitle("AgentPro - Professional Data Analysis")
        self.setGeometry(100, 100, 1200, 800)
        
        self._setup_ui()
        
        self.logger.info("AgentPro initialized successfully")
    
    def _setup_ui(self):
        """Setup user interface"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        
        header = QLabel("AgentPro - Professional Data Analysis")
        header.setFont(QFont("Arial", 24, QFont.Bold))
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("padding: 20px;")
        main_layout.addWidget(header)
        
        button_layout = QHBoxLayout()
        
        self.load_btn = QPushButton("Load File")
        self.load_btn.setMinimumSize(200, 60)
        self.load_btn.clicked.connect(self.load_file)
        button_layout.addWidget(self.load_btn)
        
        self.theme_btn = QPushButton("Toggle Theme")
        self.theme_btn.setMinimumSize(150, 60)
        self.theme_btn.clicked.connect(self.toggle_theme)
        button_layout.addWidget(self.theme_btn)
        
        main_layout.addLayout(button_layout)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setMinimum(0)
        self.progress_bar.setMaximum(100)
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(True)
        main_layout.addWidget(self.progress_bar)
        
        self.status_label = QLabel("Ready to analyze data")
        self.status_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(self.status_label)
        
        splitter = QSplitter(Qt.Vertical)
        
        self.data_table = QTableWidget()
        self.data_table.setAlternatingRowColors(True)
        splitter.addWidget(self.data_table)
        
        self.results_text = QTextEdit()
        self.results_text.setReadOnly(True)
        self.results_text.setPlainText("Analysis results will appear here...")
        splitter.addWidget(self.results_text)
        
        splitter.setSizes([400, 300])
        main_layout.addWidget(splitter)
    
    def load_file(self):
        """Load file dialog"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Data File",
            "",
            "All Supported (*.csv *.xlsx *.xls *.txt *.pdf);;CSV Files (*.csv);;Excel Files (*.xlsx *.xls);;Text Files (*.txt);;PDF Files (*.pdf)"
        )
        
        if file_path:
            self.logger.info(f"File selected: {file_path}")
            self.start_analysis(file_path)
    
    def start_analysis(self, file_path):
        """Start analysis in background thread"""
        self.load_btn.setEnabled(False)
        self.progress_bar.setValue(0)
        
        self.worker = AnalysisWorker(file_path)
        self.worker.progress.connect(self.update_progress)
        self.worker.finished.connect(self.analysis_complete)
        self.worker.error.connect(self.analysis_error)
        self.worker.start()
    
    def update_progress(self, value, message):
        """Update progress bar"""
        self.progress_bar.setValue(value)
        self.status_label.setText(message)
    
    def analysis_complete(self, results):
        """Handle completed analysis"""
        self.results = results
        self.load_btn.setEnabled(True)
        
        if 'dataframe' in results:
            self._display_dataframe(results['dataframe'])
        
        self._display_results(results)
        
        QMessageBox.information(
            self,
            "Analysis Complete",
            f"Analysis completed successfully!\n\n"
            f"Report saved: {results.get('report_path', 'N/A')}\n"
            f"Slides saved: {results.get('slides_path', 'N/A')}\n"
            f"Graphs saved: output/graphs/"
        )
    
    def analysis_error(self, error_msg):
        """Handle analysis error"""
        self.load_btn.setEnabled(True)
        self.progress_bar.setValue(0)
        self.status_label.setText("Error occurred")
        
        QMessageBox.critical(self, "Analysis Error", f"An error occurred:\n\n{error_msg}")
    
    def _display_dataframe(self, df):
        """Display dataframe in table"""
        self.data_table.setRowCount(min(100, len(df)))
        self.data_table.setColumnCount(len(df.columns))
        self.data_table.setHorizontalHeaderLabels(df.columns.tolist())
        
        for i in range(min(100, len(df))):
            for j, col in enumerate(df.columns):
                value = str(df.iloc[i, j])
                self.data_table.setItem(i, j, QTableWidgetItem(value))
        
        self.data_table.resizeColumnsToContents()
    
    def _display_results(self, results):
        """Display analysis results"""
        output = []
        output.append("=" * 60)
        output.append("AGENTPRO ANALYSIS RESULTS")
        output.append("=" * 60)
        
        if 'basic_info' in results:
            output.append("\n[ DATASET OVERVIEW ]")
            info = results['basic_info']
            output.append(f"Rows: {info.get('rows', 'N/A')}")
            output.append(f"Columns: {info.get('columns', 'N/A')}")
            output.append(f"Memory: {info.get('memory_usage', 0):.2f} MB")
        
        if 'statistics' in results:
            output.append("\n[ STATISTICAL SUMMARY ]")
            for col, stats in list(results['statistics'].items())[:3]:
                output.append(f"\n{col}:")
                output.append(f"  Mean: {stats.get('mean', 0):.4f}")
                output.append(f"  Median: {stats.get('median', 0):.4f}")
                output.append(f"  Std Dev: {stats.get('std', 0):.4f}")
        
        if 'anomalies' in results:
            output.append("\n[ ANOMALIES DETECTED ]")
            total_anomalies = sum(v['count'] for v in results['anomalies'].values() if isinstance(v, dict))
            output.append(f"Total anomalies found: {total_anomalies}")
        
        if 'correlations' in results and results['correlations'].get('top_pairs'):
            output.append("\n[ TOP CORRELATIONS ]")
            for pair in results['correlations']['top_pairs'][:5]:
                output.append(f"  {pair['column1']} <-> {pair['column2']}: {pair['correlation']:.3f}")
        
        if 'time_series' in results and results['time_series'].get('has_time_series'):
            output.append("\n[ TIME SERIES ANALYSIS ]")
            ts = results['time_series']
            output.append(f"Date column: {ts.get('date_column', 'N/A')}")
            if 'date_range' in ts:
                output.append(f"Duration: {ts['date_range'].get('days', 0)} days")
        
        output.append("\n" + "=" * 60)
        output.append(f"Reports saved to: output/reports/")
        output.append(f"Graphs saved to: output/graphs/")
        output.append("=" * 60)
        
        self.results_text.setPlainText("\n".join(output))
    
    def toggle_theme(self):
        """Toggle between light and dark theme"""
        from PyQt5.QtWidgets import QApplication
        from gui.theme import ThemeManager
        
        if self.current_theme == "light":
            self.current_theme = "dark"
        else:
            self.current_theme = "light"
        
        app = QApplication.instance()
        ThemeManager.apply_theme(app, self.current_theme)
        self.logger.info(f"Theme switched to: {self.current_theme}")
