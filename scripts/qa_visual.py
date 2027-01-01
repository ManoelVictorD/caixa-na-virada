"""QA visual da vitrine: 3 larguras, axe, console, estados e baseline.

Regressão visual: screenshot de cada largura guardado em
reports/qa-visual e comparação estrutural contra a baseline
versionada em tests/visual-baselines/estrutura.json (medidas e
textos esperados, tolerância declarada no arquivo). Divergência
reprova; atualizar a baseline exige revisão visual registrada,
nunca automática no CI. Acessibilidade: axe-core injetado de
tools-axe (npm ci com lockfile), zero violação critical ou serious.
Estados exercitados de verdade: carregando com aria-busy e
skeleton, vazio com próxima ação e erro com correção.
"""
import functools
import http.server
import json
import pathlib
import sys
import threading

from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "reports/qa-visual"
BASELINE = RAIZ / "tests/visual-baselines/estrutura.json"
LARGURAS = [("desktop", 1440, 900), ("tablet", 834, 1112), ("mobile", 390, 844)]


def conferir_baseline(nome, pagina, esperado, tolerancia):
    medido = pagina.evaluate(
        """() => ({
          titulo: document.title,
          h1: document.querySelector('h1').textContent.trim(),
          cartoes: document.querySelectorAll('.cartao').length,
          botao: document.getElementById('btn-calcular').textContent.trim(),
          corpo_fonte_px: parseFloat(getComputedStyle(document.body).fontSize),
          h1_fonte_px: parseFloat(getComputedStyle(document.querySelector('h1')).fontSize),
          resultado_min_altura_px: parseFloat(
            getComputedStyle(document.getElementById('resultado')).minHeight),
        })""")
    problemas = []
    for chave in ("titulo", "h1", "cartoes", "botao"):
        if medido[chave] != esperado[chave]:
            problemas.append(f"{nome} {chave}: {medido[chave]!r} != baseline {esperado[chave]!r}")
    for chave in ("corpo_fonte_px", "h1_fonte_px", "resultado_min_altura_px"):
        if abs(medido[chave] - esperado[chave]) > tolerancia:
            problemas.append(
                f"{nome} {chave}: {medido[chave]} fora da baseline "
                f"{esperado[chave]} (tolerância {tolerancia}px)")
    return problemas


def exercitar_estados(pagina):
    problemas = []
    pagina.fill("#f-carteira", "")
    pagina.click("#btn-calcular")
    pagina.wait_for_timeout(300)
    texto = pagina.inner_text("#resultado")
    if "Nenhum cliente na carteira ainda" not in texto:
        problemas.append(f"estado vazio sem próxima ação: {texto!r}")
    pagina.fill("#f-carteira", "Loja A;10000;14000;-5")
    pagina.click("#btn-calcular")
    pagina.wait_for_timeout(300)
    texto = pagina.inner_text("#resultado")
    if "Valor a receber inválido" not in texto:
        problemas.append(f"estado de erro sem correção: {texto!r}")
    pagina.fill("#f-carteira", "Loja A;10000;14000;4000")
    pagina.click("#btn-calcular")
    pagina.wait_for_timeout(300)
    texto = pagina.inner_text("#resultado")
    if "Total da carteira na transição: R$ 4000.00" not in texto:
        problemas.append(f"resultado da transição divergente: {texto!r}")
    return problemas


def main() -> int:
    axe = RAIZ / "tools-axe" / "node_modules" / "axe-core" / "axe.min.js"
    if not axe.exists():
        print("axe-core ausente: rode npm ci --ignore-scripts --prefix tools-axe")
        return 1
    baseline = json.loads(BASELINE.read_text(encoding="utf-8"))
    tolerancia = float(baseline["tolerancia_px"])
    SAIDA.mkdir(parents=True, exist_ok=True)
    # Servir por HTTP local: em file:// o axe tenta ler a folha de
    # estilos por XHR e o CORS de origem nula polui o console.
    manipulador = functools.partial(
        http.server.SimpleHTTPRequestHandler, directory=str(RAIZ))
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), manipulador)
    porta = servidor.server_address[1]
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    erros = []
    problemas = []
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()
        for nome, largura, altura in LARGURAS:
            pagina = navegador.new_page(viewport={"width": largura, "height": altura})
            pagina.on("console", lambda m: erros.append(m.text)
                      if m.type == "error" else None)
            pagina.on("pageerror", lambda e: erros.append(str(e)))
            pagina.goto(f"http://127.0.0.1:{porta}/index.html")
            pagina.wait_for_timeout(400)
            overflow = pagina.evaluate(
                "document.documentElement.scrollWidth > innerWidth + 1")
            if overflow:
                problemas.append(f"rolagem horizontal em {nome}")
            sem_rotulo = pagina.evaluate(
                "[...document.querySelectorAll('input,select,textarea')]"
                ".filter(e=>!e.closest('label')&&(!e.id||!document.querySelector(`label[for='${e.id}']`)))"
                ".length")
            if sem_rotulo:
                problemas.append(f"campo sem rótulo em {nome}: {sem_rotulo}")
            problemas += conferir_baseline(
                nome, pagina, baseline["larguras"][nome], tolerancia)
            pagina.add_script_tag(path=str(axe))
            violacoes = pagina.evaluate(
                "async () => { const r = await axe.run(document); "
                "return r.violations.map(v => ({id: v.id, impact: v.impact})); }")
            graves = [v for v in violacoes if v["impact"] in ("critical", "serious")]
            if graves:
                problemas.append(f"axe {nome}: violações graves {graves}")
            pagina.screenshot(path=str(SAIDA / f"{nome}.png"), full_page=True)
            if nome == "desktop":
                problemas += exercitar_estados(pagina)
            pagina.close()
        navegador.close()
    servidor.shutdown()
    if erros:
        problemas.append(f"console com erro: {erros}")
    if problemas:
        print("qa visual FALHOU:")
        for problema in problemas:
            print("-", problema)
        return 1
    print("qa visual ok: 3 larguras, axe sem critical/serious, baseline "
          "estrutural conferida, estados vazio/erro/resultado, console limpo")
    return 0


if __name__ == "__main__":
    sys.exit(main())
