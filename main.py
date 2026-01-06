from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from schemas import SalesEmailRequest, SalesEmailResponse

app = FastAPI(title="SDR - Prospecção de Vendas")

from tasks import run_sales_flow
from schemas import SalesEmailRequest, SalesEmailResponse

@app.post("/send-sales-email", response_model=SalesEmailResponse)
async def send_sales_email(payload: SalesEmailRequest):
    try:
        # Envia para a fila do Celery (assíncrono)
        task = run_sales_flow.delay(payload.model_dump())
        
        return {
            "task_id": task.id,
            "status": "queued"
        }
    except Exception as e:
        return {
            "task_id": None,
            "status": "error",
            "message": str(e)
        }
