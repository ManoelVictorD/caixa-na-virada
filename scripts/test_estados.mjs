/* Estados da interface exercitados no núcleo JS real: vazio com
   próxima ação, erro com correção e resultado da transição.
   O estado carregando é exercitado no navegador pelo QA visual. */
import { createRequire } from "node:module";
import assert from "node:assert/strict";

const require = createRequire(import.meta.url);
const { calcular } = require("../assets/app.js");

const vazio = calcular({ carteira: "  \n " });
assert.match(vazio.vazio, /Nenhum cliente/);
assert.match(vazio.vazio, /nome;recebido;auferido;a receber/);

const erro = calcular({ carteira: "Loja A;10000;14000;-5" });
assert.match(erro.erro, /Valor a receber inválido em Loja A/);
assert.match(erro.erro, /maior ou igual a zero/);

const erroTexto = calcular({ carteira: "Loja A;10000;14000;abc" });
assert.match(erroTexto.erro, /inválido/);

const ok = calcular({ carteira: "Loja A;10000;14000;4000\nServiço B;5000;5000;0" });
assert.equal(ok.titulo, "2 cliente(s) na virada");
assert.match(ok.linhas[0], /transição de dezembro R\$ 4000\.00/);
assert.match(ok.linhas[2], /Total da carteira na transição: R\$ 4000\.00/);

console.log("estados ok: vazio, erro e resultado conferidos no núcleo JS");
