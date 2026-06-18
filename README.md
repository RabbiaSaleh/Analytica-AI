#  Analytica AI
 
### No-Code Machine Learning Engineering Platform
 
**Go from raw CSV to trained model insights in under 60 seconds.**  
Built for ML Engineers and Data Scientists who want speed without sacrificing depth.
 
<br/>
[ Download EXE](#-installation) · [ Documentation](#-architecture) · [ Features](#-features) · [Tech Stack](#%EF%B8%8F-technology-stack) · [ Roadmap](#%EF%B8%8F-roadmap)
 
<br/>
---
 
</div>

## What is Analytica AI?
 
Analytica AI is a **professional-grade desktop application** that automates the entire ML workflow — from data ingestion to model evaluation — without writing a single line of code.
 
Drop in a CSV or Excel file. The platform automatically:
- Detects your problem type (classification, regression, clustering, or time-series)
- Recommends and ranks appropriate ML algorithms with domain reasoning
- Preprocesses features, trains the model, and delivers a full evaluation suite
- Generates business insights via a **local LLM** — no cloud, no subscription
> Built for practitioners who understand the results but shouldn't spend time on boilerplate.
 
<br/>
---
 
##  Features
 
<details>
<summary><b> Instant Data Analysis  <em>(click to expand)</em></b></summary>
<br/>
Uploads are analysed in **2–4 seconds** via a background thread. Every run delivers:
 
| Analysis | Details |
|---|---|
| **Statistical Summary** | Mean, median, std, min, max per numeric column (500-row sample) |
| **Data Quality Report** | Missing values, duplicate rows, wrong types — all flagged automatically |
| **Anomaly Detection** | IQR-based outlier identification per column + AI-written plain-English explanation |
| **Correlation Analysis** | Top 10 strongest column pairs ranked by absolute correlation |
| **Chart Generation** | Correlation heatmap, histograms, time-series line chart (if date column detected) |
| **AI Insights** | Asynchronous Ollama-powered bullets fill in the background — no waiting |
 
Supports: **CSV** (7-strategy fallback parser), **Excel**, and **plain text** files.
 
</details>
<details>
<summary><b> ML Engineer Studio — Core Innovation <em>(click to expand)</em></b></summary>
<br/>
### Automatic Problem Type Detection
 
The engine analyses your dataframe and selects the right problem type automatically:
 
```
Dataset uploaded
       │
       ├── datetime / date column present + numeric columns? ──► TIME SERIES
       │
       ├── No identifiable target column? ──────────────────────► CLUSTERING
       │
       ├── Target is categorical / ≤ 20 unique integer values? ──► CLASSIFICATION
       │
       └── Target is continuous numeric, high cardinality? ───────► REGRESSION
```
 
### Model Catalogue (24 models)
 
| Type | Models |
|---|---|
| **Classification** | Random Forest, Gradient Boosting, Logistic Regression, SVM, KNN, Decision Tree, Naive Bayes, AdaBoost |
| **Regression** | Random Forest, Gradient Boosting, Linear Regression, Ridge, Lasso, SVR, Decision Tree, AdaBoost |
| **Clustering** | K-Means, DBSCAN, Agglomerative Clustering |
 
Each model includes a **why-use explanation**, best-for context, and complexity rating.
 
### Automated Feature Engineering
 
The preprocessing pipeline runs without configuration:
- Drops null target rows
- Encodes categoricals with `LabelEncoder`
- Drops high-cardinality text columns (> 50 unique values)
- Fills numeric NaNs with column median
- Applies `StandardScaler` for distance-based models (SVM, KNN, Ridge, Lasso)
- Detects and excludes ID-like columns via regex + statistical heuristics
### Evaluation Suite
 
| Metric | Classification | Regression | Clustering |
|---|---|---|---|
| Primary score | Accuracy, F1 (weighted), ROC-AUC | R², RMSE, MAE, MSE | Cluster sizes, Inertia |
| Cross-validation | 5-fold accuracy | 5-fold R² | — |
| Confusion matrix | Full colour-coded matrix | Binned regression matrix | PCA 2D scatter |
| Feature importances | Tree models + linear coefs | Tree models + linear coefs | — |
| Sample predictions | 10-row table, green/red coded | 10-row table | Cluster assignment |
 
</details>
<details>
<summary><b> Data Cleaning Pipeline  <em>(click to expand)</em></b></summary>
<br/>
Four operations, all with **preview-before-apply** and **full undo support**:
 
| Operation | What it does |
|---|---|
| **Fill Missing Values** | Mean, median, or custom value imputation per column |
| **Drop Duplicates** | Removes exact duplicate rows from the full dataset |
| **Coerce Numeric** | Converts mixed-type columns to numeric; non-convertible values become NaN |
| **Remove Outliers** | IQR-based outlier removal per column |
 
Each operation shows a before/after row count and sample diff before committing.
 
</details>
<details>
<summary><b> What-If Scenario Simulation  <em>(click to expand)</em></b></summary>
<br/>
Model the impact of changing your business levers:
 
- **Smart column selection** — automatically filters out IDs, codes, binary flags, year columns, and near-unique columns. Only meaningful metrics (salary, revenue, price, quantity) are exposed as sliders.
- Apply **percentage changes** to selected columns and see computed delta impact
- **Dual-chart output**: grouped bar (original vs simulated totals) + waterfall percentage change chart (green = positive, red = negative)
</details>
<details>
<summary><b>💬 AI Insights via Local LLM  <em>(click to expand)</em></b></summary>
<br/>
Analytica AI integrates [Ollama](https://ollama.ai) for **100% local LLM inference** — no API keys, no cloud, no data leaving your machine.
 
| Feature | How it works |
|---|---|
| **Analysis Insights** | Async `AIInsightsWorker` fires after analysis, updates results without blocking UI |
| **NLQ Chat** | PandasAI + Ollama — ask questions about your data in plain English |
| **Anomaly Explanations** | Plain-English summary of detected outliers |
| **Correlation Hypotheses** | Business reasoning generated from top column correlations |
 
Ollama check uses a 500ms socket timeout — analysis proceeds immediately with local suggestions if Ollama is unavailable.
 
**Supported models:** `phi3:mini`, `llama3` (configurable)
 
</details>
<details>
<summary><b>Export Capabilities  <em>(click to expand)</em></b></summary>
<br/>
| Export | Format | Contents |
|---|---|---|
| **PDF Report** | `.pdf` (ReportLab) | Title page + AI insights + all charts |
| **PDF Slides** | `.pdf` (landscape) | Title, overview, metrics, graphs, AI insights slides |
| **Excel Bundle** | `.xlsx` (openpyxl) | Raw Data + Summary Stats + AI Insights + Data Quality sheets |
| **Cleaned CSV** | `.csv` | Post-cleaning dataset |
| **ZIP Bundle** | `.zip` | All of the above in one archive |
 
</details>
<br/>
---
 
##  Architecture
 
Analytica AI follows a **layered MVC-inspired architecture**. All computation runs locally — the only optional network call is to Ollama on `localhost:11434`.
 
```
┌─────────────────────────────────────────────────────────────┐
│                        GUI LAYER                             │
│         interface.py  ·  ml_interface.py  ·  theme.py       │
└──────────────────────────────┬──────────────────────────────┘
                               │ signals / slots
┌──────────────────────────────▼──────────────────────────────┐
│                     CORE ANALYTICS                           │
│   analyzer.py  ·  anomalies.py  ·  correlations.py          │
│                    time_series.py                            │
└──────────────────────────────┬──────────────────────────────┘
                               │
       ┌───────────────────────┼───────────────────────┐
       │                       │                       │
┌──────▼──────┐       ┌────────▼───────┐      ┌───────▼──────┐
│  ML ENGINE  │       │  DATA SERVICES │      │   EXPORT     │
│ ml_engine.py│       │ loader.py      │      │ exporter.py  │
│             │       │ cleaner.py     │      │ pdf_report.py│
│             │       │ what_if.py     │      │ pdf_slides.py│
└─────────────┘       └────────────────┘      └──────────────┘
                               │
                       ┌───────▼───────┐
                       │  NLQ / CHAT   │
                       │    nlq.py     │
                       │  (PandasAI +  │
                       │    Ollama)    │
                       └───────────────┘
```
 
### Module Reference
 
<details>
<summary>View full file map</summary>
<br/>
| Module | Location | Responsibility |
|---|---|---|
| `main.py` | `root/` | Entry point, Logger init, window launch |
| `interface.py` | `gui/` | MainInterface — all primary tabs, workers, export triggers |
| `ml_interface.py` | `gui/` | MLTab — full no-code ML wizard UI |
| `theme.py` | `gui/` | ThemeManager — light/dark stylesheet |
| `ml_engine.py` | `core/` | Problem detection, model catalogue, feature prep, train/eval |
| `analyzer.py` | `core/` | DataAnalyzer — EDA, statistics, type inference |
| `anomalies.py` | `core/` | AnomalyDetector — IQR outlier detection + AI explanation |
| `cleaner.py` | `core/` | DataCleaner — fill/drop/coerce/outlier + undo stack |
| `correlations.py` | `core/` | CorrelationAnalyzer — top pairs, AI insights |
| `time_series.py` | `core/` | TimeSeriesAnalyzer — date detection, trend summary |
| `what_if.py` | `core/` | WhatIfAnalyzer — scenario simulation |
| `nlq.py` | `core/` | NLQProcessor — PandasAI + Ollama chat |
| `loader.py` | `core/` | FileLoader — CSV/Excel/TXT ingestion |
| `exporter.py` | `export/` | PDF report, Excel bundle, CSV, ZIP |
| `pdf_report.py` | `export/` | PDFReportGenerator (ReportLab) |
| `pdf_slides.py` | `export/` | PDFSlidesGenerator — landscape slide deck |
| `helpers.py` | `utils/` | Shared helpers (dirs, column utils) |
| `logger.py` | `utils/` | Singleton logger — console + file |
| `i18n.py` | `utils/` | Translation helper — `tr()` |
 
</details>
<br/>
---
 
##  Technology Stack
 
| Category | Library | Purpose |
|---|---|---|
| **GUI Framework** | PyQt5 | Desktop GUI, QThread workers, signals/slots |
| **Data Processing** | pandas | DataFrame operations, CSV/Excel loading |
| **Numerical** | numpy | Array ops, matrix math, binning |
| **Machine Learning** | scikit-learn | 24 models, preprocessing, evaluation |
| **Visualisation** | matplotlib, seaborn | Charts, heatmaps, confusion matrices |
| **PDF Generation** | ReportLab | Professional reports and slide decks |
| **Excel Export** | openpyxl | Multi-sheet Excel workbooks |
| **Local LLM** | Ollama (phi3:mini / llama3) | AI insights, NLQ, anomaly explanations |
| **NLQ** | PandasAI | Natural language data queries |
| **EXE Packaging** | PyInstaller | Standalone Windows executable |
| **Language** | Python 3.10+ | Core application |
 
<br/>
---
 
##  Installation
 
### Option 1 — Standalone EXE (Recommended)
 
No Python installation required.
 
1. Download `AnalyticaAI_v2.0.exe` from [Releases](../../releases)
2. Run the executable — no installer needed
3. *(Optional)* [Install Ollama](https://ollama.ai) for AI-powered insights
### Option 2 — Run from Source
 
```bash
# 1. Clone the repository
git clone https://github.com/your-username/analytica-ai.git
cd analytica-ai
 
# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
 
# 3. Install dependencies
pip install -r requirements.txt
 
# 4. Launch the application
python main.py
```
 
### Option 3 — Enable AI Insights (Ollama)
 
```bash
# Install Ollama from https://ollama.ai, then pull a model:
ollama pull phi3:mini      # Fast, lightweight (recommended)
# or
ollama pull llama3         # More capable, larger download
```
 
Analytica AI auto-detects Ollama on `localhost:11434` at startup. If unavailable, local suggestions are used — no error, no waiting.
 
<br/>
---
 
##  Requirements
 
| Requirement | Minimum |
|---|---|
| OS | Windows 10 / 11 (64-bit) |
| Python | 3.10+ (source mode only) |
| RAM | 4 GB (8 GB recommended for large datasets) |
| Storage | 500 MB (+ Ollama model if using AI features) |
| Ollama | Optional — required for AI insights and NLQ |
 
<br/>
---
 
##  Who is this for?
 
| User | How they use Analytica AI |
|---|---|
| **ML Engineer** *(primary)* | Model selection, feature importance, confusion matrices, CV scores, EXE packaging |
| **Data Scientist** *(primary)* | Auto problem detection, correlation analysis, anomaly detection, PDF reports |
| **Data Analyst** *(secondary)* | AI insights, What-If scenarios, data cleaning, Excel export |
| **Research Student** *(secondary)* | Quick model benchmarking, feature analysis, presentation-ready charts |
 
>  Analytica AI is designed for **technical practitioners**. Users are expected to understand ML concepts such as train/test split, cross-validation, feature importance, and confusion matrix interpretation.
 
<br/>
---
 
##  Roadmap
 
- [ ] **Hyperparameter tuning** — GridSearchCV / Optuna with visual sweep results
- [ ] **Model persistence** — save and load trained models (pickle / joblib)
- [ ] **XGBoost & LightGBM** integration
- [ ] **SHAP values** for deep feature explainability
- [ ] **AutoML mode** — auto-trains all applicable models and ranks by metric
- [ ] **Time series forecasting** — ARIMA, Prophet, LSTM
- [ ] **Multi-class ROC** and precision-recall curves
- [ ] **One-click EXE build** script
- [ ] **Dark mode** theme completion
<br/>
---
 
##  Known Limitations
 
- **No hyperparameter tuning** — models use sensible defaults
- **No deep learning** — neural networks are not in the current catalogue
- **Single-file datasets** — no multi-table join support
- **No model persistence** — re-training required for new predictions
- **Ollama first load** — initial model load can take 30–90 seconds
<br/>
---
 
##  License
 
 
<div align="center">
**Analytica AI** — Technical Report 2026 · Production Release v2.0
 
*Built for speed. Designed for practitioners. Runs entirely on your machine.*
 
</div>
