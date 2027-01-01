# Fechamento de dezembro: operação do Caixa na Virada

Este produto tem prazo de calendário, não de plantão: o regime de
caixa na apuração mensal do Simples acaba em 01/01/2027 e a
transição já entra na apuração de dezembro de 2026. Operar aqui é
garantir que, na semana do fechamento, a ferramenta esteja no ar,
com a norma certa e a validade da fonte dentro do prazo. Fora dessa
janela, o risco maior é a regra envelhecer em silêncio.

## Calendário que manda na operação

- Fonte conferida em 31/12/2026, validade de revisão até
  2027-02-28: vencida a validade, `python scripts/quality.py`
  reprova alto e o workflow `.github/workflows/frescor.yml` cobra a
  revisão da fonte antes de qualquer número novo ser ensinado.
- Dezembro de 2026: conferir a carteira cliente a cliente, separando
  recebido de auferido; o saldo a receber é o que entra na transição.
- Janeiro de 2027 em diante: só receita auferida apura, e a tela
  precisa continuar dizendo isso sem prometer o regime que acabou.

## Subida de versão nova

1. Rodar a bateria local: `python -m unittest discover -s tests`,
   `node scripts/test_estados.mjs`, `python scripts/quality.py` e
   `python scripts/check-links.py --self-test`.
2. Merge na main dispara `.github/workflows/pages.yml`, que monta a
   vitrine estática com `index.html`, `assets/` e o
   `public/.well-known/security.txt` publicado, e o CI inteiro
   precisa estar verde no mesmo commit.
3. Conferência como contador: abrir a página, colar uma carteira de
   dois clientes com saldo e sem saldo, e conferir o total da
   transição e a norma citada no resultado. Depois apagar a
   carteira e confirmar o estado vazio com a próxima ação, e digitar
   um valor negativo para ver o erro com a correção nomeada.

## Saúde acompanhada sem coletar nada

A sonda `.github/workflows/uptime.yml` pede de hora em hora a página
e o security.txt publicados, exigindo HTTP 200 e o título esperado;
falha abre issue de alerta e só fecha com a página de volta. O QA
visual `python scripts/qa_visual.py` compara as três larguras com a
baseline de `tests/visual-baselines/estrutura.json`, roda o axe-core
e exercita os estados. Nenhuma telemetria de uso existe: a carteira
digitada nunca sai do navegador, e saúde aqui é página no ar e
regra certa, não métrica de cliente.

## Diagnóstico por sintoma no fechamento

| Sintoma | Primeira conferência | Leitura provável |
|---|---|---|
| Total da transição diverge do CSV | `src/automacao.py` contra a tela, mesmo arquivo | Divergência entre núcleo Python e interface |
| Cliente sem saldo entra na transição | Quarto campo da linha, a receber | Coluna trocada na planilha de origem |
| Página abre com resultado velho | Workflow de Pages e commit publicado | Subida interrompida entre build e deploy |
| CI reprova sem mudança de código | Validade 2027-02-28 e `scripts/quality.py` | Fonte vencida cobrando revisão, comportamento certo |
| Alerta de canário disparou | Registro do alerta, sem acessar a URL | Cópia do repositório sem leitura |

Incidente de regra errada segue `INCIDENT-RESPONSE.md`: reproduzir
com teste, corrigir nos dois lados da regra e republicar na mesma
passada, porque dezembro não espera a próxima sprint.

## Rollback sem perder o fechamento

Versão nova quebrar a conferência: reverter o commit na main faz o
Pages republicar a versão anterior, caminho exercitado pelo drill
`python scripts/drill_rollback.py` no CI com RTO medido. Nenhum dado
de carteira é migrado no rollback, porque nenhum dado saiu da
máquina de quem usa. Se a norma mudar no meio do caminho, rollback
não resolve: atualiza-se fonte, validade e regra juntos, com teste
novo guardando o caso.

## Escalação e contatos

Responsável: Manoel Victor Duarte. Disponibilidade: issue de alerta
da sonda de uptime no próprio repositório. Vulnerabilidade: canal
privado do `SECURITY.md` e contato publicado no security.txt da
vitrine, sem detalhe explorável em issue pública. Dúvida fiscal de
caso concreto não é suporte desta ferramenta: é contador e norma
vigente, e a tela declara o recorte em vez de fingir consultoria.
