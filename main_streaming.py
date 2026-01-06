from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from agents import Runner, trace
from agents_app import sales_manager
from schemas import SalesEmailRequest
import json
import asyncio

app = FastAPI()

async def agent_stream(payload: SalesEmailRequest):

    with trace(
        "SDR Streaming",
    ) as current_trace:

        initial_message = (
            f"Mensagem base: {payload.message}\n"
            f"Empresa: {payload.company_name}\n"
            f"Telefone: {payload.phone_number}\n"
            f"Email Remetente: {payload.sender_email}\n"
            f"Email destinatário: {payload.to_email}\n"
            f"Dry Run: {payload.dry_run}"
        )
        
        print(initial_message)

        runner = Runner.run_sync(sales_manager, initial_message, context_variables=payload)


        async for event in runner.stream():
            yield json.dumps(event.model_dump()) + "\n"
            await asyncio.sleep(0)

@app.post("/send-sales-email/stream")
async def send_sales_email_stream(payload: SalesEmailRequest):
    return StreamingResponse(
        agent_stream(payload),
        media_type="application/json"
    )
