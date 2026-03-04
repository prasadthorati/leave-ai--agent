from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse
import logging

from ai_parser import extract_leave_details
from excel_updater import update_excel

app = FastAPI()

# Setup logging
logging.basicConfig(level=logging.INFO)


# ✅ Root Route (to avoid 404)
@app.get("/")
def home():
    return {"status": "Leave AI Agent is running 🚀"}


# ✅ WhatsApp Webhook Route
@app.post("/webhook", response_class=PlainTextResponse)
async def whatsapp_webhook(request: Request):
    try:
        form = await request.form()
        message = form.get("Body")

        if not message:
            logging.error("No message received")
            return "No message received"

        logging.info(f"Incoming Message: {message}")

        # Extract leave details using AI
        details = extract_leave_details(message)

        logging.info(f"Extracted Details: {details}")

        # Update Excel
        update_excel(details)

        return "Leave Recorded Successfully ✅"

    except Exception as e:
        logging.error(f"Error occurred: {str(e)}")
        return f"Something went wrong: {str(e)}"
