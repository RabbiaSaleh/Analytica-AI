# AgentPro - Professional Data Analysis Agent

AgentPro is a powerful offline data analysis tool with a modern PyQt5 GUI, capable of performing comprehensive data analysis, generating high-quality visualizations, and creating professional PDF reports.

## Features

### Core Capabilities
- **Multi-Format File Support**: Load CSV, Excel, TXT, and PDF files
- **Automated Statistical Analysis**: Mean, median, standard deviation, variance, min/max, quartiles
- **Anomaly Detection**: IQR-based outlier detection with automatic flagging
- **Correlation Analysis**: Correlation matrix with heatmap visualization
- **Time Series Analysis**: Trend detection, moving averages, growth rates, seasonality detection
- **Data Cleaning**: Automatic duplicate detection and missing value analysis

### Visualizations
- Line charts
- Bar charts
- Correlation heatmaps
- Box plots
- Histograms
- Scatter plots

All graphs are saved in high quality (300 DPI) to `output/graphs/`

### Export Capabilities
- **Professional PDF Report**: Complete analysis report with cover page, statistics tables, embedded graphs
- **PDF Slideshow Presentation**: Presentation-style PDF with key metrics and visualizations
- **Graph Export**: All visualizations saved as high-resolution PNG files

### User Interface
- Modern PyQt5 GUI with professional design
- Light/Dark theme switcher
- Progress bar with real-time status updates
- Data preview table
- Results display with comprehensive analysis summary

## Installation

### Requirements
- Python 3.11+
- PyQt5
- pandas
- numpy
- matplotlib
- seaborn
- openpyxl
- PyPDF2
- reportlab
- scipy
- scikit-learn
- Pillow

### Setup
All dependencies are already installed. Simply run:

```bash
python main.py
```

## Usage

1. Launch AgentPro by running `python main.py`
2. Click "Load File" to select a data file (CSV, Excel, TXT, or PDF)
3. Wait for the automated analysis to complete
4. View results in the application window
5. Check `output/reports/` for PDF report and slideshow
6. Check `output/graphs/` for all generated visualizations
7. Check `output/logs/` for detailed execution logs

## Project Structure

```
AgentPro/
├── main.py                     # Application entry point
├── gui/
│   ├── interface.py           # Main GUI interface
│   └── theme.py               # Light/dark theme manager
├── core/
│   ├── loader.py              # File loading module
│   ├── analyzer.py            # Statistical analysis
│   ├── correlations.py        # Correlation analysis
│   ├── anomalies.py           # Anomaly detection
│   └── time_series.py         # Time series analysis
├── export/
│   ├── pdf_report.py          # PDF report generator
│   └── pdf_slides.py          # PDF slideshow generator
├── utils/
│   ├── logger.py              # Logging system
│   └── helpers.py             # Helper functions
├── output/
│   ├── graphs/                # Generated visualizations
│   ├── reports/               # PDF reports and slideshows
│   └── logs/                  # Application logs
└── assets/
    ├── logo.png               # Application logo
    └── template_cover.png     # Report cover template
```

## Offline Operation

AgentPro runs 100% offline with no external API dependencies. All processing happens locally on your machine.

## Future AI Integration (PyCharm)

After downloading this project to PyCharm, you can add local AI capabilities:

### Planned AI Features
- Local LLM integration (Phi-3-mini or GPTQ)
- AI-generated insights from data patterns
- Natural language explanations of statistical findings
- Strategic recommendations based on detected trends
- Automated anomaly interpretation
- Predictive analytics

The PDF reports and slideshows include placeholder sections for AI-generated insights, ready to be populated when the local LLM is integrated.

## License

This project is ready for distribution on Gumroad or other platforms.

## Support

For logs and debugging information, check `output/logs/` directory.
