import os
from dotenv import load_dotenv

load_dotenv()
from celery import Celery

redis_host = os.getenv("REDIS_HOST", "localhost")
redis_password = os.getenv("REDIS_PASSWORD", "redis")

celery = Celery(
    "sdr",
    broker=f"redis://:{redis_password}@{redis_host}:6379/0",
    backend=f"redis://:{redis_password}@{redis_host}:6379/1",
    include=["tasks"]
)

# Garante que o Celery tente reconectar ao Redis na inicialização se ele não estiver pronto
celery.conf.broker_connection_retry_on_startup = True
