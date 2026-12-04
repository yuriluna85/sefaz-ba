"""Lê os gabaritos finais do CNU 2024 e grava cadernos únicos em JSON.
Uso: parse_cnu.py <pasta_cnu> <saida_json>"""
import json, os, re, sys
import fitz

pasta, saida = sys.argv[1], sys.argv[2]
cadernos = []
for turno in ("manha", "tarde"):
    pdf = os.path.join(pasta, f"cpnu2024_gabaritosoficiais_todos-os-blocos-{turno}.pdf")
    texto = "\n".join(p.get_text() for p in fitz.open(pdf))
    # junta cabeçalhos quebrados em duas linhas
    linhas = [l.strip() for l in texto.splitlines()]
    atual = None
    buf = ""
    for l in linhas:
        if l.startswith("BLOCO"):
            buf = l
            if "GABARITO" in l:
                atual = {"turno": turno, "titulo": buf, "respostas": {}}
                cadernos.append(atual)
                buf = ""
            continue
        if buf and "GABARITO" in l:
            atual = {"turno": turno, "titulo": f"{buf} {l}", "respostas": {}}
            cadernos.append(atual)
            buf = ""
            continue
        m = re.fullmatch(r"(\d+)\s*-\s*(.+)", l)
        if m and atual is not None:
            atual["respostas"][int(m.group(1))] = m.group(2).strip()

unicos = {}
for c in cadernos:
    seq = tuple(c["respostas"][k] for k in sorted(c["respostas"]))
    chave = (c["turno"], seq)
    if chave in unicos:
        unicos[chave]["repetido_em"].append(c["titulo"])
    else:
        unicos[chave] = {**c, "repetido_em": [], "n": len(seq)}

valores = {}
for c in cadernos:
    for v in c["respostas"].values():
        valores[v] = valores.get(v, 0) + 1
print("cadernos lidos:", len(cadernos), "| únicos:", len(unicos))
print("valores encontrados no gabarito:", valores)
for u in unicos.values():
    print(f"- [{u['turno']}] {u['titulo'][:110]} | {u['n']} questões | repetido em {len(u['repetido_em'])}")
out = [{"turno": u["turno"], "titulo": u["titulo"], "n": u["n"],
        "respostas": {str(k): v for k, v in sorted(u["respostas"].items())},
        "repetido_em": u["repetido_em"]} for u in unicos.values()]
json.dump(out, open(saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
