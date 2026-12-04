"""Fase B, lote B8: Direito Constitucional (Cesgranrio), aberto para a Fase E (apostila de Direito Constitucional).

Fonte: CNU 2024, prova da manhã, Conhecimentos Gerais, gabarito 1 (mesmas 20 questões nos blocos 1 a 7),
questões 1 (igualdade e jurisprudência do STF), 2 (separação de poderes), 3 (presidencialismo de coalizão) e
12 (Câmara dos Deputados). Caderno em dados/cesgranrio_provas/cnu2024/caderno_manha_b2_gab1.pdf; gabarito
conferido em cnu2024_cadernos_unicos.json (turno manhã, bloco 1, gabarito 1, repetido nos blocos 2 a 7).

Uso: python importar_cesgranrio_lote_b8_constitucional.py   (idempotente)
"""
import json
import os
import shutil
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(BASE, "questions.json")
PREFIXO = "cesg_b8_"
URL_CNU = "https://www.gov.br/gestao/pt-br/concursonacional/caderno-de-provas-e-gabaritos"
CONST = dict(subject="Direito Constitucional", category="general", cargos=["auditor_ti", "agente"], escopo="edital_ba_2022")


def cnu(numero, topic, question, options, correct, explanation, option_explanations, fundamento):
    item = {"topic": topic, "question": question, "options": options, "correct": correct,
            "explanation": explanation, "option_explanations": option_explanations, "fundamento": fundamento,
            "banca": "CESGRANRIO", "nivel": "superior", "gabarito_oficial_conferido": True,
            "gabarito_status": "definitivo", "lote": "B8"}
    item.update(CONST)
    item.update(id=f"{PREFIXO}cnu2024_manha_{numero}", certame="CNU 2024", origem=URL_CNU,
                source=f"Cesgranrio - CNU (2024) - Conhecimentos Gerais (blocos 1 a 7), prova da manhã, gabarito 1, questão {numero}")
    return item


QUESTOES = [
    cnu(1, "Igualdade na jurisprudência do STF",
        "A Constituição é lei e deve ser cumprida. O cidadão tem a responsabilidade de participar. Cada um faz a diferença. A democracia se constrói, se aprende e se reaprende. O Brasil está fadado a ser uma nação justa, livre e igualitária.\n\nNesse sentido, à luz da Constituição Federal de 1988 e em respeito ao Estado Democrático de Direito, assegura-se que o(a)",
        {"A": "trabalho do preso deve ser remunerado, observando-se o mesmo patamar mínimo instituído por lei para o salário mínimo, já que seu objetivo é garantir proteção aos trabalhadores que se encontram na base da pirâmide salarial.",
         "B": "Poder Judiciário, à vista do princípio da isonomia, uma vez acionado, poderá aumentar os vencimentos de servidores públicos, considerando o desempenho em funções e cargos correlatos.",
         "C": "partido político, em virtude do princípio da igualdade, pode criar distinções na distribuição dos recursos públicos destinados à campanha eleitoral exclusivamente baseadas no gênero.",
         "D": "extensão, às uniões homoafetivas, do mesmo regime jurídico aplicável à união estável entre pessoas de gênero distinto não se justifica, visto que isonomia é tratar da mesma forma apenas os que são iguais e de forma distinta os que são diferentes.",
         "E": "segregação de presos provisórios com apoio no grau de instrução acadêmica é inadmissível, pois trata-se de mera qualificação de ordem estritamente pessoal."},
        "E",
        "O STF, na ADPF 334 (2023), decidiu que a prisão especial para quem tem diploma de curso superior (art. 295, VII, do Código de Processo Penal) não foi recepcionada pela Constituição: separar presos provisórios pelo grau de instrução é distinção sem fundamento legítimo, que fere a igualdade.",
        {"A": "O STF (ADPF 336) considerou válida a remuneração do trabalho do preso em patamar inferior ao salário mínimo, prevista na Lei de Execução Penal; o trabalho do preso não se rege pela CLT.",
         "B": "A Súmula Vinculante 37 veda ao Judiciário, que não tem função legislativa, aumentar vencimentos de servidores com fundamento na isonomia.",
         "C": "A alternativa permite ao partido discriminar livremente por gênero. A reserva de recursos para candidaturas femininas decorre da decisão do STF (ADI 5617) e da legislação, como ação afirmativa, e não de critério do próprio partido.",
         "D": "O STF (ADI 4277 e ADPF 132, 2011) reconheceu a união homoafetiva como entidade familiar, com o mesmo regime da união estável.",
         "E": "Correta. A separação de presos provisórios pelo grau de instrução foi declarada incompatível com a Constituição (ADPF 334)."},
        "CF/1988, art. 5º, caput; STF, ADPF 334, ADPF 336, ADI 4277, ADPF 132 e ADI 5617; Súmula Vinculante 37"),

    cnu(2, "Separação de poderes e controle judicial",
        "A teoria da separação dos Poderes da República tem desempenhado um papel primordial na conformação do chamado Estado Constitucional.\n\nDessa forma, reconhece-se que",
        {"A": "a intervenção do Poder Judiciário em políticas públicas voltadas à realização de direitos fundamentais, em caso de ausência ou deficiência grave do serviço, não viola o princípio da separação dos poderes.",
         "B": "a ingerência do Poder Judiciário é inadmissível na imposição de sanções pelo Poder Executivo, no que diz respeito ao incumprimento da obrigação de pagar tributos, em respeito ao princípio da separação dos poderes.",
         "C": "o Poder Judiciário não pode determinar que a Administração Pública adote medidas assecuratórias de direitos constitucionalmente reconhecidos como essenciais, pois essa determinação configura violação do princípio da separação dos poderes.",
         "D": "o Poder Judiciário pode exercer o controle jurisdicional em relação à interpretação do sentido e do alcance de normas regimentais das Casas Legislativas.",
         "E": "as comissões estaduais de inquérito (CPIs), em homenagem ao princípio da separação de poderes, não podem requerer quebra de sigilo de dados bancários."},
        "A",
        "No Tema 698 da repercussão geral (2023), o STF fixou que a intervenção do Judiciário em políticas públicas voltadas a direitos fundamentais, quando há ausência ou deficiência grave do serviço, não viola a separação de poderes; a decisão deve, em regra, apontar a finalidade e deixar à Administração a escolha dos meios.",
        {"A": "Correta. Tese do Tema 698 do STF.",
         "B": "O Judiciário controla, sim, as sanções impostas ao devedor de tributos: as Súmulas 70, 323 e 547 do STF vedam as chamadas sanções políticas, usadas como meio indireto de cobrança.",
         "C": "Contraria a tese do Tema 698: o Judiciário pode determinar medidas para assegurar direitos essenciais quando há omissão ou deficiência grave.",
         "D": "A interpretação de normas regimentais das Casas Legislativas é matéria interna corporis, sem controle judicial (Tema 1120 do STF), salvo ofensa direta à Constituição.",
         "E": "O STF (ACO 730) reconheceu que CPIs estaduais podem determinar a quebra de sigilo bancário, por simetria com as CPIs federais (art. 58, § 3º)."},
        "CF/1988, arts. 2º e 58, § 3º; STF, Temas 698 e 1120 da repercussão geral, ACO 730 e Súmulas 70, 323 e 547"),

    cnu(3, "Sistema de governo: presidencialismo de coalizão",
        "No Brasil, o presidencialismo foi instituído a partir da Proclamação da República, em 1889, e desde então vem sendo o sistema de governo adotado ao longo de toda a evolução histórica republicana, previsto em todas as Constituições brasileiras desse período.\n\nO presidencialismo brasileiro se configura como forma de governo",
        {"A": "popular", "B": "unificador", "C": "ideológico", "D": "de garantias", "E": "de coalizão"},
        "E",
        "A expressão 'presidencialismo de coalizão', de Sérgio Abranches (1988), descreve o sistema brasileiro: o presidente, eleito diretamente, governa com uma base multipartidária formada por coalizão no Congresso, porque o sistema proporcional e o número de partidos raramente dão maioria ao partido do presidente.",
        {"A": "'Presidencialismo popular' não é categoria da ciência política para o caso brasileiro.",
         "B": "'Unificador' não designa sistema de governo.",
         "C": "'Ideológico' não é classificação de sistema de governo.",
         "D": "'De garantias' não é categoria usada para o presidencialismo brasileiro.",
         "E": "Correta. Presidencialismo de coalizão (Abranches, 1988)."},
        "Abranches, Presidencialismo de coalizão: o dilema institucional brasileiro (Dados, 1988); CF/1988, arts. 76 a 91"),

    cnu(12, "Poder Legislativo: Câmara dos Deputados",
        "Considere o texto sobre o poder legislativo no Brasil.\n\nO Poder Legislativo, segundo o art. 44 da Constituição Federal de 1988, é exercido pelo Congresso Nacional. [...] Quanto às competências do Congresso Nacional, podemos reuni-las em três conjuntos: 1º) o das atribuições relacionadas às funções do Poder Legislativo federal; 2º) o das atribuições das Casas do Congresso, quando atuam separadamente; e 3º) o das atribuições relacionadas ao funcionamento de comissões mistas e de sessões conjuntas, nas quais atuam juntos os parlamentares, embora votem separadamente. Uma das Casas do Congresso é composta por representantes do povo, eleitos pelo sistema proporcional em cada estado, em cada território e no Distrito Federal. [...] Nela, o número de parlamentares é proporcional à população do estado ou do Distrito Federal, com o limite mínimo de oito e máximo de setenta representantes para cada um deles.\n\nBRASIL. Congresso Nacional. Atribuições. Adaptado.\n\nA Casa do Congresso especificamente descrita acima é o(a)",
        {"A": "Senado Federal", "B": "Ministério da Justiça", "C": "Supremo Tribunal Federal", "D": "Câmara dos Deputados", "E": "Controladoria Geral da União"},
        "D",
        "O art. 45 da Constituição define a Câmara dos Deputados: representantes do povo, eleitos pelo sistema proporcional em cada estado, território e no Distrito Federal, com número proporcional à população e mínimo de 8 e máximo de 70 por unidade. O Senado representa os estados e o DF, com 3 senadores cada, eleitos pelo sistema majoritário (art. 46).",
        {"A": "O Senado representa os estados e o DF, com 3 senadores por unidade, eleitos pelo princípio majoritário (art. 46).",
         "B": "O Ministério da Justiça integra o Poder Executivo; não é Casa do Congresso.",
         "C": "O STF é órgão do Poder Judiciário.",
         "D": "Correta. Sistema proporcional, mínimo de 8 e máximo de 70 deputados (art. 45).",
         "E": "A CGU é órgão do Poder Executivo federal."},
        "CF/1988, arts. 44 a 46"),
]


def validar(item: dict) -> None:
    letras = sorted(item["options"])
    assert letras == ["A", "B", "C", "D", "E"], f"{item['id']}: alternativas {letras}"
    assert item["correct"] in item["options"]
    assert sorted(item["option_explanations"]) == letras, f"{item['id']}: justificativas incompletas"
    assert item["option_explanations"][item["correct"]].startswith("Correta"), f"{item['id']}: justificativa do gabarito"
    for letra, texto in item["option_explanations"].items():
        if letra != item["correct"]:
            assert not texto.startswith("Correta"), f"{item['id']}: alternativa {letra} marcada como correta"


def conferir_gabarito_oficial() -> None:
    pasta = os.path.join(BASE, "dados", "cesgranrio_provas")
    with open(os.path.join(pasta, "cnu2024_cadernos_unicos.json"), encoding="utf-8") as f:
        unicos = json.load(f)
    g = [c for c in unicos if c["turno"] == "manha" and "GABARITO 1" in c["titulo"]
         and any("BLOCO 2 " in r for r in [c["titulo"]] + c.get("repetido_em", []))]
    assert len(g) == 1, len(g)
    oficial = {int(k): v for k, v in g[0]["respostas"].items()}
    for item in QUESTOES:
        n = int(item["id"].rsplit("_", 1)[1])
        assert oficial[n] == item["correct"], f"{item['id']}: {item['correct']} x oficial {oficial[n]}"


def main() -> None:
    with open(ARQ, encoding="utf-8") as f:
        banco = json.load(f)
    backup = os.path.join(BASE, f"questions.backup_{date.today():%Y%m%d}_antes_lote_b8.json")
    if not os.path.exists(backup):
        shutil.copyfile(ARQ, backup)
    for item in QUESTOES:
        validar(item)
    conferir_gabarito_oficial()
    restantes = [x for x in banco if not str(x.get("id", "")).startswith(PREFIXO)]
    banco_novo = restantes + QUESTOES
    with open(ARQ, "w", encoding="utf-8") as f:
        json.dump(banco_novo, f, ensure_ascii=False, indent=2)
    print(f"Lote B8 (Direito Constitucional, CNU 2024 manhã): {len(QUESTOES)} questões (banco: {len(restantes)} -> {len(banco_novo)})")
    print(f"Backup: {os.path.basename(backup)}")


if __name__ == "__main__":
    main()
