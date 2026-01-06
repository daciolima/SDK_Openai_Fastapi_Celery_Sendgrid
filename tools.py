import os
from typing import Dict
from agents import function_tool
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, Email, To, Content

@function_tool
def send_html_email(
    subject: str,
    html_body: str,
    to_email: str,
    dry_run: bool = False
) -> Dict[str, str]:
    """
    Envia e-mail HTML ou apenas simula (dry-run)
    """
    print("ENVIANDO EMAIL")
    if dry_run:
        return {
            "status": "dry-run",
            "to": to_email,
            "subject": subject
        }

    try:
        api_key = os.environ.get("SENDGRID_API_KEY")
        if not api_key:
            return {"status": "error", "message": "A variável de ambiente SENDGRID_API_KEY não está configurada."}

        sg = SendGridAPIClient(api_key=api_key)

        mail = Mail(
            Email("dacioautomacoes@gmail.com"),
            To(to_email),
            subject,
            Content("text/html", html_body),
        ).get()

        sg.client.mail.send.post(request_body=mail)

        return {
            "status": "sent",
            "to": to_email
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Falha ao enviar email: {str(e)}"
        }
