"use strict";

function calcular(v){
  const linhas=(v.carteira||"").split("\n").filter(l=>l.trim());
  if(!linhas.length) return {erro:"Informe ao menos um cliente."};
  let total=0; const saida=[];
  for(const l of linhas){
    const p=l.split(";").map(s=>s.trim());
    const areceber=Number(p[3]||0);
    if(!(areceber>=0)) return {erro:"Valor a receber inválido em "+(p[0]||"linha")+"."};
    total+=areceber;
    saida.push(p[0]+": transição de dezembro R$ "+areceber.toFixed(2)+
      (areceber?" (auferido e não recebido).":" (sem saldo)."));
  }
  saida.push("Total da carteira na transição: R$ "+total.toFixed(2));
  saida.push("Norma: LC 214/2025, art. 517; Resoluções CGSN 190/2026 e 196/2026.");
  return {titulo:linhas.length+" cliente(s) na virada",linhas:saida,selo:"dezembro fecha a transição"};
}

function mostrar(r) {
  const caixa = document.getElementById("resultado");
  caixa.replaceChildren();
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
document.getElementById("btn-calcular").addEventListener("click", () => {
  mostrar(calcular({
    carteira: document.getElementById("f-carteira").type === "checkbox" ? document.getElementById("f-carteira").checked : document.getElementById("f-carteira").value
  }));
});
mostrar(calcular({
    carteira: document.getElementById("f-carteira").type === "checkbox" ? document.getElementById("f-carteira").checked : document.getElementById("f-carteira").value
}));
