"""Automação de carteira: lê CSV e gera o relatório da transição."""
from __future__ import annotations

import csv
import io
import json
import sys

from caixa_virada import avaliar


def processar(texto_csv: str) -> dict:
    linhas = list(csv.DictReader(io.StringIO(texto_csv)))
    clientes = [{
        "nome": l.get("nome", "sem nome"),
        "recebido_dezembro": float(l.get("recebido_dezembro") or 0),
        "auferido_dezembro": float(l.get("auferido_dezembro") or 0),
        "a_receber": float(l.get("a_receber") or 0),
    } for l in linhas]
    return avaliar({"clientes": clientes})


if __name__ == "__main__":
    print(json.dumps(processar(sys.stdin.read()), ensure_ascii=False, indent=2))
