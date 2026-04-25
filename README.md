# Nifty 100 Intelligence System 📈🚀

A comprehensive data analytics and financial intelligence platform for the Nifty 100 companies. This project integrates a PostgreSQL data warehouse, automated ETL pipelines, ML-based financial scoring, and 7 premium Power BI dashboards.

## 🌟 Project Overview
This system provides deep insights into the financial health, growth potential, and market positioning of India's top 100 companies.

### 📊 Power BI Dashboards
The project includes 7 specialized dashboards (located in the `powerbi/` folder):
1.  **Executive Overview**: High-level market snapshot and sector distribution.
2.  **Company Deep Dive**: Granular financial analysis and ML health scores for individual symbols.
3.  **Sector Comparison**: Performance benchmarking across different industry segments.
4.  **Health Scorecard**: Visualization of AI-driven health labels (Excellent, Good, etc.).
5.  **Growth Analytics**: CAGR analysis and sales performance trends.
6.  **Debt Monitor**: Leverage tracking and Debt-to-Equity analysis.
7.  **Dividend Returns**: Payout trends and yield analysis.

## 🛠️ Technical Stack
*   **Database**: PostgreSQL (Data Warehouse with Star Schema).
*   **Analytics**: Power BI Desktop (PBIP/PBIR formats).
*   **Engineering**: Python (ETL, DAX Generation, ML Scoring).
*   **ML Engine**: Automated financial health scoring based on 10+ KPIs.

## 🚀 Getting Started

### 1. Database Setup
Ensure your PostgreSQL server is running:
*   **Server**: `localhost:5432`
*   **Database**: `bluestock_dw`
*   **Schema**: Includes `dim_company`, `dim_sector`, `fact_profit_loss`, `fact_ml_scores`, etc.

### 2. Opening Dashboards
1.  Navigate to the `powerbi/` directory.
2.  Open any `.pbip` file (e.g., `01_executive_overview.pbip`).
3.  When prompted, provide your PostgreSQL credentials to refresh the data.

### 3. Key Measures (DAX)
The project includes a robust library of DAX measures:
*   `Total Companies = COUNT(dim_company[symbol])`
*   `Avg ROE = AVERAGE(fact_profit_loss[roe_pct])`
*   `Market Health = AVERAGE(fact_ml_scores[overall_score])`

## 📁 Repository Structure
```text
├── powerbi/             # Power BI Project files (.pbip, .Dataset, .Report)
├── scripts/             # ETL and ML Scoring scripts
├── scratch/             # Automation and fix scripts
└── README.md            # This file
```

---
**Developed with ❤️ for the Nifty 100 Intelligence System.**
