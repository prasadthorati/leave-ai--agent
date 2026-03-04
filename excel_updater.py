from openpyxl import load_workbook
import os

FILE_NAME = "leave_data.xlsx"

def update_excel(details):
    if not os.path.exists(FILE_NAME):
        from openpyxl import Workbook
        wb = Workbook()
        ws = wb.active
        ws.append(["Name", "Start Date", "End Date", "Reason"])
        wb.save(FILE_NAME)

    wb = load_workbook(FILE_NAME)
    ws = wb.active

    ws.append([
        details.get("name"),
        details.get("start_date"),
        details.get("end_date"),
        details.get("reason")
    ])

    wb.save(FILE_NAME)
