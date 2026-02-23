import openpyxl

def populate_excel(ai_result, template_path, output_path):
    wb = openpyxl.load_workbook(template_path)
    index = wb["Index"]
    
    for mapping in ai_result['template_mapping']:
        t_code = mapping['template_code']
        r_id = str(int(mapping['row']))
        val = float(mapping['value_to_report'])
        
        target_sheet = None
        for row in index.iter_rows():
            if row[2].value == t_code:
                target_sheet = str(row[1].value)
                break
        
        if target_sheet and target_sheet in wb.sheetnames:
            ws = wb[target_sheet]
            
            for row in ws.iter_rows():
                if str(row[1].value) == r_id:
                    row[4].value = val
                    print(f"Success: Updated {t_code} Row {r_id} with {val}")
                    break
        else:
            print(f"Error: Could not find sheet for {t_code}")
    
    wb.save(output_path)
    print(f"File saved: {output_path}")
