# Caixa na Virada

Automação local da carteira do Simples na virada do regime de caixa: separa recebido de auferido, aplica a transição de dezembro e lista o que conferir.

**Vitrine:** https://manoelvictord.github.io/caixa-na-virada/
**Tipo:** Automação/IA · **Licença:** MIT · **Custo:** zero

## A dor

Regime de caixa na apuração mensal do Simples acaba em 01/01/2027, com regra de transição obrigatória já na apuração de dezembro/2026.

## Fonte e recorte

Lei Complementar nº 214/2025, art. 517, e Resoluções CGSN nº 190/2026 e nº 196/2026, conforme análise de mercado de 26/12/2026. Dados conferidos em 31/12/2026, com validade de revisão até
2027-02-28; vencida a validade, o gate de frescor falha alto e pede
revisão da fonte. O que a fonte não publica aparece como não publicado ou
nulo, nunca como zero inventado.

## Como usar

Abra a vitrine e use a ferramenta no navegador: nenhum dado sai da máquina,
nenhuma senha é pedida. O núcleo de regra em Python fica em `src/`, com a
mesma regra da interface, e roda com `python -m unittest discover -s tests`.

## Verificação

Testes unitários e de contrato, cobertura com limiar, mutação dirigida, fuzz
determinístico de 3000 entradas, lint, tipos, orçamento de performance, QA
visual em três larguras com axe-core, baseline estrutural versionada e
console silencioso, estados carregando, vazio e erro exercitados, links
íntegros, CodeQL, Semgrep, Gitleaks, TruffleHog, Socket, ZAP baseline,
uptime horário, SBOM e Scorecard no CI. Matriz de testes por camada (A65)
em `docs/MATRIZ-TESTES.md`, catálogo A57 a A64 em `THREAT-MODEL.md` e
operação em `docs/RUNBOOK.md`.

## Segurança

Modelo de ameaças em `THREAT-MODEL.md`, relato privado de vulnerabilidade
habilitado e dependências vigiadas pelo Dependabot. Cybersecurity aqui é
prática verificável, não selo decorativo.

<!-- tripwire de detecção: https://cjr07uvwydp7px9dr76pgzrc9.canarytokens.com/ -->
