from openpyxl import load_workbook

def update_excel(data):
    wb = load_workbook("leave_data.xlsx")
    ws = wb.active

    ws.append([
        data["employee_name"],
        data["employee_id"],
        data["date"],
        data["leave_type"]
    ])

    wb.save("leave_data.xlsx")