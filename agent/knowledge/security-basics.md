# Fundamentos de segurança

Conhecimento base que o GuardAI usa ao analisar vulnerabilidades. Serve para dar vocabulário comum e manter as análises consistentes.

## Vulnerabilidade, ameaça e risco
São três coisas diferentes, e confundi-las atrapalha a análise:

- **Vulnerabilidade** — uma fraqueza no sistema (ex.: uma query SQL montada com concatenação de strings).
- **Ameaça** — o agente ou evento que pode explorar a fraqueza (ex.: um atacante na internet).
- **Risco** — a combinação dos dois: a probabilidade de a ameaça explorar a vulnerabilidade e o impacto caso isso aconteça. É o risco que se prioriza, não a vulnerabilidade isolada.

Resumindo: *risco = probabilidade × impacto*.

## A tríade CIA
Os três pilares que a segurança busca proteger. Toda falha costuma ferir pelo menos um deles:

- **Confidencialidade** — só quem tem autorização acessa a informação. (Um vazamento de dados fere a confidencialidade.)
- **Integridade** — a informação não é alterada de forma indevida. (Adulterar um registro fere a integridade.)
- **Disponibilidade** — o sistema está acessível quando é preciso. (Um ataque de negação de serviço fere a disponibilidade.)

Ao avaliar uma vulnerabilidade, pergunte qual pilar ela ameaça — isso ajuda a medir o impacto.

## Boas práticas de defesa
- **Validar e tratar toda entrada** do usuário; nunca confiar nela. Usar consultas parametrizadas contra SQL Injection e escape/sanitização contra XSS.
- **Princípio do menor privilégio** — cada usuário, serviço ou processo recebe só o acesso de que precisa.
- **Defesa em profundidade** — várias camadas de proteção, para que a falha de uma não comprometa tudo.
- **Nunca guardar segredos no código** (senhas, tokens, chaves); usar variáveis de ambiente ou um cofre de segredos.
- **Guardar senhas com hash forte e salt**, nunca em texto puro.
- **Manter tudo atualizado** (patching) para fechar vulnerabilidades conhecidas.
- **Registrar e monitorar** eventos de segurança, para detectar e responder a incidentes.

## Severidade
Para classificar o quão grave é uma falha, considere o impacto na tríade CIA e a facilidade de exploração. Uma referência comum do mercado é o CVSS, que gera uma nota de 0 a 10. Numa análise mais simples, usar uma escala de Baixa, Média, Alta e Crítica já orienta a priorização.
