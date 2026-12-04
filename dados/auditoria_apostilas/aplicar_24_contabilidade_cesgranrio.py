"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Contabilidade Geral e de Custos.

1. Corrige erros factuais encontrados na releitura de 01/12/2026 (PCASP, EBITDA na DRE, faixas numéricas do
   CPC 25, alcance do teste de impairment, base da reserva legal, mnemônico DEPPA, obrigatoriedade da DFC e DVA).
2. Acrescenta o que a Cesgranrio cobrou nas provas reais do banco (BNDES 2024 e CNU 2024): melhor estimativa e
   contrato oneroso (CPC 25), reversão de impairment, transações sem fluxo de caixa e classificação da receita
   (MCASP), Contabilidade Avançada (CPC 06, 15, 18, 22, 36, 46 e 48), análise das demonstrações e EVA.
3. Troca a seção de armadilhas atribuídas a outras bancas por armadilhas neutras e cria a seção
   "Como a Cesgranrio cobra Contabilidade", citando as questões reais pela fonte.
Idempotente. Relatório: dados/auditoria_apostilas/24_contabilidade_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_24_contabilidade_cesgranrio.py
"""
import json
import os
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
dados = json.load(open(ARQ, encoding="utf-8"))
ap = next(a for a in dados if a["filename"] == "Apostila_Contabilidade_Geral.pdf")
S = ap["sections"]

if any(s["title"].startswith("15. Como a Cesgranrio") for s in S):
    print("Apostila de Contabilidade já atualizada para a Cesgranrio; nada a fazer.")
    sys.exit(0)


def bul(sec, inicio):
    return next(b for b in sec["bullets"] if b[0].strip().startswith(inicio))


def trocar(txt, velho, novo):
    assert velho in txt, "trecho não encontrado: " + velho[:80]
    return txt.replace(velho, novo)


# ---------------------------------------------------------------- correções factuais
# Seção 2: base da reserva legal é o capital social (Lei 6.404, art. 193)
b = bul(S[1], "As Reservas de Lucros")
b[1] = trocar(b[1], "até o limite obrigatório de 20% do Capital Social Realizado",
              "até o limite de 20% do capital social (Lei nº 6.404/1976, art. 193)")

# Seção 3: o resultado antes do resultado financeiro é o EBIT (Lajir), não o EBITDA
b = bul(S[2], "Estrutura da DRE")
b[1] = trocar(b[1], "(=) Resultado Operacional Antes das Despesas Financeiras (EBITDA / LAJIDA)",
              "(=) Resultado antes do resultado financeiro (corresponde ao EBIT ou Lajir; o EBITDA ou Lajida soma de volta a depreciação, a amortização e a exaustão)")

# Seção 5: alcance do teste de impairment e reversão
b = bul(S[4], "Teste de Redução ao Valor Recuperável")
b[1] = trocar(b[1], "Obrigatório para ativos imobilizados e intangíveis.",
              "Aplica-se quando há indício de desvalorização, avaliado ao fim de cada período; é anual, com ou sem indício, para o goodwill, o intangível de vida útil indefinida e o intangível ainda não disponível para uso (CPC 01, itens 9 e 10).")
S[4]["bullets"].append([
    "Reversão da Perda (CPC 01, itens 114 a 117 e 124)",
    "Se a perda reconhecida deixar de existir, ela é revertida, mas o novo valor contábil não pode superar o valor contábil que existiria, líquido de depreciação, se a perda nunca tivesse sido reconhecida. A perda de goodwill nunca é revertida. Exemplo real (BNDES 2024, Ciências Contábeis, questão 41): ativo de 150.000 com recuperável de 116.000 em 2019 (perda de 34.000), vida remanescente de 10 anos; em 2023, após 4 anos, o valor contábil é 116.000 - 46.400 = 69.600, mais benfeitoria de 25.000, igual a 94.600. O teto é 150.000 - 4 x 15.000 + 25.000 = 115.000. Como o recuperável (118.000) passa do teto, a reversão é 115.000 - 94.600 = 20.400.",
])

# Seção 6: retirar faixas numéricas da dica e acrescentar o que a banca cobrou
S[5]["tip"] = [
    "Matriz de Decisão do CPC 25",
    "Saída provável e valor estimável com confiabilidade: reconhece provisão. Saída possível: apenas divulga em notas explicativas. Saída remota: nada a fazer. O CPC 25 não fixa percentuais para provável, possível e remota; provável significa mais provável que sim do que não (item 23).",
]
S[5]["bullets"].append([
    "Melhor Estimativa, Contrato Oneroso e Falta de Mensuração Confiável",
    "Melhor estimativa (itens 36 a 40): em grande população de itens, usa-se o valor esperado (média ponderada pelas probabilidades); em obrigação isolada, o resultado mais provável pode ser a melhor estimativa, considerando os demais resultados. Exemplo real (BNDES 2024, Ciências Contábeis, questão 39): cenários de 350.000 (30%), 250.000 (40%) e 60.000 (30%), com grande dispersão e probabilidades próximas: provisão de 223.000. Contrato oneroso (itens 66 a 69): quando os custos inevitáveis superam os benefícios esperados, a obrigação presente é provisionada. Obrigação presente sem estimativa confiável do valor: não há provisão; é passivo contingente, divulgado (BNDES 2024, Ciências Contábeis, questão 60).",
])

# Seção 7: obrigatoriedade da DFC e da DVA
S[6]["content"] = trocar(S[6]["content"], "A DFC e a DVA são demonstrações financeiras obrigatórias pela Lei nº 6.404/76 e CPCs que complementam a análise patrimonial e de valor adicionado.",
                         "A DFC e a DVA complementam a análise patrimonial e de valor adicionado. Pela Lei nº 6.404/1976 (art. 176), a DFC é obrigatória, mas a companhia fechada com patrimônio líquido inferior a R$ 2 milhões na data do balanço fica dispensada; a DVA é obrigatória para as companhias abertas.")

# Seção 8: o absorção é aceito na contabilidade societária e exigido pela legislação do IR
b = bul(S[7], "Custeio por Absorção")
b[1] = trocar(b[1], "Método exigido pela Lei nº 6.404/76 e pela legislação do Imposto de Renda (RIR).",
              "Método usado na contabilidade societária para avaliar estoques (CPC 16) e exigido pela legislação do Imposto de Renda. Os custos indiretos chegam aos produtos por rateio (BNDES 2024, Ciências Contábeis, questão 51).")

# Seção 10: classes do PCASP estavam erradas
b = bul(S[9], "Plano de Contas Aplicado ao Setor Público")
b[1] = trocar(b[1], "organizada em classes que separam contas de natureza orçamentária (classes 6 e 7) das contas de natureza patrimonial (classes 1 a 5, compatíveis com o Balanço Patrimonial e a DVP)",
              "organizada em oito classes: natureza patrimonial nas classes 1 a 4 (1 Ativo, 2 Passivo e Patrimônio Líquido, 3 VPD e 4 VPA), natureza orçamentária nas classes 5 e 6 (controles da aprovação e da execução do planejamento e orçamento) e natureza de controle nas classes 7 e 8 (controles devedores e credores)")
S[9]["bullets"].append([
    "Receita por Categoria Econômica e Transações sem Fluxo de Caixa",
    "Pela Lei nº 4.320/1964 (art. 11), as receitas orçamentárias são correntes (tributárias, como os impostos, de contribuições, patrimonial, de serviços, transferências correntes) ou de capital (operações de crédito, alienação de bens, amortização de empréstimos, transferências de capital). Exemplo real: CNU 2024, bloco 7, questão 35. Transações sem efetivo fluxo de caixa, como a compensação entre dívida ativa e precatórios, devem ser registradas como receita e despesa orçamentárias; o simples encontro de contas entre ativo e passivo omite essas execuções e distorce a apuração dos resultados fiscais (BNDES 2024, Ciências Contábeis, questão 70).",
])

# Seção 12: armadilhas neutras, sem atribuição a outras bancas
S[11]["title"] = "12. As 10 Armadilhas Mais Comuns de Contabilidade e Custos"
S[11]["content"] = "Quadro com as armadilhas conceituais mais frequentes em provas de Contabilidade Geral e Custos."
b = bul(S[11], "Pegadinha 4")
b[1] = "Se a saída de recursos for provável e o valor puder ser estimado com confiabilidade, reconhece a provisão no balanço. Se for possível, apenas divulga em notas explicativas."
b = bul(S[11], "Pegadinha 10")
b[0] = "Pegadinha 10: Reserva Legal Limita-se a 20% do Capital Social"
b[1] = "A destinação obrigatória de 5% do lucro líquido cessa quando a reserva legal atingir 20% do capital social (Lei nº 6.404/1976, art. 193)."
S[11]["tip"] = [
    "Síntese Final de Contabilidade e Custos",
    "Lembre-se: UEPS é proibido; o absorção é o custeio exigido pelo IR; Ações em Tesouraria reduzem o PL; o PEF exclui a depreciação; e DEPPA é a ordem das participações estatutárias.",
]

# ---------------------------------------------------------------- novas seções
S.append({
    "title": "13. Contabilidade Avançada Cobrada pela Cesgranrio (CPC 06, 15, 18, 22, 36, 46 e 48)",
    "content": "Nas provas reais da Cesgranrio, a Contabilidade Avançada aparece em casos numéricos que pedem a aplicação de um pronunciamento citado pelo número no próprio enunciado. Os tópicos abaixo são os que a banca cobrou no BNDES 2024.",
    "bullets": [
        ["Arrendamento no Arrendatário (CPC 06 R2)",
         "O arrendatário não classifica o arrendamento em operacional ou financeiro: reconhece, na data de início, um ativo de direito de uso e um passivo de arrendamento (modelo único), com isenções opcionais para arrendamentos de curto prazo (12 meses ou menos) e de ativos de baixo valor. O passivo é o valor presente dos pagamentos, descontados pela taxa implícita, se puder ser determinada; se não, pela taxa incremental de financiamento do arrendatário (item 26). A classificação em operacional ou financeiro continua existindo só para o arrendador (itens 61 a 66). Exemplo real: BNDES 2024, Ciências Contábeis, questão 46."],
        ["Combinação de Negócios e Consolidação (CPC 15 e CPC 36)",
         "Controle (CPC 36) exige poder sobre a investida, exposição ou direito a retornos variáveis e capacidade de usar o poder para afetar esses retornos. Goodwill (CPC 15) = contraprestação transferida (somada à participação de não controladores e à participação anterior, quando houver) menos o valor justo dos ativos identificáveis adquiridos, líquidos dos passivos assumidos. O passivo contingente da adquirida entra na combinação se for obrigação presente mensurável com confiabilidade, ainda que a saída não seja provável (CPC 15, item 23). Na consolidação, somam-se os saldos, elimina-se o investimento contra o patrimônio líquido da controlada, eliminam-se saldos e resultados entre as empresas e reconhecem-se as mais-valias e o goodwill. Exemplos reais: BNDES 2024, Ciências Contábeis, questão 43 (objetiva) e questão 4 da discursiva (mais-valia de R$ 1.370.000 e goodwill de R$ 15.230.000)."],
        ["Equivalência Patrimonial e Lucro Não Realizado (CPC 18)",
         "Coligadas, controladas em conjunto e, no balanço individual, controladas são avaliadas pela equivalência patrimonial: o investimento acompanha a participação no patrimônio líquido da investida. O lucro em operações entre investidora e investida que ainda está no estoque do comprador é eliminado. Exemplo real (BNDES 2024, Ciências Contábeis, questão 47): investidora com 80%; lucro da investida de 250.000; venda de 80.000 à investidora com margem de 30% (lucro de 24.000), da qual 70% já foi revendida a terceiros. Lucro não realizado: 30% x 24.000 = 7.200. Equivalência: 80% x (250.000 - 7.200) = 194.240."],
        ["Segmentos Operacionais (CPC 22)",
         "Divulga-se o segmento que atinja 10% de qualquer destes parâmetros: receita combinada (interna e externa); lucro ou prejuízo, comparado ao maior, em módulo, entre o lucro combinado dos segmentos lucrativos e o prejuízo combinado dos deficitários; ou ativos combinados. Além disso, as receitas externas dos segmentos divulgados devem somar pelo menos 75% da receita da entidade (item 15). Exemplo real: BNDES 2024, Ciências Contábeis, questão 38, em que dois produtos passam pela receita e outros dois pelo teste do resultado."],
        ["Valor Justo e Maior e Melhor Uso (CPC 46)",
         "Valor justo é o preço que seria recebido pela venda de um ativo ou pago pela transferência de um passivo em transação não forçada entre participantes do mercado na data de mensuração. Para ativo não financeiro, considera-se o maior e melhor uso (fisicamente possível, legalmente permitido e financeiramente viável), isoladamente ou em conjunto com outros ativos. Hierarquia: nível 1, preços cotados em mercado ativo para itens idênticos; nível 2, outros dados observáveis; nível 3, dados não observáveis. Exemplo real: BNDES 2024, Ciências Contábeis, questão 40 (uso industrial de 4.500.000, contra 2.500.000 do uso residencial depois dos custos de demolição e conversão)."],
        ["Instrumentos Financeiros (CPC 48)",
         "Os ativos financeiros são classificados em custo amortizado, valor justo por meio de outros resultados abrangentes ou valor justo por meio do resultado, conforme o modelo de negócios e as características contratuais dos fluxos de caixa (teste de somente pagamentos de principal e juros). Cláusulas de pré-pagamento ou prorrogação que preservam fluxos de principal e juros passam no teste; o título conversível em número fixo de ações falha, porque o retorno depende do valor do patrimônio do emissor. Em ativo financeiro, o derivativo embutido não é separado: avalia-se o contrato híbrido inteiro. Exemplo real: BNDES 2024, Ciências Contábeis, questão 45."],
    ],
    "tip": ["Como estudar estes pronunciamentos",
            "A banca cita o pronunciamento pelo número e traz um caso numérico. Mais do que decorar definições, treine o critério de aplicação de cada norma: os testes de 10% do CPC 22, o teto da reversão do CPC 01, a taxa de desconto do CPC 06 e a eliminação do lucro não realizado do CPC 18."],
})

S.append({
    "title": "14. Análise das Demonstrações e Indicadores de Valor",
    "content": "Índices de liquidez e rentabilidade, a decomposição do retorno e os indicadores de criação de valor, todos cobrados em questões reais da Cesgranrio.",
    "bullets": [
        ["Índices de Liquidez",
         "Corrente = Ativo Circulante / Passivo Circulante. Seca = (Ativo Circulante - Estoques) / Passivo Circulante. Imediata = Disponível / Passivo Circulante. Geral = (Ativo Circulante + Realizável a Longo Prazo) / (Passivo Circulante + Passivo Não Circulante)."],
        ["Rentabilidade e Decomposição (Du Pont)",
         "Margem líquida = Lucro Líquido / Receita. Giro do ativo = Receita / Ativo Total. Retorno sobre o ativo = Lucro Líquido / Ativo Total = margem x giro. Retorno sobre o patrimônio líquido = Lucro Líquido / Patrimônio Líquido. Exemplo real (BNDES 2024, Ciências Contábeis, questão 42): uma empresa de energia, com giro de 0,5 e margem de 30%, e uma varejista, com giro de 5 e margem de 3%, chegam ao mesmo retorno sobre o ativo de 15%."],
        ["EBIT, EBITDA e a Fonte da Depreciação",
         "EBIT (Lajir) é o resultado antes do resultado financeiro e dos tributos sobre o lucro. EBITDA (Lajida) = EBIT + depreciação + amortização (e exaustão). Na questão real do BNDES 2024 (Ciências Contábeis, questão 36), a depreciação e a amortização a somar eram as totais, informadas na DFC (220.000), e não só a parcela que aparecia em linha própria da DRE (30.000)."],
        ["EVA e MVA",
         "EVA (valor econômico agregado) = lucro operacional após os tributos menos o custo de todo o capital empregado (capital investido x custo médio ponderado de capital). EVA positivo indica que a empresa cobriu as despesas, remunerou inclusive o capital próprio e gerou valor (BNDES 2024, Ciências Contábeis, questão 63). MVA (valor de mercado agregado) = valor de mercado da empresa menos o capital investido; corresponde ao valor presente dos EVAs esperados."],
    ],
    "tip": ["Armadilha frequente",
            "Duas empresas muito diferentes podem ter o mesmo retorno sobre o ativo: uma por margem alta e giro baixo, outra por margem baixa e giro alto. Antes de comparar, decomponha o retorno em margem e giro."],
})

S.append({
    "title": "15. Como a Cesgranrio Cobra Contabilidade",
    "content": "Padrão observado nas questões reais da Cesgranrio de nível superior presentes no simulado (BNDES 2024 e CNU 2024), citadas pela fonte. No simulado, use a opção \"Somente Cesgranrio\" para treiná-las.",
    "bullets": [
        ["1. Caso Numérico com Alternativas que Correspondem a Erros Previsíveis",
         "Cada alternativa errada costuma ser o resultado de um erro específico. Na exaustão de petróleo (BNDES 2024, Ciências Contábeis, questão 37), 2.032.000 é de quem esquece o aluguel e 1.870.000 de quem lança o recondicionamento como despesa além de capitalizá-lo; a resposta é 1.970.000. Na reversão de impairment (questão 41), 23.400 é de quem ignora o teto da reversão e 4.600 de quem esquece de somar a benfeitoria ao teto. Treine refazendo a conta e identificando o erro de cada alternativa."],
        ["2. Norma Citada pelo Número no Comando",
         "\"Considerando-se as informações apresentadas e os preceitos do CPC 22...\". Apareceram CPC 22 (questão 38), CPC 25 (questões 39 e 60), CPC 46 (questão 40), CPC 01 (questão 41), CPC 48 (questão 45) e CPC 06 R2 (questão 46). A pergunta é sobre o critério de aplicação, não sobre a definição isolada."],
        ["3. Formato do Enunciado e das Alternativas",
         "O enunciado termina em frase incompleta (\"verifica-se que o cálculo do resultado anual... será de\"), completada pela alternativa. As alternativas numéricas vêm em ordem crescente (questões 37 e 41). Comando negativo (\"EXCETO\", \"INCORRETA\") é raro nesta banca."],
        ["4. Temas que Mais Apareceram",
         "Provisões e contingências (CPC 25); custos e análise custo-volume-lucro (questões 51, 52, 58 e 62); Contabilidade Avançada (questões 38, 43, 45 e 47); análise das demonstrações e indicadores (questões 36, 42 e 63); setor público (questões 68 e 70, e CNU 2024, bloco 7, questão 35); tributos federais sobre o lucro (questões 50, 53 e 57)."],
        ["5. Discursiva de Contabilidade",
         "No BNDES 2024, a prova discursiva de Ciências Contábeis cobrou orçamento empresarial (quatro indicadores ligados aos relatórios contábeis, dois tipos de variação significativa e os orçamentos rígido, SWAT e misto), combinação de negócios (atributos de controle do CPC 36, fatores do CPC 15 para identificar o adquirente, mais-valia e goodwill) e opinião modificada pela NBC TA 705. Cada item tem valor explícito, e o padrão de resposta lista mais opções do que o candidato precisa apresentar."],
    ],
    "tip": ["Estratégia de Prova",
            "Monte quadros comparativos de conceitos vizinhos (provisão, passivo contingente e ativo contingente; absorção e variável; PEC, PEE e PEF; EBIT e EBITDA), porque os distratores da banca costumam ser definições corretas do conceito ao lado. Na dúvida entre alternativas, eliminar as que você sabe erradas rende mais do que qualquer palpite pela letra."],
})

ap["subtitle"] = ("CPC 00 R2, Balanço, DRE, CPC 16, CPC 27 e 01, CPC 25, DFC e DVA, Custos e CVL, Setor Público, "
                  "Contabilidade Avançada (CPC 06, 15, 18, 22, 36, 46 e 48), Análise das Demonstrações e como a Cesgranrio cobra")

json.dump(dados, open(ARQ, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"Apostila de Contabilidade atualizada: {len(S)} seções.")
