# Resposta a incidente: Caixa na Virada

Produto local e estático: a carteira do Simples é digitada no
navegador ou lida de CSV na máquina de quem usa, sem conta, sem
servidor próprio e sem coleta. Incidente aqui tem três formas reais:
regra fiscal errada ensinada pela ferramenta, vitrine fora do ar ou
adulterada, e segredo ou dependência comprometida no repositório.
Regra errada é o mais grave, porque dezembro de 2026 é a apuração da
transição e número errado vira decisão contábil errada.

## Regra errada ou fonte vencida

1. Confirmar o sintoma contra a norma citada: Lei Complementar
   nº 214/2025, art. 517, e Resoluções CGSN nº 190/2026 e
   nº 196/2026, com validade de revisão até 2027-02-28 declarada em
   `README.md` e cobrada por `scripts/quality.py`.
2. Reproduzir com a carteira mínima que expõe o erro, em
   `tests/test_core.py`, antes de corrigir: correção sem teste que
   falhava não prova nada.
3. Corrigir nos dois lados da mesma regra, núcleo em
   `src/caixa_virada.py` e interface em `assets/app.js`, porque
   divergência entre eles é o defeito clássico deste produto.
4. Rodar `python -m unittest discover -s tests`, `python scripts/quality.py`
   e republicar; registrar causa e correção no `CHANGELOG.md`.

## Vitrine fora do ar ou adulterada

A sonda `.github/workflows/uptime.yml` verifica de hora em hora a
página e o `security.txt` publicados e abre issue de alerta na
falha. Contenção: reverter o commit suspeito na main, o que faz
`.github/workflows/pages.yml` republicar a versão anterior, e só
fechar o alerta com página respondendo 200 e título conferido.
Conteúdo adulterado sem commit correspondente é tratado como
comprometimento de conta: trocar credenciais do mantenedor, revisar
workflows e actions fixadas por SHA em
`.github/workflows/actions.lock`, e relatar pelo canal privado do
`SECURITY.md`.

## Segredo vazado ou dependência comprometida

1. Revogar e rotacionar o segredo na origem antes de qualquer outra
   coisa; apagar do histórico não desfaz vazamento.
2. Dependência: `pip-audit` e o Socket firewall no CI apontam o
   pacote; atualizar com lockfile e rodar a suíte inteira, nunca
   silenciar o alerta.
3. Canário de detecção disparado significa cópia do repositório sem
   leitura: registrar data e origem do alerta, sem acessar a URL de
   novo, e revisar se algum segredo real acompanhava a cópia.

## Dado pessoal

Este produto não coleta dado pessoal: nome de cliente digitado na
carteira fica no navegador e no CSV local. Se um relato trouxer dado
pessoal de terceiro, avaliar na mesma passada se há risco relevante
aos titulares conforme a LGPD, Lei 13.709/2018, art. 48, e a
Resolução CD/ANPD 15/2024; registrar a avaliação mesmo quando a
conclusão for não comunicar, com data, decisão e prova.

## Fechamento

Incidente só fecha com causa nomeada, correção publicada, CI verde
no HEAD e registro no `CHANGELOG.md`. Silêncio da sonda não é prova
de recuperação: prova é página no ar, regra conferida e teste novo
guardando o caso que falhou.
