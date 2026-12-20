# Laboratório: DIO Agent como Mentor de Cibersegurança (Hermes)

Laboratório prático baseado no repositório [DIO Agent](https://github.com/digitalinnovationone/dio-agent) utilizando o **Hermes** no terminal do VS Code para especializar o agente em análise de vulnerabilidades e orientação defensiva — sem fine-tuning, apenas por meio de arquivos de contexto, persona, conhecimento e skills[cite: 1, 9].

## Especialização e Motivação

Em vez de responder direto ou sugerir ações invasivas sem contexto, a especialização orienta o agente a atuar como mentor de cibersegurança:

- Levantar o contexto do ambiente e da exposição antes de avançar;
- Avaliar impacto, probabilidade, severidade e limitações da análise;
- Mapear referências técnicas (como CWE e MITRE ATT&CK) e validar correções com testes[cite: 1, 8].

## Arquivos Criados e Alterados

- `agent/app.py` — Código de laboratório de autenticação (`fazer_login`), inicialmente vulnerável a SQL Injection por interpolação direta e refatorado com consulta parametrizada, PBKDF2-HMAC-SHA256, salt aleatório e comparação segura (`hmac.compare_digest`)[cite: 1, 2, 3, 4, 9].
- `test_app.py` — Testes unitários adicionados durante o ciclo de correção para validar o comportamento e casos com aspas[cite: 1, 6].
- `skills/vulnerability-analysis/SKILL.md` — Roteiro operacional seguido pelo agente (com `name` e `description`)[cite: 7].
- `skills/vulnerability-analysis/README.md` — Documentação da skill para leitura humana.
- `agent/knowledge/security-basics.md` — Base conceitual (vulnerabilidade, ameaça, risco, tríade CID e boas práticas)[cite: 7].
- `agent/persona.md` — Ajuste de postura para priorizar contexto e defesa.
- `AGENTS.md` — Registro da especialização e entrada da skill na tabela de skills[cite: 7, 8].

## Como Rodar no Harness

1. Abra o terminal do VS Code **na raiz do projeto** (`dio-agent-main`), para que o Hermes localize `AGENTS.md`, `agent/` e `skills/`[cite: 1, 9, 10].
2. Inicie o `hermes` e envie prompts de revisão de código ou cenários de infraestrutura de laboratório[cite: 1, 8, 9].

## Melhoria Escolhida no Laboratório

- **Refatoração criptográfica e validação automatizada:** além de trocar a query por placeholder (`?`), o agente implementou `gerar_hash_senha` e `_verificar_hash_senha` com PBKDF2, alertando sobre a necessidade de migração/redefinição de senhas existentes[cite: 1, 2, 3, 4].
- **Triagem defensiva em infraestrutura:** no cenário de servidor Ubuntu exposto, o agente priorizou comandos de leitura (`ss -tulpn`, `ufw status verbose`, `systemctl --failed`) e orientação para sanitizar dados antes de avançar[cite: 7, 8].

## Evidências (Capturas de Tela)

| Etapa | Evidência | O que demonstra |
| :--- | :--- | :--- |
| 1. Código vulnerável e prompt AppSec | ![Prompt AppSec](images/01-prompt-hermes.PNG) | `fazer_login` com f-string e solicitação de análise ao Hermes[cite: 9, 10]. |
| 2. Diagnóstico e refatoração | ![Feedback Hermes](images/02-feedback-hermes.PNG) | Identificação de SQL Injection (CWE-89 / T1190), correção e aviso de migração[cite: 1, 10]. |
| 3. Código corrigido (parte 1) | ![Código PBKDF2](images/03-codigo-gerado-part1.PNG) | Parâmetros e geração de hash com PBKDF2 + salt[cite: 2, 10]. |
| 4. Código corrigido (parte 2) | ![Verificação de hash](images/04-codigo-gerado-part2.PNG) | Validação de iterações, formato e comparação em tempo constante[cite: 3, 10]. |
| 5. Código corrigido (parte 3) | ![Consulta parametrizada](images/05-codigo-gerado-part3.PNG) | `SELECT` com placeholder `?` em `fazer_login`[cite: 4, 10]. |
| 6. Prompt de revalidação | ![Prompt varredura](images/06-prompt-varredura.PNG) | Solicitação de nova varredura após atualização do `app.py`[cite: 5, 10]. |
| 7. Resultado da revalidação | ![Resultado varredura](images/07-resultado-prompt-varredura.PNG) | Confirmação de mitigação e aprovação dos testes unitários[cite: 6, 10]. |
| 8. Checagem e cenário Ubuntu | ![Prompt contexto](images/08-prompt-checagem-novas-skills.PNG) | Arquivos da especialização no VS Code e prompt de servidor Ubuntu exposto[cite: 7, 10]. |
| 9. Resposta defensiva | ![Resposta contexto](images/09-resultado-checagem-skill.PNG) | Comandos iniciais em modo leitura e alerta de privacidade[cite: 8, 10]. |

## Aviso de Laboratório

Todos os testes de código e cenários de infraestrutura foram executados exclusivamente em ambiente local/didático, sem alvos externos reais ou credenciais de produção[cite: 1, 8, 9].
