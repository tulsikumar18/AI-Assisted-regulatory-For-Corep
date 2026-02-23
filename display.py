import pandas as pd

def display_results(result):
    print("========================================")
    print("     COREP REPORTING TEMPLATE EXTRACT   ")
    print("========================================\n")
    
    mapping_data = result.get("template_mapping", [])
    
    if mapping_data:
        df = pd.DataFrame(mapping_data)
        df.columns = ["Template", "Row", "Col", "Description", "Value", "Rule Ref"]
        print(df.to_string(index=False))
    else:
        print("No mapping found for this scenario.")
    
    print("\n" + "-"*40)
    print("VALIDATION & AUDIT TRAIL")
    print("-"*40)
    
    print(f"VALIDATION CHECK: {result.get('validation_rules', 'N/A')}")
    print(f"MISSING DATA:     {result.get('missing_data_flag', 'None')}")
    
    print("\n--- JUSTIFICATION (AUDIT LOG) ---")
    print(result.get("audit_log", "No justification provided."))
    print("-"*40)
