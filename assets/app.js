"use strict";

/* Regra da virada espelhada do núcleo Python em src/caixa_virada.py:
   dezembro fecha a transição com o auferido e não recebido de cada
   cliente; janeiro apura só a receita auferida. Estados da tela:
   carregando (skeleton com altura reservada), vazio (carteira sem
   cliente, com próxima ação) e erro (valor inválido, com correção). */
function calcular(v) {
  const linhas = ((v && v.carteira) || "").split("\n").filter((l) => l.trim());
  if (!linhas.length) {
    return { vazio: "Nenhum cliente na carteira ainda. " +
      "Escreva uma linha por cliente no formato nome;recebido;auferido;a receber " +
      "e calcule de novo." };
  }
  let total = 0;
  const saida = [];
  for (const l of linhas) {
    const p = l.split(";").map((s) => s.trim());
    const areceber = Number(p[3] || 0);
    if (!Number.isFinite(areceber) || areceber < 0) {
      return { erro: "Valor a receber inválido em " + (p[0] || "linha") +
        ". Confira o quarto campo da linha: ele precisa ser número maior ou igual a zero." };
    }
    total += areceber;
    saida.push(p[0] + ": transição de dezembro R$ " + areceber.toFixed(2) +
      (areceber ? " (auferido e não recebido)." : " (sem saldo)."));
  }
  saida.push("Total da carteira na transição: R$ " + total.toFixed(2));
  saida.push("Norma: LC 214/2025, art. 517; Resoluções CGSN 190/2026 e 196/2026.");
  return { titulo: linhas.length + " cliente(s) na virada", linhas: saida,
    selo: "dezembro fecha a transição" };
}

function mostrar(r) {
  const caixa = document.getElementById("resultado");
  caixa.removeAttribute("aria-busy");
  caixa.replaceChildren();
  if (r.vazio) {
    const p = document.createElement("p");
    p.className = "vazio"; p.textContent = r.vazio; caixa.append(p); return;
  }
  if (r.erro) {
    const p = document.createElement("p");
    p.className = "erro"; p.textContent = r.erro; caixa.append(p); return;
  }
  const h = document.createElement("h3"); h.textContent = r.titulo;
  const selo = document.createElement("p"); selo.className = "selo-tipo";
  selo.textContent = r.selo || "";
  const ul = document.createElement("ul");
  for (const linha of r.linhas) {
    const li = document.createElement("li"); li.textContent = linha; ul.append(li);
  }
  caixa.append(h, selo, ul);
}

function mostrarCarregando() {
  const caixa = document.getElementById("resultado");
  caixa.setAttribute("aria-busy", "true");
  caixa.replaceChildren();
  const aviso = document.createElement("p");
  aviso.className = "carregando-aviso";
  aviso.textContent = "Carregando a conferência da carteira...";
  caixa.append(aviso);
  for (let i = 0; i < 3; i++) {
    const barra = document.createElement("div");
    barra.className = "skeleton";
    barra.setAttribute("aria-hidden", "true");
    caixa.append(barra);
  }
}

function valorCarteira() {
  const campo = document.getElementById("f-carteira");
  return campo.type === "checkbox" ? campo.checked : campo.value;
}

if (typeof document !== "undefined") {
  document.getElementById("btn-calcular").addEventListener("click", () => {
    const botao = document.getElementById("btn-calcular");
    botao.disabled = true;
    mostrarCarregando();
    /* O cálculo é local e rápido; o estado carregando aparece de
       verdade, com altura reservada, e cede ao resultado no quadro
       seguinte, sem salto de layout. */
    requestAnimationFrame(() => {
      mostrar(calcular({ carteira: valorCarteira() }));
      botao.disabled = false;
    });
  });
  mostrar(calcular({ carteira: valorCarteira() }));
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = { calcular };
}
