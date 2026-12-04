"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Auditoria Fiscal e Contábil.

A apostila já tinha passado por conferência em 21 e 22/09/2026; a releitura de 03/12/2026 não encontrou erro de
conteúdo nas normas de auditoria. Ajustes de forma: hífens usados como travessão, exclamações e caixa alta nas dicas.
Acréscimos ligados às 8 questões reais da Cesgranrio no banco (4 delas do lote B11, importado nesta revisão):
auditoria inicial e auditor antecessor (NBC TA 300), responsabilidades da administração e do auditor (NBC TA 700),
finalidade dos PAAs (NBC TA 701), ECF no SPED, teste de hipótese em auditoria interna. Seções novas 19 (gestão de
riscos, governança e auditoria interna no setor público), 20 (Como a Cesgranrio cobra) e 21 (referências, refeita a
partir da antiga 19).
Idempotente. Relatório: dados/auditoria_apostilas/42_auditoria_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_42_auditoria_cesgranrio.py
"""
import json
import os
import re
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261203_antes_auditoria.json")
with open(ARQ, encoding="utf-8") as f:
    dados = json.load(f)
ap = next(a for a in dados if a["title"] == "Manual: Auditoria Fiscal e Contábil")
S = ap["sections"]

if any(s["title"].startswith("20. Como a Cesgranrio") for s in S):
    print("Apostila de Auditoria já atualizada para a Cesgranrio; nada a fazer.")
    sys.exit(0)

if not os.path.exists(BACKUP):
    shutil.copyfile(ARQ, BACKUP)


def sec(inicio):
    return next(s for s in S if s["title"].startswith(inicio))


def bul(secao, inicio):
    return next(b for b in secao["bullets"] if b[0].strip().startswith(inicio))


SIGLAS = {"NBC", "CTN", "SPED", "COSO", "ICMS", "CVM", "MUS", "RDR", "PAAs", "EFD", "ECD", "ECF", "IPI", "TCU", "ISO", "CGU"}


def sem_caixa_alta(txt):
    return re.sub(r"\b[A-ZÁÉÍÓÚÂÊÔÃÕÇ]{3,}\b", lambda m: m.group() if m.group() in SIGLAS else m.group().lower(), txt)


# ------------------------------------------------------------ dicas: caixa alta, exclamação, "Alerta de Prova - "
for s in S:
    tip = s.get("tip")
    if tip:
        tip[0] = tip[0].replace("Alerta de Prova - ", "Alerta de Prova: ")
        tip[1] = sem_caixa_alta(tip[1]).rstrip()
        if tip[1].endswith("!"):
            tip[1] = tip[1][:-1] + "."

# ------------------------------------------------------------ hífens usados como travessão
HIFENS = {"do saldo informado - fornece evidência": "do saldo informado; fornece evidência",
          "do que realmente são - afeta": "do que realmente são: afeta",
          "quando ela existe - afeta": "quando ela existe: afeta",
          "quando ela não existe - afeta": "quando ela não existe: afeta",
          "Amostragem por Unidade Monetária - MUS (ponderada": "Amostragem por Unidade Monetária (MUS, ponderada",
          "itens contíguos - geralmente": "itens contíguos, geralmente"}
HIFENS.update({"(Papéis de Trabalho - NBC TA 230)": "(Papéis de Trabalho, NBC TA 230)",
               "Principais Assuntos de Auditoria - PAAs (NBC TA 701)": "Principais Assuntos de Auditoria (PAAs, NBC TA 701)",
               "Escrituração Contábil Digital - ECD:": "Escrituração Contábil Digital, ECD:",
               "Escrituração Fiscal Digital - EFD ICMS/IPI:": "Escrituração Fiscal Digital, EFD ICMS/IPI:"})


def sem_hifen(txt):
    for velho, novo in HIFENS.items():
        txt = txt.replace(velho, novo)
    return txt


for s in S:
    s["title"] = sem_hifen(s["title"])
    s["bullets"] = [[sem_hifen(x) for x in b] for b in s["bullets"]]

sec("1. Teoria Geral")["tip"][1] = ("A auditoria não fornece segurança absoluta nem atesta a viabilidade futura da entidade ou a eficiência da "
                                   "administração. O auditor obtém segurança razoável de que as demonstrações estão livres de distorção "
                                   "relevante causada por erro ou fraude.")
sec("8. Relatórios")["tip"][1] = ("Distorção relevante e não generalizada: opinião com ressalva. Distorção relevante e generalizada: opinião "
                                 "adversa. Limitação de escopo com efeitos não generalizados: ressalva. Limitação de escopo com efeitos "
                                 "generalizados: abstenção de opinião.")
sec("18. Aprofundamento")["tip"][1] = ("Estoque real menor que o calculado indica saída sem nota (a mercadoria saiu e não foi registrada). "
                                      "Estoque real maior que o calculado indica entrada sem nota.")

# ------------------------------------------------------------ 2. auditoria inicial
s2 = sec("2. Planejamento")
s2["bullets"].append([
    "Auditoria Inicial e Auditor Antecessor (NBC TA 300)",
    "No primeiro trabalho com a entidade, o auditor não tem a experiência de exercícios anteriores. A norma lista atividades adicionais "
    "de planejamento, como entendimentos com o auditor antecessor, inclusive para revisar seus papéis de trabalho, salvo proibição legal "
    "ou normativa, e a discussão com a administração sobre a contratação (BNDES 2024, Ciências Contábeis, 65)."])

# ------------------------------------------------------------ 6. teste de hipótese
s6 = sec("6. Amostragem")
s6["bullets"].append([
    "Teste de Hipótese em Auditoria Interna",
    "A amostra também serve para testar uma taxa de erro presumida. Exemplo (CNU 2024, bloco 6, tarde, 16): a instituição supunha 10% de "
    "concessões indevidas; a auditoria achou 16 em 100. z = (0,16 - 0,10) / raiz(0,10 x 0,90 / 100) = 2,0, maior que o crítico unilateral "
    "de 1,64 a 5%: rejeita-se a hipótese de 10%. Como a pergunta é 'maior do que', o teste é unilateral; 1,96 seria o crítico bilateral."])

# ------------------------------------------------------------ 8. responsabilidades e PAAs
s8 = sec("8. Relatórios")
s8["bullets"].append([
    "Responsabilidades no Relatório (NBC TA 700)",
    "Elaborar as demonstrações contábeis, inclusive as notas explicativas, e manter os controles internos necessários é responsabilidade "
    "da administração; supervisionar a elaboração cabe aos responsáveis pela governança. Ao auditor cabe obter segurança razoável, exercer "
    "julgamento e ceticismo, e planejar e executar procedimentos que respondam aos riscos de distorção relevante (BNDES 2024, Ciências "
    "Contábeis, 66). Os PAAs (NBC TA 701) tornam o relatório mais informativo, ao mostrar os assuntos de maior importância segundo o "
    "julgamento do auditor (questão 67); não substituem a opinião nem as divulgações da administração."])

# ------------------------------------------------------------ 9. ECF
s9 = sec("9. Auditoria Fiscal Digital")
b = bul(s9, "Ambiente SPED")
b[1] = b[1] + (" No âmbito federal, a Escrituração Contábil Fiscal (ECF, Instrução Normativa RFB nº 1.422/2013) substituiu a DIPJ a partir "
               "do ano-calendário 2014, inclui o e-Lalur e o e-Lacs e é obrigatória para as pessoas jurídicas, inclusive imunes e isentas, "
               "salvo as exceções da norma, como as optantes pelo Simples Nacional (BNDES 2024, Ciências Contábeis, 53).")

# ------------------------------------------------------------ 19. riscos e governança; 20; 21
antiga = S.pop()
assert antiga["title"].startswith("19. Referências"), antiga["title"]
S.append({
    "title": "19. Gestão de Riscos, Governança e Auditoria Interna no Setor Público",
    "content": "Tema cobrado pela Cesgranrio no CNU 2024 em provas de gestão pública e de tecnologia: como a entidade identifica, avalia "
               "e trata riscos, e qual o papel da auditoria interna governamental.",
    "bullets": [
        ["Processo de Gestão de Riscos",
         "Pela ABNT NBR ISO 31000:2018 e pelo COSO ERM (2017): estabelecer o contexto, identificar, analisar e avaliar os riscos, tratá-los, "
         "monitorá-los e comunicar. O nível do risco combina probabilidade e impacto, e o mapa de calor mostra essa combinação."],
        ["Apetite, Tolerância e Tratamento",
         "Apetite a risco é o quanto a entidade aceita para alcançar seus objetivos; tolerância é a variação aceitável em torno dele. Riscos "
         "acima do nível de tolerância exigem tratamento; os demais podem ser aceitos e monitorados (CNU 2024, bloco 2, tarde, 1). Respostas "
         "ao risco: evitar, reduzir (mitigar), compartilhar (transferir) ou aceitar."],
        ["Riscos e Governança Pública",
         "A gestão de riscos é mecanismo de gestão governamental e de governança pública (CNU 2024, bloco 7, tarde, 11). No Executivo federal, "
         "o Decreto nº 9.203/2017 inclui a gestão de riscos entre as diretrizes da governança, e a Instrução Normativa Conjunta MP/CGU nº "
         "1/2016 trata de controles internos, gestão de riscos e governança."],
        ["Modelo de Três Linhas (IIA, 2020)",
         "Primeira linha: gestores que executam os processos e são donos dos riscos. Segunda linha: funções de apoio, como gestão de riscos, "
         "conformidade e controles. Terceira linha: auditoria interna, com avaliação independente e objetiva. O órgão de governança supervisiona; "
         "auditores externos e órgãos de controle atuam de fora."],
        ["Auditoria Interna Governamental",
         "No Executivo federal, o Referencial Técnico da Atividade de Auditoria Interna Governamental (Instrução Normativa SFC/CGU nº 3/2017) "
         "define a auditoria interna como atividade independente e objetiva de avaliação e consultoria, que agrega valor e melhora as operações, "
         "avaliando a eficácia dos processos de governança, gerenciamento de riscos e controles internos."],
        ["Relato Integrado na Prestação de Contas",
         "Desde 2018, o TCU orienta que o relatório de gestão siga o modelo de relato integrado: comunicação concisa, que integra informações "
         "de diferentes áreas e mostra como estratégia, governança, desempenho e perspectivas geram valor público (BNDES 2024, Ciências "
         "Contábeis, 68)."],
    ],
    "tip": ["Acima da Tolerância, Trata; Abaixo, Monitora",
            "Em questões com mapa de calor, a resposta raramente depende da posição exata de cada risco: o critério é comparar o nível do "
            "risco com a tolerância definida pela entidade."],
})
S.append({
    "title": "20. Como a Cesgranrio Cobra Auditoria",
    "content": "Base real: 8 questões no banco, base pequena. BNDES 2024, Ciências Contábeis: 53 (ECF, D), 65 (NBC TA 300, auditoria "
               "inicial, D), 66 (NBC TA 700, responsabilidades, C), 67 (NBC TA 701, PAAs, A) e 68 (relato integrado, D). CNU 2024, tarde: bloco 2, "
               "1 (tratamento de riscos, C); bloco 6, 16 (teste de hipótese em auditoria interna, B); bloco 7, 11 (gestão de riscos e "
               "governança, C). As questões 53 do BNDES e 1, 16 e 11 do CNU formam o lote B11, importado nesta revisão. Nenhuma dessas provas "
               "era de auditor fiscal; para auditoria tributária (CTN, levantamento de estoques), não há questão da Cesgranrio no banco.",
    "bullets": [
        ["1. Norma Citada pelo Número",
         "As questões do BNDES nomeiam a NBC TA (300, 700, 701) e pedem o conteúdo: objetivo, responsabilidades, finalidade. Saber o tema de "
         "cada norma é o primeiro filtro."],
        ["2. Responsabilidade de Quem",
         "Distrator frequente: atribuir ao auditor o que é da administração (elaborar demonstrações e notas, manter controles) ou à governança "
         "o que é do auditor."],
        ["3. Riscos e Governança no Setor Público",
         "No CNU, auditoria aparece ligada a gestão de riscos, controle interno e governança, com vocabulário da ISO 31000, do COSO e do TCU."],
        ["4. Estatística Aplicada",
         "A questão 16 do bloco 6 é um teste de hipótese de proporção em contexto de auditoria interna: atenção a unilateral ou bilateral."],
    ],
    "tip": ["Estratégia de Prova",
            "Identifique a norma ou o referencial da questão e de quem é a responsabilidade descrita em cada alternativa; muitas erradas "
            "trocam administração, governança e auditor."],
})
bullets_antigos = {b[0]: b[1] for b in antiga["bullets"]}
S.append({
    "title": "21. Referências e Conferência",
    "content": "Conferência realizada em 21/09/2026, com aprofundamento em 22/09/2026 (seção 18). Revisão para o padrão Cesgranrio em "
               "03/12/2026 (seções 19 a 21 e acréscimos nas seções 2, 6, 8 e 9).",
    "bullets": [
        ["Referências",
         bullets_antigos["Referências"] + " ABNT NBR ISO 31000:2018; COSO ERM (2017); IIA, Modelo das Três Linhas (2020); Decreto nº "
         "9.203/2017; Instrução Normativa Conjunta MP/CGU nº 1/2016; Instrução Normativa SFC/CGU nº 3/2017; Instrução Normativa RFB nº "
         "1.422/2013 (ECF); TCU, relatório de gestão na forma de relato integrado; cadernos e gabaritos oficiais do BNDES 2024 (Ciências "
         "Contábeis) e do CNU 2024 (prova da tarde, blocos 2, 6 e 7)."],
        ["Corrigido na revisão de 22/09/2026", bullets_antigos["Corrigido nesta revisão"]],
        ["Corrigido na revisão de 03/12/2026",
         "Hífens usados como travessão; exclamações e caixa alta nas dicas. Sem erro de conteúdo encontrado nas normas de auditoria."],
        ["A conferir", bullets_antigos["A conferir"] + " Vigência da NBC TI 01 citada na seção 1."],
    ],
    "tip": antiga["tip"],
})

ap["subtitle"] = ap["subtitle"] + ", Gestão de Riscos e Governança e como a Cesgranrio cobra"

with open(ARQ, "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)
print(f"Apostila de Auditoria atualizada: {len(S)} seções.")
