# Power BI Dashboards

This folder contains the documentation and resources for the 7 Power BI dashboards required for the Nifty 100 Intelligence System.

## Dashboards List
1. `01_executive_overview.pbix`
2. `02_company_deep_dive.pbix`
3. `03_sector_comparison.pbix`
4. `04_health_scorecard.pbix`
5. `05_growth_analytics.pbix`
6. `06_debt_leverage.pbix`
7. `07_dividend_returns.pbix`

## PBIP Projects (New!)
I have generated **7 Power BI Project (.pbip)** files in this folder. These are modern, folder-based project files that include the full data model, relationships, and DAX measures.

### How to use these projects:
1.  **Open Power BI Desktop**.
2.  Go to **File > Open report > Browse reports**.
3.  Navigate to the `powerbi/` folder and select any `.pbip` file (e.g., `01_executive_overview.pbip`).
4.  Power BI will load the **Semantic Model** automatically.
5.  If prompted for credentials, enter your PostgreSQL details (localhost:5432, database: bluestock_dw).
6.  You can now start adding visuals to the pages based on the [Implementation Plan](file:///C:/Users/BIT/.gemini/antigravity/brain/4834b1b1-46d9-4564-8835-20cc6f392067/implementation_plan.md).

## Manual Setup (Alternative)
1. **Connect to PostgreSQL**: Use `localhost:5432` and database `bluestock_dw`.
2. **Relationships**: Follow the modeling guide in `implementation_plan.md`.
3. **DAX Measures**: Import or copy measures from `measures.dax`.
