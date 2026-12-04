"""Análise estatística dos gabaritos oficiais da Fundação Cesgranrio.

Pergunta de Yuri (01/12/2026): a banca distribui as letras A a E de forma equilibrada dentro de
cada prova? Se sim, nas questões em dúvida vale "chutar" a letra que menos apareceu entre as
questões que o candidato já sabe?

Fontes (gabaritos finais, após recursos, baixados em 01/12/2026 das páginas oficiais):
- CNU 2024 (Cesgranrio): gov.br/gestao/pt-br/concursonacional/gabaritos-finais
  Antes desta análise, rodar: python -P parse_cnu2024.py cnu2024 cnu2024_cadernos_unicos.json
  (cadernos repetidos entre blocos contam uma vez só).
- BNDES 2024 (Cesgranrio): bndes.gov.br, Seleção Pública 2024, "Gabarito Final - após avaliação
  dos recursos".

Questões anuladas ficam fora. Uso: python -I analise_gabaritos_cesgranrio.py
Saída: resultado_analise_gabaritos.json na mesma pasta.
"""
import json
import os
import random
import re
from collections import Counter

import fitz
import numpy as np
from scipy import stats

BASE = os.path.dirname(os.path.abspath(__file__))
LETRAS = "ABCDE"
SEMENTE = 20261201
R_SIM = 3000


# ---------------------------------------------------------------- leitura dos gabaritos
def segmentos_cnu():
    dados = json.load(open(os.path.join(BASE, "cnu2024_cadernos_unicos.json"), encoding="utf-8"))
    segs = []
    for c in dados:
        resp = [c["respostas"][k] for k in sorted(c["respostas"], key=int)]
        m = re.search(r"GABARITO (\d+)", c["titulo"])
        segs.append({
            "fonte": "CNU 2024",
            "nome": f"{c['titulo']}",
            "versao": int(m.group(1)) if m else 1,
            "secao": "conhecimentos gerais" if c["turno"] == "manha" else "conhecimentos específicos",
            "nivel": "intermediário" if "INTERMEDI" in c["titulo"] else "superior",
            "respostas": resp,
        })
    return segs


def segmentos_bndes():
    pdf = os.path.join(BASE, "bndes2024", "gabarito_final_pos_recursos.pdf")
    doc = fitz.open(pdf)

    def pares(texto):
        return re.findall(r"(\d+)\s*-\s*(Anulada|[A-E])\b", texto)

    basicos = [l for _, l in pares(doc[0].get_text())]
    assert len(basicos) == 35, len(basicos)
    nomes = ["Administração", "Análise de Sistemas - Cibersegurança", "Análise de Sistemas - Desenvolvimento",
             "Análise de Sistemas - Suporte", "Arquitetura - Urbanismo", "Arquivologia Digital",
             "Ciências Contábeis", "Ciência de Dados", "Comunicação Social", "Direito", "Economia",
             "Engenharia", "Psicologia Organizacional"]
    especificas = {}
    for pagina, provas in ((1, range(0, 6)), (2, range(6, 13))):
        lista = pares(doc[pagina].get_text())
        n_col = len(provas)
        assert len(lista) == 35 * n_col, (pagina, len(lista))
        for i, (num, letra) in enumerate(lista):
            prova = provas[i % n_col]
            assert int(num) == 36 + i // n_col, (pagina, i, num)
            especificas.setdefault(prova, []).append(letra)
    segs = [{"fonte": "BNDES 2024", "nome": "Conhecimentos Básicos (comum)", "versao": 1,
             "secao": "conhecimentos gerais", "nivel": "superior", "respostas": basicos}]
    for p in range(13):
        segs.append({"fonte": "BNDES 2024", "nome": f"Prova {p + 1} - {nomes[p]}", "versao": 1,
                     "secao": "conhecimentos específicos", "nivel": "superior", "respostas": especificas[p]})
    cadernos = [{"fonte": "BNDES 2024", "nome": f"Caderno completo Prova {p + 1} - {nomes[p]}",
                 "respostas": basicos + especificas[p]} for p in range(13)]
    return segs, cadernos


def validas(resp):
    return [r for r in resp if r in LETRAS]


# ---------------------------------------------------------------- medidas
def dispersao(resp):
    """Qui-quadrado de uniformidade dentro de um segmento (quanto menor, mais equilibrado)."""
    v = validas(resp)
    n = len(v)
    c = Counter(v)
    esp = n / 5
    return sum((c[l] - esp) ** 2 / esp for l in LETRAS)


def repeticoes(resp):
    """Pares consecutivos com a mesma letra (anuladas quebram a sequência)."""
    iguais = total = 0
    for a, b in zip(resp, resp[1:]):
        if a in LETRAS and b in LETRAS:
            total += 1
            iguais += a == b
    return iguais, total


def chute_menos_frequente(resp, k, rng, acuracia=1.0, modo="menor"):
    """Esconde k questões; nas demais o candidato 'sabe' a resposta (com a acurácia dada).
    modo 'menor': chuta em todas a letra menos frequente entre as que sabe.
    modo 'deficit': distribui os chutes completando as letras que faltam para o equilíbrio."""
    v = validas(resp)
    idx = list(range(len(v)))
    duvida = set(rng.sample(idx, k))
    marcadas = []
    for i in idx:
        if i in duvida:
            continue
        if rng.random() < acuracia:
            marcadas.append(v[i])
        else:
            marcadas.append(rng.choice([l for l in LETRAS if l != v[i]]))
    c = Counter(marcadas)
    acertos = 0
    if modo == "menor":
        minimo = min(c[l] for l in LETRAS)
        chute = rng.choice([l for l in LETRAS if c[l] == minimo])
        acertos = sum(v[i] == chute for i in duvida)
    else:
        for i in sorted(duvida):
            minimo = min(c[l] for l in LETRAS)
            chute = rng.choice([l for l in LETRAS if c[l] == minimo])
            acertos += v[i] == chute
            c[chute] += 1
    return acertos / k


def simular(segs, ks, rng, acuracia, modo, controle=False):
    res = {}
    for k in ks:
        taxas = []
        for s in segs:
            v = validas(s["respostas"])
            if len(v) <= k + 5:
                continue
            for _ in range(R_SIM // len(segs) + 1):
                base = [rng.choice(LETRAS) for _ in v] if controle else v
                taxas.append(chute_menos_frequente(base, k, rng, acuracia, modo))
        arr = np.array(taxas)
        res[k] = {"taxa_acerto": round(float(arr.mean()), 4),
                  "erro_padrao": round(float(arr.std(ddof=1) / np.sqrt(len(arr))), 4),
                  "simulacoes": len(arr)}
    return res


def main():
    rng = random.Random(SEMENTE)
    cnu_todas = segmentos_cnu()
    # As versões 2 a 5 do CNU são o mesmo gabarito com as letras rodadas (ver cnu_versoes_mesmo_bloco);
    # não são provas independentes, então a análise usa só a versão 1 de cada caderno.
    cnu = [s for s in cnu_todas if s["versao"] == 1]
    bndes, cadernos_bndes = segmentos_bndes()
    segs = cnu + bndes

    # 1. frequência global
    todas = [l for s in segs for l in validas(s["respostas"])]
    anuladas = sum(1 for s in segs for r in s["respostas"] if r not in LETRAS)
    freq = Counter(todas)
    chi2, p_global = stats.chisquare([freq[l] for l in LETRAS])
    por_fonte = {}
    for f in ("CNU 2024", "BNDES 2024"):
        t = Counter(l for s in segs if s["fonte"] == f for l in validas(s["respostas"]))
        por_fonte[f] = {l: t[l] for l in LETRAS}

    # 2. equilíbrio dentro do segmento x gabarito aleatório do mesmo tamanho
    disp_obs = [dispersao(s["respostas"]) for s in segs]
    disp_sim = []
    for _ in range(4000):
        disp_sim.append(np.mean([dispersao([rng.choice(LETRAS) for _ in validas(s["respostas"])]) for s in segs]))
    disp_sim = np.array(disp_sim)
    p_equilibrio = float((disp_sim <= np.mean(disp_obs)).mean())

    detalhe = []
    for s, d in zip(segs, disp_obs):
        c = Counter(validas(s["respostas"]))
        detalhe.append({"fonte": s["fonte"], "segmento": s["nome"], "n": len(validas(s["respostas"])),
                        **{l: c[l] for l in LETRAS}, "dispersao": round(d, 2),
                        "max_menos_min": max(c[l] for l in LETRAS) - min(c[l] for l in LETRAS)})

    # 3. repetição de letra em questões seguidas
    iguais = sum(repeticoes(s["respostas"])[0] for s in segs)
    pares_tot = sum(repeticoes(s["respostas"])[1] for s in segs)
    p_rep = stats.binomtest(iguais, pares_tot, 0.2).pvalue

    # 4. estratégia de chute
    ks = [1, 3, 5, 10]
    estrategia = {}
    for acur in (1.0, 0.8):
        for modo in ("menor", "deficit"):
            estrategia[f"acuracia_{acur}_{modo}_real"] = simular(segs, ks, rng, acur, modo)
            estrategia[f"acuracia_{acur}_{modo}_controle_aleatorio"] = simular(segs, ks, rng, acur, modo, controle=True)
    estrategia["caderno_completo_bndes_acuracia_1.0_menor"] = simular(cadernos_bndes, ks, rng, 1.0, "menor")
    for fonte in ("CNU 2024", "BNDES 2024"):
        sub = [s for s in segs if s["fonte"] == fonte]
        estrategia[f"so_{fonte.replace(' ', '_')}_acuracia_1.0_menor"] = simular(sub, ks, rng, 1.0, "menor")
        d = [dispersao(s["respostas"]) for s in sub]
        sim = [np.mean([dispersao([rng.choice(LETRAS) for _ in validas(s["respostas"])]) for s in sub])
               for _ in range(4000)]
        estrategia[f"so_{fonte.replace(' ', '_')}_equilibrio"] = {
            "dispersao_media_observada": round(float(np.mean(d)), 3),
            "p_valor_mais_equilibrado_que_acaso": round(float((np.array(sim) <= np.mean(d)).mean()), 4)}

    # 5. CNU: versões 2 e 3 do mesmo bloco têm o mesmo multiconjunto de letras da versão 1?
    versoes = {}
    for s in cnu_todas:
        chave = (s["secao"], re.sub(r"GABARITO \d+", "", s["nome"]))
        versoes.setdefault(chave, []).append((s["versao"], Counter(validas(s["respostas"]))))
    comparacao_versoes = []
    for chave, lst in versoes.items():
        if len(lst) > 1:
            comparacao_versoes.append({"segmento": chave[1].strip(),
                                       "contagens": {str(v): {l: c[l] for l in LETRAS} for v, c in lst}})

    saida = {
        "amostra": {"segmentos": len(segs), "respostas_validas": len(todas), "anuladas_excluidas": anuladas,
                    "cnu_segmentos": len(cnu), "bndes_segmentos": len(bndes)},
        "frequencia_global": {l: freq[l] for l in LETRAS},
        "frequencia_global_pct": {l: round(100 * freq[l] / len(todas), 2) for l in LETRAS},
        "qui2_uniformidade_global": {"qui2": round(float(chi2), 3), "p_valor": round(float(p_global), 4)},
        "por_fonte": por_fonte,
        "equilibrio_intra_segmento": {
            "dispersao_media_observada": round(float(np.mean(disp_obs)), 3),
            "dispersao_media_se_fosse_aleatorio": round(float(disp_sim.mean()), 3),
            "p_valor_mais_equilibrado_que_acaso": round(p_equilibrio, 4),
        },
        "repeticao_consecutiva": {"pares_iguais": iguais, "pares_total": pares_tot,
                                  "proporcao": round(iguais / pares_tot, 4), "esperado_acaso": 0.2,
                                  "p_valor_binomial": round(float(p_rep), 4)},
        "estrategia_chute": estrategia,
        "cnu_versoes_mesmo_bloco": comparacao_versoes,
        "detalhe_segmentos": detalhe,
    }
    destino = os.path.join(BASE, "resultado_analise_gabaritos.json")
    json.dump(saida, open(destino, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    resumo = {k: v for k, v in saida.items() if k not in ("detalhe_segmentos", "cnu_versoes_mesmo_bloco")}
    print(json.dumps(resumo, ensure_ascii=False, indent=1))
    print("versões CNU (contagens por versão):")
    for c in comparacao_versoes:
        print(" ", c["segmento"][:70], c["contagens"])
    print("faixa max-min por segmento:", sorted(d["max_menos_min"] for d in detalhe))


if __name__ == "__main__":
    main()
