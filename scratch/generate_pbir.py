import json
import os
import uuid

def create_pbir_structure(project_name, pages_data):
    base_dir = f"c:/Users/BIT/OneDrive/Desktop/tcf/powerbi/{project_name}.Report"
    definition_dir = f"{base_dir}/definition"
    pages_dir = f"{definition_dir}/pages"
    
    os.makedirs(pages_dir, exist_ok=True)
    
    # 1. definition.pbir
    definition_pbir = {
        "version": "1.0",
        "datasetReference": {
            "byPath": f"../../{project_name}.Dataset"
        }
    }
    with open(f"{base_dir}/definition.pbir", "w") as f:
        json.dump(definition_pbir, f, indent=4)
    
    for page_info in pages_data:
        page_name = page_info["name"]
        page_guid = str(uuid.uuid4())
        page_dir = f"{pages_dir}/{page_guid}"
        os.makedirs(f"{page_dir}/visuals", exist_ok=True)
        
        # 2. page.json
        page_json = {
            "$schema": "https://developer.microsoft.com/en-us/json-schemas/fabric/item/report/page/1.0.0/schema.json",
            "name": page_guid,
            "displayName": page_name,
            "displayOption": 1
        }
        with open(f"{page_dir}/page.json", "w") as f:
            json.dump(page_json, f, indent=4)
        
        # 3. visuals
        for visual_info in page_info["visuals"]:
            visual_guid = str(uuid.uuid4())
            visual_dir = f"{page_dir}/visuals/{visual_guid}"
            os.makedirs(visual_dir, exist_ok=True)
            
            visual_json = {
                "$schema": "https://developer.microsoft.com/en-us/json-schemas/fabric/item/report/visual/1.0.0/schema.json",
                "name": visual_guid,
                "visualType": visual_info["type"],
                "query": {
                    "projections": {
                        "Values": [{"queryRef": f"_Measures.{m}"} for m in visual_info.get("measures", [])]
                    }
                },
                "objects": {
                    "general": [{"properties": {"title": {"expr": {"Literal": {"Value": f"'{visual_info['title']}'"}}}}}]
                }
            }
            with open(f"{visual_dir}/visual.json", "w") as f:
                json.dump(visual_json, f, indent=4)

if __name__ == "__main__":
    # Dashboard 1
    d1_pages = [
        {
            "name": "Market Snapshot",
            "visuals": [
                {"title": "Total Companies", "type": "card", "measures": ["Total Companies"]},
                {"title": "Avg ROE (All)", "type": "card", "measures": ["Avg ROE (All)"]},
                {"title": "Excellent Health", "type": "card", "measures": ["Excellent Health Count"]},
                {"title": "Weak/Poor Health", "type": "card", "measures": ["Weak/Poor Health Count"]},
                {"title": "Sector Distribution", "type": "donutChart"}
            ]
        },
        {
            "name": "Sector Performance",
            "visuals": [
                {"title": "Sector Revenue Trend", "type": "barChart"},
                {"title": "Sector Profitability", "type": "scatterChart"}
            ]
        }
    ]
    create_pbir_structure("01_executive_overview", d1_pages)
    
    # Dashboard 3
    create_pbir_structure("03_sector_comparison", [
        {"name": "Sector vs Sector", "visuals": [{"title": "Revenue by Sector", "type": "barChart"}]}
    ])
    # Dashboard 4
    create_pbir_structure("04_health_scorecard", [
        {"name": "Health Leaderboard", "visuals": [{"title": "Score Distribution", "type": "columnChart"}]}
    ])
    # Dashboard 5
    create_pbir_structure("05_growth_analytics", [
        {"name": "Revenue Growth", "visuals": [{"title": "YoY Revenue Growth", "type": "waterfallChart"}]}
    ])
    # Dashboard 6
    create_pbir_structure("06_debt_leverage", [
        {"name": "Leverage Snapshot", "visuals": [{"title": "D/E Heat Map", "type": "matrix"}]}
    ])
    # Dashboard 7
    create_pbir_structure("07_dividend_returns", [
        {"name": "Dividend Analysis", "visuals": [{"title": "Dividend Payout %", "type": "barChart"}]}
    ])
    
    print("Generated PBIR structures for all 7 dashboards")
