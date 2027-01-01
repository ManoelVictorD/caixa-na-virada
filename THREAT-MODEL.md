# Modelo de ameaças: Caixa na Virada

## Superfícies

Vitrine estática no GitHub Pages, núcleo Python local e arquivos de dados do
recorte. Sem servidor próprio, sem conta, sem coleta de dado pessoal.

| Ameaça | Controle | Teste |
|---|---|---|
| Entrada maliciosa quebra a regra | Validação de tipo e faixa no núcleo, erro declarado | Testes unitários e fuzz de 3000 entradas |
| Dado externo injeta marcação na interface | Sem innerHTML; texto sempre por textContent | Gate de contrato e QA visual |
| Fonte vence e o número apodrece | Validade 2027-02-28 com gate que falha ao vencer | Workflow de frescor |
| Segredo vaza no repositório | Gitleaks, TruffleHog, secret scanning e push protection | Workflows de secret scan |
| Dependência vulnerável | Dependabot, pip-audit, dependency review e SBOM | CI de dependências |
| Cópia silenciosa do repositório | Canário de detecção plantado e conferido sem acesso | Workflow canary-trava |
| Console poluído esconde erro real | Console silencioso como gate | console-check e QA visual |

## N/A justificados

Autenticação, sessão e banco de dados: superfície inexistente nesta entrega
local e estática. Servidor público próprio: inexistente; a vitrine
estática publicada recebe ZAP baseline semanal contra a página no ar,
com regras documentadas em `.zap/rules.tsv`. HIL físico: superfície
inexistente neste tipo sem hardware.

## Catálogos e matriz (A57 a A65)

- A57 cobertura por catálogo: a tabela de ameaças acima é a linha
  deste produto no catálogo; classe nova entra aqui na mesma
  passada, com controle e teste nomeados.
- A58 ASVS por risco: vitrine estática sem autenticação e núcleo
  local sem conta, nível 1; validação de tipo, faixa e finitude dos
  valores em `src/caixa_virada.py` e `assets/app.js` é o controle
  central, porque número errado é o dano.
- A59 LLM e agente: sem IA Aplicada própria em tempo de uso, sem
  agente e sem MCP neste repo, N/A por superfície inexistente. A
  automação é regra determinística auditável, não geração.
- A60 KEV e inventário: SBOM CycloneDX no CI, Dependabot semanal
  com cooldown de 7 dias para pip, npm e actions, `pip-audit` e
  Socket firewall sobre o `tools-axe` cruzam o inventário com
  vulnerabilidades conhecidas.
- A61 SLSA e proveniência: actions fixadas por SHA de 40 hex com
  `.github/workflows/actions.lock` cobrindo todos os workflows e
  Scorecard publicado; a vitrine sai do commit, sem artefato manual.
- A62 superfícies: web responsiva e núcleo Python local são as
  superfícies reais; mobile nativo, desktop empacotado e IoT são
  N/A por superfície inexistente, com a mesma regra provada nos
  dois lados que existem.
- A63 humano: quem opera é o mantenedor; nenhum acesso de terceiro
  à carteira de clientes é necessário, porque ela nunca sai da
  máquina de quem usa.
- A64 detecção e resposta exercitada: sonda horária de uptime,
  plano em `INCIDENT-RESPONSE.md`, drill de rollback
  `scripts/drill_rollback.py` no CI e canário de cópia plantado.
- A65 matriz de testes por camada: `docs/MATRIZ-TESTES.md` lista
  cada camada com comando real e estado honesto, incluindo N/A
  justificado por superfície inexistente.

Tripwire de detecção (nunca acessar): https://cjr07uvwydp7px9dr76pgzrc9.canarytokens.com/
