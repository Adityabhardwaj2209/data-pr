import json
import os
import uuid

def create_pbip_project(project_name, measures_list, pages_data):
    base_dir = f"c:/Users/BIT/OneDrive/Desktop/tcf/powerbi/{project_name}"
    dataset_dir = f"{base_dir}.Dataset"
    report_dir = f"{base_dir}.Report"
    definition_dir = f"{report_dir}/definition"
    pages_dir = f"{definition_dir}/pages"
    
    os.makedirs(dataset_dir, exist_ok=True)
    os.makedirs(pages_dir, exist_ok=True)
    
    # 1. PBIP
    json.dump({"version": "1.0", "artifacts": [{"report": {"path": f"{project_name}.Report"}}]}, open(f"{base_dir}.pbip", "w"), indent=4)
    
    # 2. Dataset Metadata
    json.dump({"version": "4.0"}, open(f"{dataset_dir}/definition.pbism", "w"), indent=4)
    
    # 3. Model.bim
    def get_partition(table_name):
        return [{"name": f"P_{table_name}", "source": {"type": "m", "expression": f"let Source = PostgreSQL.Database(\"localhost:5432\", \"bluestock_dw\"), T = Source{{[Schema=\"public\",Item=\"{table_name}\"]}}[Data] in T"}}]

    tables = [
        {
            "name": "_Measures",
            "columns": [{"name": "Column", "dataType": "string", "isHidden": True}],
            "partitions": [{"name": "P", "source": {"type": "m", "expression": "let S = #table({\"C\"}, {}) in S"}}],
            "measures": measures_list
        },
        {"name": "dim_company", "columns": [{"name": "symbol", "dataType": "string"}, {"name": "company_name", "dataType": "string"}, {"name": "sector", "dataType": "string"}], "partitions": get_partition("dim_company")},
        {"name": "dim_sector", "columns": [{"name": "sector_name", "dataType": "string"}], "partitions": get_partition("dim_sector")},
        {"name": "dim_year", "columns": [{"name": "year_id", "dataType": "int64"}], "partitions": get_partition("dim_year")},
        {"name": "fact_profit_loss", "columns": [{"name": "symbol", "dataType": "string"}, {"name": "year_id", "dataType": "int64"}, {"name": "roe_pct", "dataType": "double"}, {"name": "sales", "dataType": "double"}, {"name": "net_profit", "dataType": "double"}], "partitions": get_partition("fact_profit_loss")},
        {"name": "fact_balance_sheet", "columns": [{"name": "symbol", "dataType": "string"}, {"name": "year_id", "dataType": "int64"}, {"name": "debt_to_equity", "dataType": "double"}, {"name": "borrowings", "dataType": "double"}], "partitions": get_partition("fact_balance_sheet")},
        {"name": "fact_ml_scores", "columns": [{"name": "symbol", "dataType": "string"}, {"name": "overall_score", "dataType": "int64"}, {"name": "health_label", "dataType": "string"}], "partitions": get_partition("fact_ml_scores")},
        {"name": "fact_analysis", "columns": [{"name": "symbol", "dataType": "string"}, {"name": "sales_cagr_3y", "dataType": "double"}, {"name": "dividend_payout_pct", "dataType": "double"}], "partitions": get_partition("fact_analysis")}
    ]

    model = {
        "name": "Nifty100",
        "compatibilityLevel": 1567,
        "model": {
            "culture": "en-US",
            "defaultPowerBIDataSourceVersion": "powerBI_V3",
            "dataSources": [{"type": "structured", "name": "PostgreSQL", "connectionDetails": {"protocol": "postgresql", "address": {"server": "localhost:5432", "database": "bluestock_dw"}}, "credential": {"AuthenticationKind": "UsernamePassword", "Username": "postgres", "Password": "{PASSWORD}"}}],
            "tables": tables,
            "relationships": [
                {"name": "rel_pl_co", "fromTable": "fact_profit_loss", "fromColumn": "symbol", "toTable": "dim_company", "toColumn": "symbol"},
                {"name": "rel_bs_co", "fromTable": "fact_balance_sheet", "fromColumn": "symbol", "toTable": "dim_company", "toColumn": "symbol"},
                {"name": "rel_ml_co", "fromTable": "fact_ml_scores", "fromColumn": "symbol", "toTable": "dim_company", "toColumn": "symbol"},
                {"name": "rel_an_co", "fromTable": "fact_analysis", "fromColumn": "symbol", "toTable": "dim_company", "toColumn": "symbol"}
            ]
        }
    }
    json.dump(model, open(f"{dataset_dir}/model.bim", "w"), indent=4)
    
    # 4. Report Metadata
    json.dump({"version": "1.0", "datasetReference": {"byPath": {"path": f"../{project_name}.Dataset"}}}, open(f"{definition_dir}.pbir", "w"), indent=4)
    
    # 5. Pages
    for page_name in pages_data:
        page_guid = str(uuid.uuid4())
        page_dir = f"{pages_dir}/{page_guid}"
        os.makedirs(f"{page_dir}/visuals", exist_ok=True)
        json.dump({"$schema": "https://developer.microsoft.com/en-us/json-schemas/fabric/item/report/page/1.0.0/schema.json", "name": page_guid, "displayName": page_name}, open(f"{page_dir}/page.json", "w"), indent=4)

if __name__ == "__main__":
    dashboards = [
        ("01_executive_overview", [{"name": "Total Companies", "expression": "COUNT(dim_company[symbol])"}], ["Market Snapshot", "Sector Distribution"]),
        ("02_company_deep_dive", [{"name": "Avg ROE", "expression": "AVERAGE(fact_profit_loss[roe_pct])"}], ["Financials", "Health Score"]),
        ("03_sector_comparison", [{"name": "Sector Sales", "expression": "SUM(fact_profit_loss[sales])"}], ["Sector Rankings", "Sales Heatmap"]),
        ("04_health_scorecard", [{"name": "Avg Score", "expression": "AVERAGE(fact_ml_scores[overall_score])"}], ["Market Health", "Top Performers"]),
        ("05_growth_analytics", [{"name": "Avg CAGR", "expression": "AVERAGE(fact_analysis[sales_cagr_3y])"}], ["Growth Trends", "CAGR Analysis"]),
        ("06_debt_monitor", [{"name": "Debt to Equity", "expression": "AVERAGE(fact_balance_sheet[debt_to_equity])"}], ["Debt Overview", "Leverage Analysis"]),
        ("07_dividend_returns", [{"name": "Avg Dividend Payout", "expression": "AVERAGE(fact_analysis[dividend_payout_pct])"}], ["Yields", "Payout Trends"])
    ]
    for name, measures, pages in dashboards:
        create_pbip_project(name, measures, pages)
        print(f"Final Build: {name}")
