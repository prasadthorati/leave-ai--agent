from fastapi import FastAPI, Request
from ai_parser import extract_leave_details
from excel_updater import update_excel

app = FastAPI()

@app.post("/webhook")
async def whatsapp_webhook(request: Request):
    form = await request.form()
    message = form.get("Body")

    details = extract_leave_details(message)
    update_excel(details)

    return "Leave Recorded Successfully"