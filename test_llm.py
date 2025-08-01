from models.ai_llm import RequirementsAI

ai = RequirementsAI()
res = ai.generar_requisitos("Funcionales", "Una plataforma para clases online en tiempo real.")
print(res)
