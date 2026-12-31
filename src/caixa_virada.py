"""Transição do regime de caixa do Simples na apuração de dezembro/2026."""
from __future__ import annotations


def avaliar(dados: dict) -> dict:
    """Separa recebido de auferido por cliente e lista o que conferir."""
    clientes = dados.get("clientes") or []
    if not isinstance(clientes, list) or not clientes:
        return {"ok": False, "erro": "Informe a carteira de clientes.", "vazio": True}
    linhas, total_transicao = [], 0.0
    for c in clientes:
        if not isinstance(c, dict):
            return {"ok": False, "erro": "Cliente fora do formato esperado."}
        try:
            recebido = float(c.get("recebido_dezembro", 0))
            auferido = float(c.get("auferido_dezembro", 0))
            a_receber = float(c.get("a_receber", 0))
        except (TypeError, ValueError):
            return {"ok": False, "erro": "Valores da carteira precisam ser números."}
        if min(recebido, auferido, a_receber) < 0:
            return {"ok": False, "erro": "Receita negativa não entra na apuração."}
        transicao = round(a_receber, 2)
        total_transicao += transicao
        linhas.append({
            "cliente": str(c.get("nome", "sem nome")),
            "recebido_dezembro": recebido, "auferido_dezembro": auferido,
            "entra_na_transicao": transicao,
            "conferir": ("Receita auferida e não recebida entra na regra de "
                         "transição de dezembro." if transicao else
                         "Sem saldo a receber: conferir só a competência."),
        })
    return {"ok": True, "clientes": len(linhas), "linhas": linhas,
            "total_transicao": round(total_transicao, 2),
            "norma": "LC 214/2025, art. 517; Resoluções CGSN 190/2026 e 196/2026.",
            "leitura": "Dezembro fecha a transição; janeiro apura só o auferido."}
