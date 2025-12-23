from crewai import Crew
from src.agents import analista_requisitos
from src.tasks import tarefa_requisitos, tarefa_testes, tarefa_riscos
from dotenv import load_dotenv
import os

load_dotenv()
 
assert os.getenv("OPENAI_API_KEY"), "OPENAI_API_KEY não encontrada"

crew_qa = Crew(
    agents=[
        analista_requisitos,
        especialista_testes,
        analista_riscos
    ],
    tasks=[
        tarefa_requisitos,
        tarefa_testes,
        tarefa_riscos
    ],
    verbose=True
)

resultado = crew_qa.kickoff()
print(resultado)