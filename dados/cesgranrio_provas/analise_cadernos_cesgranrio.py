"""Perfil de redação das questões objetivas da Cesgranrio, medido nos cadernos oficiais.

Complementa analise_gabaritos_cesgranrio.py. Mede, por questão (anuladas fora):
- se a alternativa correta é a mais longa ou a mais curta (o "chute na maior alternativa");
- se as alternativas vêm ordenadas (alfabética ou numérica crescente);
- formato do enunciado: termina em pergunta, em frase incompleta ou em dois-pontos;
- comando negativo (EXCETO, INCORRETA, NÃO) e formato de itens (I, II, III).

Cadernos: CNU 2024, tarde, gabarito 1 dos blocos 1 a 7 (nível superior), e BNDES 2024, manhã,
Provas 2, 3, 7, 8, 10 e 11 (Cibersegurança, Desenvolvimento, Ciências Contábeis, Ciência de
Dados, Direito e Economia), com as 35 questões básicas contadas uma vez só.
Uso: python -P analise_cadernos_cesgranrio.py   Saída: resultado_analise_cadernos.json
"""
import json
import os
import re
import sys
import unicodedata
from collections import Counter

import fitz
from scipy import stats

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
from analise_gabaritos_cesgranrio import segmentos_bndes  # noqa: E402

LETRAS = "ABCDE"
RUIDO = re.compile(
    r"^(CONCURSO PÚBLICO|NACIONAL UNIFICADO|PROVA \d+ - GABARITO|E ADMINISTRAÇÃO PÚBLICA|BLOCO \d|EIXO \d|"
    r"RASCUNHO|BNDES|MANHÃ|TARDE|PROVA \d+ - ANALISTA|CONHECIMENTOS|LÍNGUA|\d{1,2}$)", re.I)


def texto_limpo(pdf, pagina_inicial=1):
    doc = fitz.open(pdf)
    paginas = [doc[p].get_text().replace("­\n", "").replace("­", "")
               for p in range(pagina_inicial - 1, doc.page_count)]
    # cabeçalho e rodapé: linha que se repete em várias páginas (ex.: "DADOS E INFORMAÇÃO")
    freq = Counter(l for t in paginas for l in {x.strip() for x in t.splitlines()} if l)
    limite = max(3, int(0.3 * len(paginas)))
    repetidas = {l for l, c in freq.items()
                 if c >= limite and not re.match(r"^\([A-E]\)", l) and not re.fullmatch(r"\d{1,2}", l)}
    linhas = []
    for t in paginas:
        ls = [l for l in t.splitlines() if l.strip() not in repetidas]
        # a primeira linha de cada página é o número da página; não é número de questão
        while ls and not ls[0].strip():
            ls.pop(0)
        if ls and re.fullmatch(r"\d{1,2}", ls[0].strip()):
            ls.pop(0)
        linhas.extend(ls)
    return linhas


def separar_questoes(linhas):
    """Questão = número sozinho na linha, seguido de enunciado e (A) a (E)."""
    texto = "\n".join(linhas)
    padrao = re.compile(
        r"\n(\d{1,2})\s*\n(?P<enunciado>(?:(?!\n\d{1,2}\s*\n\(A\)).)*?)\(A\)(?P<A>.*?)\(B\)(?P<B>.*?)\(C\)(?P<C>.*?)"
        r"\(D\)(?P<D>.*?)\(E\)(?P<E>.*?)(?=\n\d{1,2}\s*\n|\Z)", re.S)
    questoes = []
    ultimo = 0
    for m in padrao.finditer(texto):
        # só aceita números em sequência crescente e próxima (evita número de página ou de tabela)
        num = int(m.group(1))
        if not (ultimo < num <= ultimo + 3) and not (ultimo == 0 and num in (1, 36)):
            continue
        ultimo = num
        def limpa(s):
            ls = [l for l in s.splitlines() if l.strip() and not RUIDO.match(l.strip())]
            return re.sub(r"\s+", " ", " ".join(ls)).strip()
        questoes.append({"numero": int(m.group(1)), "enunciado": limpa(m.group("enunciado")),
                         "alternativas": {l: limpa(m.group(l)) for l in LETRAS}})
    return questoes


def normaliza(s):
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def numero(s):
    m = re.fullmatch(r"[R$\s]*(-?[\d.]+(?:,\d+)?)\s*%?\.?", s.strip())
    if not m:
        return None
    try:
        return float(m.group(1).replace(".", "").replace(",", "."))
    except ValueError:
        return None


def ordenacao(alts):
    vals = [alts[l] for l in LETRAS]
    nums = [numero(v) for v in vals]
    if all(n is not None for n in nums):
        return "numerica_crescente" if nums == sorted(nums) else ("numerica_decrescente" if nums == sorted(nums, reverse=True) else "numerica_sem_ordem")
    chaves = [normaliza(v) for v in vals]
    return "alfabetica" if chaves == sorted(chaves) else "sem_ordem"


def carregar():
    gab_cnu = json.load(open(os.path.join(BASE, "cnu2024_cadernos_unicos.json"), encoding="utf-8"))
    conjuntos = []
    for b in range(1, 8):
        g = next(c for c in gab_cnu if c["turno"] == "tarde" and f"BLOCO {b} " in c["titulo"] + " "
                 and "GABARITO 1" in c["titulo"])
        conjuntos.append((f"CNU 2024 bloco {b}", os.path.join(BASE, "cnu2024", f"caderno_tarde_b{b}.pdf"),
                          {int(k): v for k, v in g["respostas"].items()}, set(range(1, 51))))
    segs, _ = segmentos_bndes()
    basicos = segs[0]["respostas"]
    provas = {"ciber": 2, "desenv": 3, "contabeis": 7, "dados": 8, "direito": 10, "economia": 11}
    for i, (arq, p) in enumerate(provas.items()):
        esp = segs[p]["respostas"]
        gab = {n + 1: r for n, r in enumerate(basicos)}
        gab.update({36 + n: r for n, r in enumerate(esp)})
        alvo = set(range(1, 71)) if i == 0 else set(range(36, 71))  # básicas contadas uma vez
        conjuntos.append((f"BNDES 2024 prova {p}", os.path.join(BASE, "bndes2024", f"objetiva_{arq}.pdf"), gab, alvo))
    return conjuntos


def main():
    registros, avisos = [], []
    for nome, pdf, gab, alvo in carregar():
        qs = [q for q in separar_questoes(texto_limpo(pdf)) if q["numero"] in alvo]
        vistos = {q["numero"] for q in qs}
        faltam = sorted(alvo - vistos)
        if faltam:
            avisos.append(f"{nome}: {len(faltam)} questões não lidas pelo parser: {faltam[:15]}")
        dup = [n for n, c in Counter(q["numero"] for q in qs).items() if c > 1]
        if dup:
            avisos.append(f"{nome}: números duplicados descartados {dup}")
            qs = [q for q in qs if q["numero"] not in dup]
        for q in qs:
            correta = gab.get(q["numero"])
            if correta not in LETRAS:
                continue
            tam = {l: len(q["alternativas"][l]) for l in LETRAS}
            if min(tam.values()) == 0:
                avisos.append(f"{nome} q{q['numero']}: alternativa vazia, descartada")
                continue
            maior = max(tam.values())
            menor = min(tam.values())
            enun = q["enunciado"].rstrip()
            registros.append({
                "fonte": nome, "numero": q["numero"], "correta": correta,
                "correta_e_a_maior": tam[correta] == maior, "empate_maior": sum(v == maior for v in tam.values()),
                "correta_e_a_menor": tam[correta] == menor, "empate_menor": sum(v == menor for v in tam.values()),
                "ordenacao": ordenacao(q["alternativas"]),
                "fim_enunciado": "pergunta" if enun.endswith("?") else ("dois_pontos" if enun.endswith(":") else
                                 ("ponto" if enun.endswith(".") else "frase_incompleta")),
                "comando_negativo": bool(re.search(r"\b(EXCETO|INCORRETA|INCORRETO|NÃO)\b", enun)),
                "formato_itens": bool(re.search(r"\bI\s*[-–]\s.*\bII\s*[-–]\s", enun)) or "o que se afirma em" in enun,
                "media_tamanho_alternativas": round(sum(tam.values()) / 5, 1),
                "tamanhos": [tam[l] for l in LETRAS],
                "escadinha_crescente": all(tam[a] <= tam[b] for a, b in zip(LETRAS, LETRAS[1:])),
            })
    n = len(registros)
    # acerto esperado do chute "maior alternativa" (empates divididos)
    acerto_maior = sum(r["correta_e_a_maior"] / r["empate_maior"] for r in registros) / n
    acerto_menor = sum(r["correta_e_a_menor"] / r["empate_menor"] for r in registros) / n
    k_maior = sum(1 for r in registros if r["correta_e_a_maior"] and r["empate_maior"] == 1)
    sem_empate = sum(1 for r in registros if r["empate_maior"] == 1)
    p_maior = stats.binomtest(k_maior, sem_empate, 0.2).pvalue
    ordem = Counter(r["ordenacao"] for r in registros)
    resultado = {
        "questoes_analisadas": n,
        "por_fonte": dict(Counter(r["fonte"] for r in registros)),
        "chute_maior_alternativa": {"taxa_acerto": round(acerto_maior, 4), "acaso": 0.2,
                                    "sem_empate": sem_empate, "acertos_sem_empate": k_maior,
                                    "p_valor_binomial": round(float(p_maior), 4)},
        "chute_menor_alternativa": {"taxa_acerto": round(acerto_menor, 4), "acaso": 0.2},
        "ordenacao_alternativas": dict(ordem),
        "ordenacao_pct": {k: round(100 * v / n, 1) for k, v in ordem.items()},
        "fim_do_enunciado_pct": {k: round(100 * v / n, 1) for k, v in Counter(r["fim_enunciado"] for r in registros).items()},
        "comando_negativo_pct": round(100 * sum(r["comando_negativo"] for r in registros) / n, 1),
        "formato_itens_pct": round(100 * sum(r["formato_itens"] for r in registros) / n, 1),
        "avisos_parser": avisos,
    }
    # layout em "escadinha": tamanho médio por letra e correlação posição x tamanho
    import numpy as np
    tams = np.array([r["tamanhos"] for r in registros], dtype=float)
    relativo = tams / tams.mean(axis=1, keepdims=True)
    rho, p_rho = stats.spearmanr(np.tile(np.arange(5), len(tams)), relativo.ravel())
    resultado["layout_alternativas"] = {
        "tamanho_relativo_medio_por_letra": {l: round(float(relativo[:, i].mean()), 3) for i, l in enumerate(LETRAS)},
        "pct_escadinha_crescente_completa": round(100 * sum(r["escadinha_crescente"] for r in registros) / n, 1),
        "pct_escadinha_se_fosse_aleatorio": round(100 / 120, 2),
        "spearman_posicao_tamanho": round(float(rho), 3), "p_valor": float(p_rho),
        "maior_alternativa_por_letra": dict(Counter(LETRAS[int(np.argmax(t))] for t in tams
                                                    if (t == t.max()).sum() == 1)),
    }
    # a correta é a maior com frequência diferente de quando ela cai em cada letra?
    sub_e = [r for r in registros if r["correta"] == "E"]
    resultado["layout_alternativas"]["quando_correta_e_E_ela_e_a_maior_pct"] = round(
        100 * sum(r["correta_e_a_maior"] for r in sub_e) / len(sub_e), 1)
    sub_ne = [r for r in registros if r["correta"] != "E"]
    resultado["layout_alternativas"]["quando_correta_nao_e_E_ela_e_a_maior_pct"] = round(
        100 * sum(r["correta_e_a_maior"] for r in sub_ne) / len(sub_ne), 1)
    for fonte in ("CNU", "BNDES"):
        sub = [r for r in registros if r["fonte"].startswith(fonte)]
        resultado[f"chute_maior_{fonte}"] = round(sum(r["correta_e_a_maior"] / r["empate_maior"] for r in sub) / len(sub), 4)
        resultado[f"ordenacao_{fonte}"] = dict(Counter(r["ordenacao"] for r in sub))
    json.dump({"resumo": resultado, "questoes": registros},
              open(os.path.join(BASE, "resultado_analise_cadernos.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(json.dumps(resultado, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
