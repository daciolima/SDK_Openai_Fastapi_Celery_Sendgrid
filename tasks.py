import logging
import os
from agents import Runner, trace
from agents_app import sales_manager
from celery_app import celery
import json
# Configura logging para aparecer no terminal do Celery
logger = logging.getLogger(__name__)

@celery.task(bind=True)
def run_sales_flow(self, payload: dict):
    # Verificação de segurança
    
    if not os.getenv("OPENAI_API_KEY"):
        logger.error("CRÍTICO: OPENAI_API_KEY não encontrada no ambiente!")

    try:
        logger.info(f"Iniciando Agente de Vendas para Task {self.request.id}")
        
        payload_str = json.dumps(payload, ensure_ascii=False, indent=2)

        # Usar initial_message quando for necessário algo mais humano e legível.
        # initial_message = (
        #     f"Mensagem base: {payload.get('message')}\n"
        #     f"Nome Funcionário: {payload.get('name_employee')}\n"
        #     f"Empresa: {payload.get('company_name')}\n"
        #     f"Telefone: {payload.get('phone_number')}\n"
        #     f"Email Remetente: {payload.get('sender_email')}\n"
        #     f"Email destinatário: {payload.get('to_email')}\n"
        #     f"Dry Run: {payload.get('dry_run')}"
        # )
        
        # Log de verificação para garantir que o worker atualizou o código
        logger.info(f"Enviando mensagem para o Agente (Tipo: {type(payload_str).__name__}): {payload_str[:50]}...")

        with trace(
            f"SDR Task {self.request.id}",
            ):
            result = Runner.run_sync(sales_manager, payload_str)
            
            logger.info(f"Agente finalizado. Resultado final: {result}")
            print(result)
            return str(result)
            
    except Exception as e:
        logger.error(f"ERRO FATAL na execução do agente: {e}", exc_info=True)
        raise e
