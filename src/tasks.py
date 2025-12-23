from crewai import Task
from src.agents import analista_requisitos, especialista_testes, analista_riscos

tarefa_requisitos = Task(
    description="""
    Analise o seguinte requisito:

    "O sistema deve permitir que usuários realizem login com e-mail e senha."

    Gere uma análise clara com critérios de aceite.
    """,
    agent=analista_requisitos,
    expected_output="Uma análise detalhada do requisito com critérios de aceite claros, incluindo casos de sucesso e falha para login.",
    output_file='requisitos_python.md'
)

tarefa_testes = Task(
    description="""
    Com base na análise de requisitos, gere cenários de teste
   funcionais e não funcionais padrão e de borda, todos cenários devem estar escritos em BDD,
   informe também possíveis cenários que podem e devem ser automatizados utilizando Cypress e Cucumber.
    """,
    agent=especialista_testes,
    expected_output="Uma lista completa de cenários de teste em formato BDD (Given/When/Then) para casos funcionais, não funcionais e de borda, com sugestões de automação usando Cypress e Cucumber.",
    output_file='testes_python.md'
)

tarefa_riscos = Task(
    description="""
    Identifique riscos funcionais, técnicos e de segurança
    relacionados ao requisito analisado.
    """,
    agent=analista_riscos,
    expected_output="Uma lista de riscos funcionais, técnicos e de segurança identificados para o requisito de login, incluindo a descrição do risco e seu possível impacto.",
    output_file='riscos_python.md'
)