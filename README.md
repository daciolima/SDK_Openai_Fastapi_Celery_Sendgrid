# Sistema Multi Agents usando o Agents SDK Openai


**Como Funciona**
- Três agentes de vendas geram emails com características conforme instrução e um agente gerenciador pega o melhor email e  envia para um destinatário que foi 
informado na requisição do serviço.


**Serviços implementados** 
- Fastapi serviço um endpoint para os agents
- Uso do serviço SendGrid
- Processo usando fila com o Celery/Redis
- flower para monitorar task do celery



```python
# Requisição do serviço
# url
http://localhost:5005/send-sales-email


# payload
{
    "message": "Envie um e-mail de vendas não solicitado endereçado ao Prezado CEO da Master Business Solutions",
    "name_employee": "Dácio Lima",                                                      
    "company_name": "DD Consultoria IA",
    "phone_number":"998877-5522",
    "sender_email": "usuario@email.com",
    "to_email": "usuario@gmail.com",
    "dry_run": false
}

```
