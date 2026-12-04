"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Finanças Públicas e Orçamento.

1. Correções da releitura de 03/12/2026: LDO com "política de pessoal" no art. 165, § 2º (a redação da EC 109/2021 fala
   em diretrizes de política fiscal; o aumento de pessoal depende de autorização na LDO pelo art. 169, § 1º, II);
   lançamento "privativo de receitas tributárias"; cancelamento de restos a pagar como receita orçamentária; dica do
   art. 42 da LRF exigindo caixa para "100% dos Restos a Pagar"; fila de precatórios para "micro e pequenas empresas"
   (inexistente; o art. 100, § 20, trata do parcelamento de precatório de valor alto) e "regime especial" atribuído à
   EC 113/2021; fundo de compensação "criado" pela LC 214/2025 (foi a EC 132/2023, com regulamentação da LC); falta da
   ressalva da revisão geral anual no limite prudencial; renúncia de receita com compensação imprecisa; armadilhas
   atribuídas à FGV e ao CEBRASPE; travessões em hífen; exclamações e caixa alta em dicas.
2. Acréscimos: conteúdo da LDO na LRF (art. 4º); demais fontes de créditos adicionais; classificação da despesa de
   capital pela Lei 4.320/1964; limites de pessoal da União e dos Municípios; LRF, art. 44; dívida fundada no passivo
   financeiro; ARO a partir de 10 de janeiro; EC 136/2025. Seções novas 15 (orçamento-programa, orçamento impositivo e
   execução), 16 (Como a Cesgranrio cobra, 21 questões reais) e 17 (referências, que a apostila não tinha).
Idempotente. Relatório: dados/auditoria_apostilas/41_financas_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_41_financas_cesgranrio.py
"""
import json
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261203_antes_financas.json")
with open(ARQ, encoding="utf-8") as f:
    dados = json.load(f)
ap = next(a for a in dados if a["title"] == "Manual: Finanças Públicas e Orçamento")
S = ap["sections"]

if any(s["title"].startswith("16. Como a Cesgranrio") for s in S):
    print("Apostila de Finanças Públicas já atualizada para a Cesgranrio; nada a fazer.")
    sys.exit(0)

if not os.path.exists(BACKUP):
    shutil.copyfile(ARQ, BACKUP)


def sec(inicio):
    return next(s for s in S if s["title"].startswith(inicio))


def bul(secao, inicio):
    return next(b for b in secao["bullets"] if b[0].strip().startswith(inicio))


def trocar(txt, velho, novo):
    assert velho in txt, "trecho não encontrado: " + velho[:80]
    return txt.replace(velho, novo)


# ------------------------------------------------------------ dicas: exclamação final e "Alerta de Prova - "
for s in S:
    tip = s.get("tip")
    if tip:
        tip[0] = tip[0].replace("Alerta de Prova - ", "Alerta de Prova: ")
        if tip[1].rstrip().endswith("!"):
            tip[1] = tip[1].rstrip()[:-1] + "."

# ------------------------------------------------------------ hífens usados como travessão em parênteses
HIFENS = {"(ODC - material": "(ODC: material", "condição - Art. 58": "condição, Art. 58", "(DEA - Art. 37)": "(DEA, art. 37)",
          "(LRF - Lei Complementar": "(LRF, Lei Complementar", "(RCL - Art. 2º, IV)": "(RCL, art. 2º, IV)",
          "(95% do limite - veda": "(95% do limite: veda", "(90% do limite - o Tribunal": "(90% do limite: o Tribunal",
          "(ARO - Art. 38 da LRF)": "(ARO, art. 38 da LRF)"}


def sem_hifen(txt):
    for velho, novo in HIFENS.items():
        txt = txt.replace(velho, novo)
    return txt


for s in S:
    s["title"], s["content"] = sem_hifen(s["title"]), sem_hifen(s["content"])
    s["bullets"] = [[sem_hifen(x) for x in b] for b in s["bullets"]]

# ------------------------------------------------------------ 1
s1 = sec("1. Fundamentos")
s1["tip"][1] = "Bens públicos puros têm duas características ao mesmo tempo: não rivalidade no consumo e não exclusão pelo preço."
b = bul(s1, "As 3 Funções")
b[1] = b[1] + (" Na prova, ligue cada exemplo à função: falhas de mercado, alocativa (CNU 2024, bloco 7, tarde, 37); renda e equidade, "
               "distributiva; inflação, emprego e obras anticíclicas, estabilizadora.")

# ------------------------------------------------------------ 2. PPA, LDO, LOA
s2 = sec("2. O Sistema Orçamentário")
b = bul(s2, "Plano Plurianual")
b[0] = "Plano Plurianual (PPA, art. 165, § 1º)"
b[1] = b[1].replace("vigência de 4 (QUATRO) ANOS", "vigência de 4 anos")
b = bul(s2, "Lei de Diretrizes")
b[0] = "Lei de Diretrizes Orçamentárias (LDO, art. 165, § 2º)"
b[1] = trocar(b[1], "dispõe sobre alterações na legislação tributária; estabelece a política de pessoal e aplicação das agências financeiras de fomento.",
              "estabelece as diretrizes de política fiscal e respectivas metas, em consonância com trajetória sustentável da dívida pública "
              "(EC 109/2021); dispõe sobre alterações na legislação tributária; estabelece a política de aplicação das agências financeiras "
              "oficiais de fomento (BNDES 2024, Direito, 52). Aumentos de despesa com pessoal dependem de autorização específica na LDO "
              "(art. 169, § 1º, II).")
b[1] = b[1] + (" A LRF (art. 4º, I) acrescenta: equilíbrio entre receitas e despesas, critérios e forma de limitação de empenho, normas de "
               "controle de custos e de avaliação dos resultados dos programas financiados com recursos dos orçamentos (CNU 2024, manhã, 4) e "
               "condições para transferências a entidades públicas e privadas.")
b = bul(s2, "Lei Orçamentária Anual")
b[0] = "Lei Orçamentária Anual (LOA, art. 165, § 5º)"
b[1] = b[1] + (" O orçamento de investimento traz só os investimentos das estatais não dependentes; estatais dependentes ficam nos "
               "orçamentos fiscal e da seguridade, e receitas e despesas operacionais das não dependentes não passam pela LOA (CNU 2024, "
               "bloco 7, tarde, 38). A LOA estima a receita e fixa a despesa (CNU 2024, manhã, 19).")
s2["tip"] = ["Vigência do PPA",
             "O PPA não coincide com o mandato: vigora do 2º ano do mandato atual até o fim do 1º ano do mandato seguinte, para dar "
             "continuidade às políticas públicas."]

# ------------------------------------------------------------ 3
s3 = sec("3. Princípios")
s3["tip"] = ["As 2 Exceções do Princípio da Exclusividade",
             "A LOA trata só de receita e despesa, com duas ressalvas: autorização para abrir créditos suplementares e para contratar "
             "operações de crédito, inclusive por antecipação de receita. Matéria estranha (a chamada cauda orçamentária) é vedada."]

# ------------------------------------------------------------ 4. fontes de créditos
s4 = sec("4. Créditos Adicionais")
b = bul(s4, "As 4 Fontes Legais")
b[1] = b[1] + (" Fora do art. 43, também servem de fonte a reserva de contingência (LRF, art. 5º, III) e os recursos que ficarem sem despesa "
               "correspondente por veto, emenda ou rejeição do projeto de LOA (CF, art. 166, § 8º).")
s4["tip"] = ["Alerta de Prova: Reabertura nos Últimos 4 Meses",
             "Créditos especiais e extraordinários autorizados nos últimos 4 meses do exercício podem ser reabertos no ano seguinte, nos "
             "limites de seus saldos (art. 167, § 2º). Créditos suplementares não são reabertos."]

# ------------------------------------------------------------ 5. lançamento
s5 = sec("5. Receita Pública")
b = bul(s5, "Os 4 Estágios")
b[1] = trocar(b[1], "calcula o montante e identifica o devedor - privativo de receitas tributárias);",
              "calcula o montante e identifica o devedor; alcança os impostos diretos e quaisquer outras rendas com vencimento determinado "
              "em lei, regulamento ou contrato, Lei 4.320/1964, art. 52, e por isso nem toda receita passa por ele);")
s5["tip"] = ["Diferença entre Arrecadação e Recolhimento",
             "Arrecadação: o contribuinte paga ao agente arrecadador (banco credenciado). Recolhimento: o agente transfere o valor para a "
             "Conta Única do Tesouro."]

# ------------------------------------------------------------ 6. despesa
s6 = sec("6. Despesa Pública")
b = bul(s6, "Classificação Econômica")
b[1] = b[1] + (" Na Lei 4.320/1964 (art. 12), as despesas de capital são investimentos, inversões financeiras e transferências de capital; "
               "custeio e transferências correntes são despesas correntes. Exemplo (CNU 2024, bloco 7, tarde, 31): transferências de capital "
               "120.000 + investimentos 250.000 + inversões 300.000 = 670.000 de despesas de capital.")
b = bul(s6, "Os 4 Estágios")
b[1] = trocar(b[1], "Art. 58 da Lei 4.320/64. É VEDADA a realização de despesa sem prévio empenho.",
              "art. 58 da Lei 4.320/1964; é vedada a realização de despesa sem prévio empenho, art. 60.")
b[1] = trocar(b[1], "prestação efetiva do serviço ou entrega do material - atesto da nota fiscal)", "prestação efetiva do serviço ou entrega do material, como o atesto da nota fiscal)")
s6["tip"] = ["Alerta de Prova: Investimento versus Inversão Financeira",
             "Construir prédio ou comprar imóvel ou equipamento novo é investimento. Comprar imóvel já em uso ou ações de empresa já "
             "constituída é inversão financeira."]

# ------------------------------------------------------------ 7. cancelamento de RP
s7 = sec("7. Regime Contábil")
b = bul(s7, "Cancelamento e Prescrição")
b[1] = trocar(b[1], "O cancelamento de Restos a Pagar constitui receita orçamentária do exercício em que ocorrer.",
              "O cancelamento de restos a pagar baixa o passivo e não gera receita orçamentária, segundo o MCASP. O art. 38 da Lei 4.320/1964 "
              "trata da anulação de despesa: se ocorrer após o encerramento do exercício, o valor é considerado receita do ano em que se "
              "efetivar, como na restituição de valor já pago.")
s7["tip"] = ["RP Processado versus Não Processado",
             "Restos a pagar processados já foram liquidados (o credor entregou o bem ou serviço). Não processados foram empenhados, mas "
             "não liquidados até 31 de dezembro."]

# ------------------------------------------------------------ 8. LRF
s8 = sec("8. Lei de Responsabilidade Fiscal")
b = bul(s8, "Renúncia de Receita")
b[1] = trocar(b[1], "Estar acompanhada de medidas de compensação por meio do aumento de outros tributos.",
              "Estar acompanhada de medidas de compensação, por aumento de receita decorrente de elevação de alíquotas, ampliação da base "
              "de cálculo, majoração ou criação de tributo ou contribuição; nesse caso, o benefício só entra em vigor quando as medidas forem "
              "implementadas.")
b = bul(s8, "Limites de Despesa Total")
b[1] = b[1].replace("60% (SESSENTA POR CENTO)", "60%") + (
    " União: 50% (Executivo 40,9%, Judiciário 6%, Legislativo com o TCU 2,5%, Ministério Público da União 0,6%). Municípios: 60% "
    "(Executivo 54%, Legislativo com o Tribunal de Contas do Município, quando houver, 6%). A despesa com terceirização de mão de obra que "
    "substitui servidores conta como 'outras despesas de pessoal' (art. 18, § 1º).")
b = bul(s8, "Mecanismos de Controle")
b[1] = trocar(b[1], "veda concessão de vantagens, aumentos salariais,", "veda concessão de vantagens, aumentos e reajustes, ressalvados os decorrentes de sentença judicial, de lei ou contrato e a revisão geral anual,")
s8["bullets"].append([
    "Leitura de Percentuais de Pessoal",
    "Percentual da RCL menor significa mais folga em relação ao limite. O Executivo federal passou de 21,8% para 18,9% da RCL entre 2021 e "
    "2022, longe do limite de 40,9% e do prudencial de cerca de 38,9% (CNU 2024, manhã, 5). A queda do percentual pode vir de aumento da "
    "RCL, de redução da despesa ou dos dois."])
s8["bullets"].append([
    "Receita de Alienação de Bens (Art. 44)",
    "É vedado aplicar a receita de capital da alienação de bens e direitos para financiar despesa corrente, salvo se destinada por lei aos "
    "regimes de previdência social, geral e próprio dos servidores (CNU 2024, bloco 7, tarde, 34)."])
s8["bullets"].append([
    "Transparência e Sanção",
    "O ente que não divulgar suas informações contábeis, orçamentárias e fiscais no padrão do órgão central de contabilidade da União fica "
    "impedido de receber transferências voluntárias e de contratar operações de crédito, salvo para refinanciar a dívida mobiliária, até "
    "regularizar (arts. 48, §§ 2º a 4º, e 51, § 2º; CNU 2024, bloco 2, tarde, 2)."])

# ------------------------------------------------------------ 9. dívida, ARO, art. 42
s9 = sec("9. Dívida Pública")
b = bul(s9, "Dívida Consolidada")
b[1] = b[1] + (" No balanço patrimonial da Lei 4.320/1964, a parcela da dívida fundada cuja amortização já foi empenhada e aguarda pagamento "
               "passa ao passivo financeiro, porque não depende mais de autorização orçamentária; o restante fica no passivo permanente "
               "(art. 105, §§ 3º e 4º; CNU 2024, bloco 7, tarde, 33).")
b = bul(s9, "Operações de Crédito por Antecipação")
b[1] = trocar(b[1], "Requisitos: Liquidação obrigatória até o dia 10 de dezembro do mesmo ano;",
              "Requisitos: contratação só a partir do 10º dia do início do exercício; liquidação obrigatória até o dia 10 de dezembro do "
              "mesmo ano;")
s9["tip"] = ["A Regra do Art. 42 da LRF",
             "Nos últimos 8 meses do mandato, o titular de Poder ou órgão não pode contrair obrigação de despesa que não possa ser cumprida "
             "dentro do mandato ou que tenha parcelas a pagar no exercício seguinte sem disponibilidade de caixa suficiente para elas. A regra "
             "alcança as obrigações assumidas nesse período, e não todos os restos a pagar."]

# ------------------------------------------------------------ 10. precatórios
s10 = sec("10. Precatórios")
s10["title"] = "10. Precatórios (Art. 100 da CF e ADCT, com as EC 94/2016, 113/2021, 114/2021 e 136/2025)"
b = bul(s10, "Filas de Preferência")
b[0] = "Ordem de Preferência"
b[1] = ("Têm prioridade, observada entre si a ordem cronológica: 1. créditos alimentares de titulares com 60 anos ou mais, com doença grave "
        "ou com deficiência, até o triplo do valor da requisição de pequeno valor, admitido o fracionamento (art. 100, § 2º); 2. demais "
        "créditos alimentares (§ 1º); 3. créditos em geral. Obrigações de pequeno valor (RPV) não entram na fila de precatórios (§ 3º). O § 20 "
        "do art. 100 não cria preferência: permite pagar precatório de valor superior a 15% do total apresentado com 15% no exercício "
        "seguinte e o restante em cinco parcelas anuais.")
b = bul(s10, "Regime Especial")
b[0] = "Regimes Especiais e Limites de Pagamento"
b[1] = ("Estados, DF e Municípios em mora tiveram regime especial nos arts. 101 a 105 do ADCT (EC 94/2016 e 99/2017, prazo estendido "
        "pela EC 109/2021), com depósito de percentual da RCL e parte dos recursos para acordos diretos. A EC 136/2025 substituiu esse "
        "prazo por limites anuais de pagamento de 1% a 5% da RCL do exercício anterior, conforme o tamanho do estoque em mora. Na União, a "
        "EC 114/2021 criou limite anual para pagamento de precatórios (art. 107-A do ADCT), e a EC 136/2025 retirou os precatórios federais "
        "do limite de despesas primárias a partir de 2026.")
s10["tip"] = ["Alerta de Prova: Vedação à Designação de Casos ou Pessoas",
              "O orçamento não pode destinar dotação a precatório de pessoa ou processo específico; vale a ordem cronológica, ressalvadas "
              "as preferências constitucionais."]

# ------------------------------------------------------------ 11
s11 = sec("11. Dívida dos Estados")
s11["tip"][1] = "A LC 148/2014 aplica o menor encargo entre IPCA mais 4% ao ano e a taxa Selic, e não a soma dos dois."

# ------------------------------------------------------------ 12. fundo de compensação
s12 = sec("12. Reforma Tributária")
s12["content"] = trocar(s12["content"], "A LC nº 214/2025, que regulamenta a Emenda Constitucional nº 132/2023 e institui o IBS e a CBS, criou o Fundo de Compensação de Benefícios Fiscais do ICMS",
                        "A Emenda Constitucional nº 132/2023 (art. 12 do ADCT) instituiu o Fundo de Compensação de Benefícios Fiscais ou "
                        "Financeiro-Fiscais do ICMS, regulamentado pela LC nº 214/2025 (arts. 384 a 405),")
b = bul(s12, "Benefício Fiscal Oneroso")
b[1] = b[1] + " Além disso, o benefício precisa ter sido concedido por prazo certo e sob condição (art. 178 do CTN) e regularmente concedido até 31/05/2023."
b = bul(s12, "Prazo e Custeio")
b[1] = trocar(b[1], "a habilitação dos beneficiários seguiu o prazo fixado pela Portaria RFB nº 635/2025, de 1º de janeiro de 2026 a 31 de dezembro de 2028.",
              "a habilitação dos beneficiários na Receita Federal vai de 1º de janeiro de 2026 a 31 de dezembro de 2028 (LC 214/2025, art. "
              "388, parágrafo único; Portaria RFB nº 635/2025), por benefício e pelo e-CAC.")
s12["tip"] = ["Alerta de Prova: Só o Benefício Oneroso é Compensado",
              "Incentivo sem contrapartida do beneficiário (não oneroso) não dá acesso ao Fundo de Compensação."]

# ------------------------------------------------------------ 13
s13 = sec("13. Aprofundamento")
s13["tip"][1] = s13["tip"][1].replace("Sempre calcule", "Calcule").replace(", nunca sobre a receita corrente bruta.", ", e não sobre a receita corrente bruta.")
b = bul(s13, "Exercício de Verificação")
b[1] = b[1].replace("o Executivo ULTRAPASSOU seu limite", "o Executivo ultrapassou seu limite")

# ------------------------------------------------------------ 14. armadilhas
s14 = sec("14. As 10 Grandes Armadilhas")
s14["title"] = "14. As 10 Grandes Armadilhas de Finanças Públicas"
s14["content"] = "Quadro com 10 confusões conceituais comuns em Finanças Públicas e LRF; a base de cada uma está nas seções anteriores."

# ------------------------------------------------------------ 15. orçamento-programa, impositivo, execução
S.append({
    "title": "15. Orçamento-Programa, Orçamento Impositivo e Execução",
    "content": "Temas de 6 questões reais do CNU 2024 que a apostila não cobria: técnica do orçamento-programa, orçamento impositivo, "
               "limitação de empenho, descentralização de créditos, metas fiscais e políticas econômicas.",
    "bullets": [
        ["Orçamento Tradicional versus Orçamento-Programa",
         "O tradicional controla o objeto de gasto (o que se compra) e o órgão que gasta. O orçamento-programa (Lei 4.320/1964 e Decreto-Lei "
         "200/1967; programas desde a Portaria MOG nº 42/1999) parte do diagnóstico dos problemas, identifica alternativas viáveis para "
         "resolvê-los (CNU 2024, bloco 6, tarde, 31), organiza a despesa em programas com objetivos, metas quantificadas, custos e "
         "indicadores, e avalia resultados. Participação social é marca do orçamento participativo, não requisito do orçamento-programa."],
        ["Orçamento Impositivo",
         "A administração tem o dever de executar as programações orçamentárias para garantir a entrega de bens e serviços à sociedade (art. 165, "
         "§ 10, EC 100/2019). As emendas individuais (EC 86/2015) e de bancada (EC 100/2019) têm execução obrigatória, salvo impedimento de "
         "ordem técnica (art. 166, §§ 9º a 13). O modelo aumenta a rigidez e reduz o espaço de contingenciamento (CNU 2024, bloco 7, tarde, 36)."],
        ["Limitação de Empenho (Contingenciamento)",
         "Se a receita puder não comportar as metas de resultado da LDO, os Poderes limitam empenho e movimentação financeira nos 30 dias "
         "seguintes ao fim de cada bimestre (LRF, art. 9º); não podem ser limitadas as despesas que são obrigações constitucionais e legais. "
         "A limitação afeta a previsibilidade e a tempestividade dos recursos das políticas públicas (CNU 2024, manhã, 20)."],
        ["Descentralização de Créditos",
         "Transferência de crédito orçamentário de uma unidade para outra, sem alterar a lei: interna (provisão, no mesmo órgão) ou externa "
         "(destaque, entre órgãos). As dotações descentralizadas devem ser usadas integralmente no objeto do programa de trabalho, respeitada a "
         "classificação funcional programática; empresa pública fora dos orçamentos fiscal e da seguridade que atua como agente financeiro do "
         "governo pode recebê-las (CNU 2024, bloco 7, tarde, 39). Repasse e sub-repasse são as transferências financeiras correspondentes."],
        ["Metas Fiscais, LDO e LOA",
         "A meta de resultado primário está no Anexo de Metas Fiscais da LDO; as despesas primárias são fixadas na LOA (CNU 2024, bloco 6, tarde, "
         "33). Necessidade de financiamento do setor público nominal = juros nominais menos resultado primário: com superávit primário menor "
         "que os juros, a NFSP aumenta (BNDES 2024, Economia, 43)."],
        ["Política Fiscal e Subsídios",
         "Política fiscal age sobre gastos e receitas do governo, inclusive incentivos fiscais; câmbio, juros e crédito pertencem às políticas "
         "cambial e monetária (BNDES 2024, Conhecimentos Básicos, 6). Na classificação de subsídios usada pelo TCU, benefícios tributários são "
         "renúncias, benefícios financeiros são desembolsos que constam do orçamento (equalização de juros e preços, assunção de dívidas) e "
         "benefícios creditícios vêm de programas de crédito com taxas abaixo do custo de captação (Conhecimentos Básicos, 8)."],
    ],
    "tip": ["Tradicional Olha o Insumo, Programa Olha o Resultado",
            "Pergunta sobre controle de objetos de gasto aponta para o orçamento tradicional; sobre objetivos, metas, alternativas e "
            "avaliação, para o orçamento-programa."],
})

# ------------------------------------------------------------ 16. Como a Cesgranrio cobra
S.append({
    "title": "16. Como a Cesgranrio Cobra Finanças Públicas",
    "content": "Base real: 21 questões no banco. CNU 2024, manhã (Conhecimentos Gerais, iguais nos blocos 1 a 7): 4 (LDO, E), 5 (pessoal e RCL, "
               "C), 19 (estimar e fixar, D), 20 (limitação de empenho, C). CNU 2024, tarde: bloco 2, 2 (transparência e transferências "
               "voluntárias, A); bloco 6, 31 (orçamento-programa, B) e 33 (metas fiscais na LDO, E); bloco 7, 31 (despesas de capital, D), 33 "
               "(dívida fundada, E), 34 (LRF, art. 44, E), 35 (receita corrente e de capital, B), 36 (orçamento impositivo, B), 37 (função "
               "alocativa, C), 38 (orçamento de investimento, D) e 39 (descentralização, A). BNDES 2024: Conhecimentos Básicos 6 (política "
               "fiscal, E) e 8 (subsídios, C); Economia 43 (NFSP, D) e 44 (sistema tributário ideal, D); Ciências Contábeis 68 (relato "
               "integrado, D) e 70 (encontro de contas, D). As 12 primeiras citadas do CNU que não constavam do banco formam o lote B10, "
               "importado nesta revisão.",
    "bullets": [
        ["1. Conceito Antes de Cálculo",
         "Só a questão 31 do bloco 7 exige conta, e ela é uma soma. As demais cobram definição: o que é receita de capital, qual lei traz cada "
         "conteúdo, o que caracteriza o orçamento-programa ou o impositivo."],
        ["2. Lei Seca com Alternativas Vizinhas",
         "A banca troca o conteúdo de um instrumento pelo de outro (LDO, PPA, LOA) ou cria exceções que a lei não tem (questão 34: só a "
         "previdência é exceção do art. 44). Conhecer a lista exata do dispositivo elimina os distratores."],
        ["3. Dado Real para Interpretar",
         "Enunciados com números do Tesouro, do PLOA ou de notícias da Câmara (questões 4 e 5 da manhã e 33 do bloco 6) pedem leitura: a resposta "
         "sai da regra, e não de conta."],
        ["4. Teoria de Finanças Públicas",
         "Funções de Musgrave, princípios de um bom sistema tributário e tipos de subsídio aparecem tanto no CNU quanto no BNDES."],
    ],
    "tip": ["Estratégia de Prova",
            "Identifique primeiro o instrumento ou o artigo de que a questão trata (PPA, LDO, LOA, LRF, Lei 4.320) e só depois leia as "
            "alternativas; a maioria dos distratores pertence a um instrumento vizinho."],
})

# ------------------------------------------------------------ 17. Referências
S.append({
    "title": "17. Referências e Conferência",
    "content": "Revisão para o padrão Cesgranrio em 03/12/2026 (seções 15 a 17 e ajustes nas anteriores). A apostila não tinha seção de "
               "referências; esta foi criada na revisão.",
    "bullets": [
        ["Referências",
         "Constituição Federal de 1988 (arts. 100, 165 a 169) e ADCT (arts. 12, 101 a 105 e 107-A), com as Emendas Constitucionais nº 86/2015, "
         "94/2016, 100/2019, 109/2021, 113/2021, 114/2021, 132/2023 e 136/2025; Lei nº 4.320/1964; Decreto-Lei nº 200/1967; Lei Complementar "
         "nº 101/2000 (LRF); Lei nº 9.496/1997; Lei Complementar nº 148/2014; Lei Complementar nº 214/2025; Portaria RFB nº 635/2025; Manual de "
         "Contabilidade Aplicada ao Setor Público (MCASP); Giacomoni, Orçamento Público; Musgrave, Teoria das Finanças Públicas; cadernos e "
         "gabaritos oficiais do CNU 2024 (manhã e tarde, blocos 2, 6 e 7) e do BNDES 2024. Conferidos na web em 03/12/2026: EC 114/2021, EC "
         "136/2025 e a habilitação ao Fundo de Compensação (Portaria RFB nº 635/2025)."],
        ["Corrigido na revisão de 03/12/2026",
         "Conteúdo da LDO no art. 165, § 2º; lançamento restrito a receitas tributárias; cancelamento de restos a pagar como receita "
         "orçamentária; dica do art. 42 da LRF; fila de precatórios para micro e pequenas empresas e regime especial atribuído à EC 113/2021; "
         "origem do Fundo de Compensação; ressalva da revisão geral anual no limite prudencial; compensação da renúncia de receita; "
         "armadilhas atribuídas a duas bancas sem fonte; travessões; exclamações e caixa alta em dicas."],
        ["A conferir",
         "Percentuais e faixas da EC 136/2025 para estados e municípios; dispositivo exato da norma de descentralização de créditos citada na "
         "questão 39 do bloco 7; encargos originais da Lei nº 9.496/1997 (de 6% a 9% ao ano); tratamento do cancelamento de restos a pagar na "
         "edição vigente do MCASP; alterações da Portaria RFB nº 635/2025 em 2026."],
    ],
    "tip": ["Regra de Conteúdo",
            "Prevalecem o texto da Constituição, das leis e dos manuais oficiais na data da prova. Em caso de divergência com esta apostila, vale a fonte oficial."],
})

ap["subtitle"] = ap["subtitle"] + ", Orçamento-Programa e Impositivo e como a Cesgranrio cobra"

with open(ARQ, "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)
print(f"Apostila de Finanças Públicas atualizada: {len(S)} seções.")
