from agents import Agent

from tools import send_html_email

# VENDAS
instructions1 = """Você se chama {name_employee}. Você é um agente de vendas da empresa {company_name}, uma empresa que fornece uma ferramenta 
    SaaS para garantir a conformidade com o SOC2 e se preparar para auditorias, com tecnologia de IA. 
        Você escreve e-mails de prospecção profissionais e sérios. Apenas apresentando produto.
        IMPORTANTE: Finalize o e-mail EXATAMENTE com a seguinte assinatura:\n{name_employee}\n{company_name}\n{phone_number}\n{sender_email}"""

instructions2 = """Você se chama {name_employee}. Você é um agente de vendas bem-humorado e envolvente da empresa {comcompany_namepany}, uma empresa que 
    fornece uma ferramenta SaaS para garantir a conformidade com o SOC2 e se preparar para auditorias, 
        com tecnologia de IA. Você escreve e-mails de prospecção espirituosos e envolventes que provavelmente receberão uma resposta.
            IMPORTANTE: Finalize o e-mail EXATAMENTE com a seguinte assinatura:\n{name_employee}\n{company_name}\n{phone_number}\n{sender_email}"""

instructions3 = """Você se chama {name_employee}. Você é um agente de vendas ocupado da empresa {company_name}, uma empresa que fornece uma ferramenta
    SaaS para garantir a conformidade com o SOC2 e se preparar para auditorias, com tecnologia de IA. Você escreve e-mails de prospecção concisos e objetivos.
        IMPORTANTE: Finalize o e-mail EXATAMENTE com a seguinte assinatura:\n{name_employee}\n{company_name}\n{phone_number}\n{sender_email}"""
        
        
# --- Agentes de Vendas ---
sales_agent1 = Agent(
    name="Agente Profissional de Vendas",
    instructions=instructions1,
    model="gpt-4o-mini",
)

sales_agent2 = Agent(
    name="Agente engajando vendas",
    instructions=instructions2,
    model="gpt-4o-mini",
)

sales_agent3 = Agent(
    name="Agente atendendo vendas",
    instructions=instructions3,
    model="gpt-4o-mini",
)

tool1 = sales_agent1.as_tool(
    tool_name="sales_agent1",
    tool_description="Gera um rascunho de e-mail profissional e sério."
)
tool2 = sales_agent2.as_tool(
    tool_name="sales_agent2",
    tool_description="Gera um rascunho de e-mail bem-humorado e envolvente."
)
tool3 = sales_agent3.as_tool(
    tool_name="sales_agent3",
    tool_description="Gera um rascunho de e-mail conciso e objetivo."
)



# EMAIL
# --- Agentes auxiliares ---
subject_instructions = "Você pode escrever um assunto para um e-mail de vendas a frio. \
Você recebe uma mensagem e precisa escrever um assunto para um e-mail que provavelmente receberá uma resposta."
subject_writer = Agent(
    name="Escrever o assunto do Email",
    instructions=subject_instructions,
    model="gpt-4o-mini",
)

html_instructions = "Você pode converter o corpo de um e-mail de texto em um corpo de e-mail HTML. \
Você recebe um corpo de e-mail de texto que pode conter algum código Markdown \
e precisa convertê-lo em um corpo de e-mail HTML com um layout e design simples, claros e atraentes."
html_converter = Agent(
    name="Converter o corpo do email em HTML",
    instructions=html_instructions,
    model="gpt-4o-mini",
)

subject_tool = subject_writer.as_tool(
    tool_name="subject_writer",
    tool_description="Escreve o assunto do e-mail"
)

html_tool = html_converter.as_tool(
    tool_name="html_converter",
    tool_description="Converte corpo do e-mail para HTML"
)

instructions="Você é um formatador e remetente de e-mails. Você recebe o corpo de um e-mail para ser enviado. \
Primeiro, você usa a ferramenta subject_tool para escrever um assunto para o e-mail e, em seguida, usa a ferramenta html_tool para converter o corpo em HTML. \
Finalmente, você usa a ferramenta send_html_email para enviar o e-mail com o assunto e o corpo em HTML."


emailer_agent = Agent(
    name="Gerenciador Email",
    instructions=instructions,
    tools=[subject_tool, html_tool, send_html_email],
    model="gpt-4o-mini",
    handoff_description="Formata e envia e-mails"
)



# GERENCIA
# --- Gerente de Vendas ---
sales_manager_instructions = """
Você é um Gerente de Vendas na ComplAI. Seu objetivo é encontrar o melhor e-mail de prospecção usando as ferramentas do agente de vendas.

Siga estas etapas cuidadosamente:
1. Gerar Rascunhos: Use todas as três ferramentas do agente de vendas para gerar três rascunhos de e-mail diferentes. Não prossiga até que os três rascunhos estejam prontos.

2. Avaliar e Selecionar: Analise os rascunhos e escolha o melhor e-mail, usando seu julgamento sobre qual é o mais eficaz.
Você pode usar as ferramentas várias vezes se não estiver satisfeito com os resultados da primeira tentativa.

3. Entregar para Envio: Entregue APENAS o rascunho de e-mail vencedor ao agente 'Gerente de E-mail'. O Gerente de E-mail cuidará da formatação e do envio.

Regras Cruciais:
- Você deve usar as ferramentas do agente de vendas para gerar os rascunhos — não os escreva você mesmo.
- Você deve entregar exatamente UM e-mail ao Gerente de E-mail — nunca mais de um.
"""
sales_manager = Agent(
    name="Gerente de Vendas",
    instructions=sales_manager_instructions,
    tools=[tool1, tool2, tool3],
    handoffs=[emailer_agent],
    model="gpt-4o-mini",
)
