import json
import os

def create_pbip_project(project_name, measures_dax):
    # Base directory
    base_dir = f"c:/Users/BIT/OneDrive/Desktop/tcf/powerbi/{project_name}"
    dataset_dir = f"{base_dir}.Dataset"
    report_dir = f"{base_dir}.Report"
    
    os.makedirs(dataset_dir, exist_ok=True)
    os.makedirs(report_dir, exist_ok=True)
    
    # 1. Create .pbip file
    pbip_content = {
        "version": "1.0",
        "datasetReference": {
            "byPath": f"../{project_name}.Dataset"
        },
        "reportReference": {
            "byPath": f"../{project_name}.Report"
        }
    }
    with open(f"{base_dir}.pbip", "w") as f:
        json.dump(pbip_content, f, indent=4)
    
    # 2. Create model.bim
    model_bim = {
        "name": "Nifty100Model",
        "compatibilityLevel": 1550,
        "model": {
            "culture": "en-US",
            "dataSources": [
                {
                    "type": "structured",
                    "name": "PostgreSQL",
                    "connectionDetails": {
                        "protocol": "postgresql",
                        "address": {
                            "server": "localhost:5432",
                            "database": "bluestock_dw"
                        }
                    }
                }
            ],
            "tables": [
                {
                    "name": "_Measures",
                    "columns": [{"name": "Column", "dataType": "string", "isHidden": True}],
                    "measures": measures_dax
                },
                {"name": "dim_company", "columns": [{"name": "symbol", "dataType": "string"}, {"name": "company_name", "dataType": "string"}, {"name": "sector", "dataType": "string"}]},
                {"name": "dim_sector", "columns": [{"name": "sector_name", "dataType": "string"}]},
                {"name": "dim_year", "columns": [{"name": "year_id", "dataType": "int64"}]},
                {"name": "dim_health_label", "columns": [{"name": "label_name", "dataType": "string"}]},
                {"name": "fact_profit_loss", "columns": [
                    {"name": "symbol", "dataType": "string"}, {"name": "year_id", "dataType": "int64"}, 
                    {"name": "roe_pct", "dataType": "double"}, {"name": "roe_pct_3y", "dataType": "double"},
                    {"name": "opm_pct", "dataType": "double"}, {"name": "sales", "dataType": "double"},
                    {"name": "net_profit", "dataType": "double"}, {"name": "eps", "dataType": "double"}
                ]},
                {"name": "fact_balance_sheet", "columns": [
                    {"name": "symbol", "dataType": "string"}, {"name": "year_id", "dataType": "int64"}, 
                    {"name": "debt_to_equity", "dataType": "double"}, {"name": "total_assets", "dataType": "double"},
                    {"name": "borrowings", "dataType": "double"}, {"name": "reserves", "dataType": "double"}
                ]},
                {"name": "fact_cash_flow", "columns": [
                    {"name": "symbol", "dataType": "string"}, {"name": "year_id", "dataType": "int64"},
                    {"name": "operating_activity", "dataType": "double"}, {"name": "investing_activity", "dataType": "double"},
                    {"name": "financing_activity", "dataType": "double"}
                ]},
                {"name": "fact_analysis", "columns": [
                    {"name": "symbol", "dataType": "string"}, {"name": "sales_cagr_3y", "dataType": "double"},
                    {"name": "dividend_payout_pct", "dataType": "double"}
                ]},
                {"name": "fact_ml_scores", "columns": [
                    {"name": "symbol", "dataType": "string"}, {"name": "score", "dataType": "int64"},
                    {"name": "overall_score", "dataType": "int64"}, {"name": "health_label", "dataType": "string"}
                ]},
                {"name": "fact_pros_cons", "columns": [
                    {"name": "symbol", "dataType": "string"}, {"name": "category", "dataType": "string"},
                    {"name": "text", "dataType": "string"}, {"name": "is_pro", "dataType": "boolean"}
                ]}
            ],
            "relationships": [
                {"name": "rel_pl_co", "fromTable": "fact_profit_loss", "fromColumn": "symbol", "toTable": "dim_company", "toColumn": "symbol"},
                {"name": "rel_pl_yr", "fromTable": "fact_profit_loss", "fromColumn": "year_id", "toTable": "dim_year", "toColumn": "year_id"},
                {"name": "rel_bs_co", "fromTable": "fact_balance_sheet", "fromColumn": "symbol", "toTable": "dim_company", "toColumn": "symbol"},
                {"name": "rel_bs_yr", "fromTable": "fact_balance_sheet", "fromColumn": "year_id", "toTable": "dim_year", "toColumn": "year_id"},
                {"name": "rel_cf_co", "fromTable": "fact_cash_flow", "fromColumn": "symbol", "toTable": "dim_company", "toColumn": "symbol"},
                {"name": "rel_cf_yr", "fromTable": "fact_cash_flow", "fromColumn": "year_id", "toTable": "dim_year", "toColumn": "year_id"},
                {"name": "rel_an_co", "fromTable": "fact_analysis", "fromColumn": "symbol", "toTable": "dim_company", "toColumn": "symbol"},
                {"name": "rel_ml_co", "fromTable": "fact_ml_scores", "fromColumn": "symbol", "toTable": "dim_company", "toColumn": "symbol"},
                {"name": "rel_pc_co", "fromTable": "fact_pros_cons", "fromColumn": "symbol", "toTable": "dim_company", "toColumn": "symbol"},
                {"name": "rel_co_se", "fromTable": "dim_company", "fromColumn": "sector", "toTable": "dim_sector", "toColumn": "sector_name"}
            ]
        }
    }
    
    with open(f"{dataset_dir}/model.bim", "w") as f:
        json.dump(model_bim, f, indent=4)
    
    # 3. Create a dummy report.json
    report_json = {
        "config": json.dumps({"version": "5.55", "themeState": {"staticTheme": {"name": "Stellar"}}}),
        "layout": json.dumps({"sections": [{"name": "ReportSection", "displayName": "Overview"}]})
    }
    with open(f"{report_dir}/report.json", "w") as f:
        json.dump(report_json, f, indent=4)

if __name__ == "__main__":
    dashboards = [
        ("01_executive_overview", [
            {"name": "Total Companies", "expression": "COUNT(dim_company[symbol])"},
            {"name": "Avg ROE (All)", "expression": "AVERAGE(fact_profit_loss[roe_pct_3y])"},
            {"name": "Excellent Health Count", "expression": "COUNTROWS(FILTER(fact_ml_scores, fact_ml_scores[score] >= 85))"},
            {"name": "Weak/Poor Health Count", "expression": "COUNTROWS(FILTER(fact_ml_scores, fact_ml_scores[score] < 50))"}
        ]),
        ("02_company_deep_dive", [
            {"name": "Selected Company Name", "expression": "SELECTEDVALUE(dim_company[company_name])"},
            {"name": "Health Score", "expression": "AVERAGE(fact_ml_scores[overall_score])"},
            {"name": "Revenue vs Profit", "expression": "SUM(fact_profit_loss[sales])"},
            {"name": "Net Profit", "expression": "SUM(fact_profit_loss[net_profit])"}
        ]),
        ("03_sector_comparison", [
            {"name": "Sector Avg OPM%", "expression": "AVERAGE(fact_profit_loss[opm_pct])"},
            {"name": "Sector Avg D/E", "expression": "AVERAGE(fact_balance_sheet[debt_to_equity])"}
        ]),
        ("04_health_scorecard", [
            {"name": "Avg Health Score", "expression": "AVERAGE(fact_ml_scores[score])"}
        ]),
        ("05_growth_analytics", [
            {"name": "YoY Revenue Growth", "expression": "DIVIDE(SUM(fact_profit_loss[sales]) - CALCULATE(SUM(fact_profit_loss[sales]), SAMEPERIODLASTYEAR(dim_year[year_id])), CALCULATE(SUM(fact_profit_loss[sales]), SAMEPERIODLASTYEAR(dim_year[year_id])))"}
        ]),
        ("06_debt_leverage", [
            {"name": "Avg D/E", "expression": "AVERAGE(fact_balance_sheet[debt_to_equity])"},
            {"name": "Interest Coverage", "expression": "DIVIDE(SUM(fact_profit_loss[net_profit]), SUM(fact_balance_sheet[borrowings]))"} # Simplified
        ]),
        ("07_dividend_returns", [
            {"name": "Avg Dividend Payout %", "expression": "AVERAGE(fact_analysis[dividend_payout_pct])"}
        ])
    ]
    
    for name, measures in dashboards:
        create_pbip_project(name, measures)
        print(f"Created {name} PBIP project")
