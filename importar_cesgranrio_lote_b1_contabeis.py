"""Fase B, lote B1: questões reais de Contabilidade da Cesgranrio (BNDES 2024, Prova 7).

Fonte: BNDES, Seleção Pública Edital nº 01/2024 (Fundação Cesgranrio), prova objetiva da manhã de
13/10/2024, Analista / Ciências Contábeis (Prova 7). Caderno e "Gabarito Final, após avaliação dos
recursos" baixados da página oficial do BNDES em 01/12/2026 (cópias em dados/cesgranrio_provas/bndes2024/).
Gabarito lido pelo parser de dados/cesgranrio_provas/analise_gabaritos_cesgranrio.py (coluna da Prova 7)
e conferido por resolução própria de cada questão.

Critério (PLANO_MODO_CESGRANRIO.md, Fase B): só questão real, gabarito definitivo, disciplina equivalente
às da SEFAZ-BA. Ficaram de fora: 36, 44, 47, 54, 58 e 62 (já importadas no lote piloto); 48, 49, 55, 56,
59 e 61 (Cosif e normas do Banco Central, específicas de instituição financeira); 64 (NBC TA 315: as cinco
alternativas constam como indicativos de risco na própria norma, sem justificativa honesta para os
distratores) e 69 (dúvida não resolvida sobre a alternativa E).

Uso: python importar_cesgranrio_lote_b1_contabeis.py   (idempotente: substitui o lote se já existir)
"""
import json
import os
import shutil
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(BASE, "questions.json")
PREFIXO = "cesg_b1_bndes2024_contabeis_"
URL_PAGINA = "https://www.bndes.gov.br/wps/portal/site/home/quem-somos/trabalhar-no-bndes/concursos-selecao-publica-2024"

GERAL_AMBOS = dict(category="general", cargos=["auditor_ti", "agente"], escopo="edital_ba_2022")
GERAL_AUDITOR = dict(category="general", cargos=["auditor_ti"], escopo="correlato")


def q(numero, perfil, subject, topic, question, options, correct, explanation, option_explanations, fundamento):
    item = {
        "id": f"{PREFIXO}{numero}",
        "subject": subject,
        "topic": topic,
        "source": f"Cesgranrio - BNDES (2024) - Analista / Ciências Contábeis (Prova 7), questão {numero}",
        "question": question,
        "options": options,
        "correct": correct,
        "explanation": explanation,
        "option_explanations": option_explanations,
        "fundamento": fundamento,
        "banca": "CESGRANRIO",
        "certame": "BNDES 2024",
        "nivel": "superior",
        "gabarito_oficial_conferido": True,
        "gabarito_status": "definitivo",
        "origem": URL_PAGINA,
        "lote": "B1",
    }
    item.update(perfil)
    return item


QUESTOES = [
    q(37, GERAL_AMBOS, "Contabilidade Geral", "Exaustão de recursos minerais e resultado da operação",
      "Uma empresa S.A. arrendou uma propriedade na qual foi descoberto petróleo no solo. Os poços nessa propriedade produziram 40.000 barris de petróleo durante o ano, que foram vendidos a um preço médio de R$ 60,00 por barril. Os recursos petrolíferos totais dessa propriedade são estimados em 500.000 barris. O arrendamento previa um pagamento total de R$ 1.500.000,00 ao arrendador (proprietário), antes que a perfuração pudesse ser iniciada, e um aluguel anual de R$ 62.000,00. Um prêmio de 10% do preço de venda de cada barril de petróleo extraído é pago anualmente ao arrendador. Além disso, a empresa S.A. (arrendatária) deverá limpar todos os resíduos e detritos da perfuração e suportar os custos de recondicionamento da terra quando os poços forem abandonados. O justo valor estimado, no momento do arrendamento, dessa limpeza e desse recondicionamento, é de R$ 100.000,00.\n\nConsiderando-se as informações apresentadas, verifica-se que o cálculo do resultado anual dessa operação em relação à propriedade arrendada pela empresa S.A., em reais, será de",
      {"A": "1.870.000", "B": "1.962.000", "C": "1.970.000", "D": "2.032.000", "E": "2.090.000"},
      "C",
      "Receita: 40.000 x R$ 60 = 2.400.000. A base exaurível é o pagamento inicial mais o valor justo da obrigação de recondicionamento, que se capitaliza no ativo: 1.500.000 + 100.000 = 1.600.000. Taxa de exaustão: 40.000 / 500.000 = 8%, logo exaustão de 128.000. Prêmio ao arrendador: 10% x 2.400.000 = 240.000. Aluguel: 62.000. Resultado: 2.400.000 - 128.000 - 240.000 - 62.000 = 1.970.000.",
      {"A": "Fica R$ 100.000 abaixo do correto: lança o custo de recondicionamento como despesa do ano, além de já tê-lo incluído na base da exaustão.",
       "B": "Fica R$ 8.000 abaixo do correto: equivale a exaurir uma base de R$ 1.700.000, contando duas vezes o custo de recondicionamento.",
       "C": "Correta. 2.400.000 - 128.000 (exaustão de 8% sobre 1.600.000) - 240.000 (prêmio) - 62.000 (aluguel) = 1.970.000.",
       "D": "Esquece o aluguel anual de R$ 62.000: 2.400.000 - 128.000 - 240.000 = 2.032.000.",
       "E": "Omite o pagamento inicial de R$ 1.500.000 da base de exaustão, exaurindo apenas os R$ 100.000 do recondicionamento (8.000)."},
      "CPC 27 (custo do ativo inclui a estimativa de desmontagem e restauração do local); exaustão proporcional às unidades extraídas"),

    q(38, GERAL_AUDITOR, "Contabilidade Avançada", "Informações por segmento (CPC 22): limites quantitativos",
      "Uma empresa S.A. apresentou as seguintes informações em sua Demonstração do Resultado do Exercício de 20X4.\n\nReceitas: R$ 1.000.000\nCusto dos produtos vendidos: R$ 400.000\nLucro Bruto: R$ 600.000\nDespesas operacionais: R$ 200.000\nDepreciação: R$ 40.000\nLucro Líquido: R$ 360.000\n\nOs seguintes dados foram compilados em relação aos produtos da empresa S.A., em 20X4.\n\nPercentual de cada produto (A; B; C; D; E)\nReceitas: 34%; 47%; 9%; 8%; 2%\nCusto dos produtos vendidos: 46%; 44%; 3%; 2%; 5%\nDespesas operacionais: 30%; 44%; 15%; 5%; 6%\nDepreciação: 40%; 34%; 12%; 6%; 8%\n\nConsiderando-se as informações apresentadas e os preceitos do CPC 22, verifica-se que a empresa S.A. deve divulgar",
      {"A": "um segmento operacional", "B": "dois segmentos operacionais", "C": "três segmentos operacionais",
       "D": "quatro segmentos operacionais", "E": "cinco segmentos operacionais"},
      "D",
      "O CPC 22 exige divulgar o segmento que atinja 10% de qualquer destes parâmetros: receita, lucro ou prejuízo (comparado ao maior entre o lucro combinado dos segmentos lucrativos e o prejuízo combinado dos deficitários) ou ativos. Pela receita, só A (34%) e B (47%). Pelo resultado: A = 340.000 - 184.000 - 60.000 - 16.000 = 80.000; B = 192.400; C = 90.000 - 12.000 - 30.000 - 4.800 = 43.200; D = 80.000 - 8.000 - 10.000 - 2.400 = 59.600; E = -15.200. Lucro combinado dos lucrativos: 375.200, cujo 10% é 37.520. C e D passam no teste do resultado; E não. São quatro segmentos: A, B, C e D.",
      {"A": "Nenhum critério leva a um único segmento: A e B já superam 10% da receita.",
       "B": "Considera só o teste da receita. O CPC 22 também exige o teste do resultado, no qual C (43.200) e D (59.600) superam 10% do lucro combinado (37.520).",
       "C": "Inclui apenas um dos dois segmentos que passam no teste do resultado.",
       "D": "Correta. A e B pela receita; C e D pelo resultado (acima de 37.520); E não atinge nenhum limite.",
       "E": "O produto E tem receita de 2% e prejuízo de 15.200, abaixo de 10% de 375.200; não precisa ser divulgado separadamente."},
      "CPC 22, item 13 (limites quantitativos de 10%)"),

    q(39, GERAL_AMBOS, "Contabilidade Geral", "Provisões, contrato oneroso e ativo contingente (CPC 25)",
      "Uma empresa S.A. está preparando suas demonstrações financeiras para reporte em 31 de dezembro de 2024 e, para isso, está analisando o tratamento contábil adequado para cada uma das seguintes situações.\n\n1. Durante o ano, foi movida uma ação cível contra a empresa. O cenário A indica perda de R$ 350.000,00, com 30% de probabilidade de ocorrência; o cenário B indica perda de R$ 250.000,00, com 40% de probabilidade de ocorrência; e o cenário C indica perda de R$ 60.000,00, com 30% de probabilidade de ocorrência. A opinião do consultor jurídico da empresa é que há provável chance de perda, mas há grande variabilidade na expectativa dos desembolsos futuros, além de as diferenças entre as probabilidades de ocorrência serem pequenas.\n2. A empresa opera lucrativamente a partir de diversas fábricas e decidiu transferir uma das operações para uma nova fábrica. O arrendamento da antiga fábrica ainda possui um prazo de 5 anos. O arrendamento não pode ser cancelado, e a fábrica não pode ser sublocada. A empresa determinou que há custos inevitáveis nesse caso, pois as obrigações do contrato excedem os benefícios econômicos que se esperam ao longo do contrato. O custo para liquidar o antigo arrendamento é de R$ 950.000,00 e não está incluído na obrigação de aluguel.\n3. Está em curso um litígio para a recuperação de R$ 1.300.000,00 em impostos. Tanto os consultores jurídicos quanto os diretores acreditam que é provável que essa ação seja bem-sucedida e a empresa receba esse valor.\n\nConsiderando-se as informações apresentadas e os preceitos do CPC 25, identificou-se que há necessidade de reconhecer uma provisão na",
      {"A": "situação 1: de R$ 223.000,00 e na situação 2: de R$ 950.000,00; na situação 3: divulgar um ativo contingente.",
       "B": "situação 1: de R$ 100.000,00; na situação 2: divulgar um passivo contingente de R$ 950.000,00; na situação 3: divulgar um ativo contingente.",
       "C": "situação 1: de R$ 250.000,00 e na situação 2: de R$ 950.000,00; na situação 3: reconhecer um ativo contingente de R$ 1.300.000,00.",
       "D": "situação 1: de R$ 220.000,00; na situação 2: divulgar um passivo contingente de R$ 950.000,00; na situação 3: divulgar um ativo contingente.",
       "E": "situação 1: de R$ 220.000,00; na situação 2: divulgar um passivo contingente de R$ 950.000,00; na situação 3: reconhecer um ativo contingente."},
      "A",
      "Situação 1: perda provável, com grande dispersão e probabilidades próximas; a melhor estimativa pondera os cenários: 0,3 x 350.000 + 0,4 x 250.000 + 0,3 x 60.000 = 223.000. Situação 2: contrato oneroso gera provisão pelos custos inevitáveis, 950.000. Situação 3: ativo contingente não se reconhece; quando a entrada é provável, apenas se divulga.",
      {"A": "Correta. Provisão de 223.000 (valor ponderado), provisão de 950.000 (contrato oneroso) e divulgação do ativo contingente provável.",
       "B": "100.000 é só a parcela do cenário B (0,4 x 250.000); e o contrato oneroso exige provisão, não mera divulgação de passivo contingente.",
       "C": "250.000 é o resultado isolado mais provável, que ignora a grande dispersão descrita; e ativo contingente não se reconhece no balanço.",
       "D": "220.000 não corresponde à ponderação dos cenários (223.000); e o contrato oneroso deve ser provisionado.",
       "E": "Além dos erros da D, reconhece ativo contingente, o que o CPC 25 proíbe enquanto a entrada não for praticamente certa."},
      "CPC 25, itens 31 a 35 (ativo contingente), 36 a 40 (melhor estimativa) e 66 a 69 (contrato oneroso)"),

    q(40, GERAL_AMBOS, "Contabilidade Geral", "Valor justo: maior e melhor uso de ativo não financeiro (CPC 46)",
      "Uma empresa S.A. adquire um terreno em uma combinação de negócios, que atualmente é usado para fins industriais, como um local para uma fábrica. Terrenos próximos foram recentemente desenvolvidos para uso residencial, como locais para edifícios de apartamentos de grande altura. A empresa S.A. avalia que o terreno atualmente usado como local para a fábrica poderia ser desenvolvido para uso residencial. Para poder decidir, observou as seguintes condições:\n\na. Valor do terreno como uso industrial\nValor atual do terreno para fins industriais: R$ 1.500.000,00\nValor dos ativos (fábrica e outros ativos): R$ 3.000.000,00\nb. Valor do terreno como uso residencial\nValor do terreno como um local vazio para uso residencial: R$ 3.200.000,00\nCustos de demolição da fábrica: R$ 400.000,00\nOutros custos para converter o terreno (incluindo incertezas sobre a conversão): R$ 300.000,00\n\nConsiderando-se as informações apresentadas e os preceitos do CPC 46, o uso do terreno terá melhor utilização de maneira",
      {"A": "industrial, com um valor total de R$ 1.500.000,00", "B": "industrial, com um valor total de R$ 3.000.000,00",
       "C": "industrial, com um valor total de R$ 4.500.000,00", "D": "residencial, com um valor total de R$ 2.500.000,00",
       "E": "residencial, com um valor total de R$ 3.200.000,00"},
      "C",
      "O valor justo de um ativo não financeiro considera seu maior e melhor uso, que pode ser em conjunto com outros ativos. Uso industrial: terreno (1.500.000) com a fábrica e demais ativos (3.000.000) = 4.500.000. Uso residencial: 3.200.000 - 400.000 (demolição) - 300.000 (conversão) = 2.500.000. O uso atual, industrial, é o de maior valor.",
      {"A": "Considera só o terreno, sem os ativos com que ele é usado; o maior e melhor uso avalia o grupo de ativos.",
       "B": "Considera só a fábrica e os outros ativos, sem o terreno.",
       "C": "Correta. Uso industrial em conjunto com os demais ativos: 1.500.000 + 3.000.000 = 4.500.000, acima dos 2.500.000 do uso residencial.",
       "D": "2.500.000 é o valor líquido do uso residencial, inferior ao do uso industrial.",
       "E": "3.200.000 ignora os custos de demolição e de conversão, que reduzem o valor do uso residencial."},
      "CPC 46, itens 27 a 31 (maior e melhor uso de ativo não financeiro)"),

    q(41, GERAL_AMBOS, "Contabilidade Geral - Impairment", "Reversão de perda por redução ao valor recuperável (CPC 01)",
      "Em 31 de dezembro de 2019, uma empresa S.A. testa um ativo imobilizado ao seu valor recuperável. O ativo está contabilizado pelo custo histórico, sendo seu valor contábil de R$ 150.000,00 e tendo a vida útil remanescente estimada em 10 anos. O valor recuperável da máquina foi determinado com base no cálculo do valor em uso (considerado valor recuperável), no total de R$ 116.000,00. Entre os anos de 2020 e 2022, não ocorreu nenhum evento que exigisse que o valor recuperável do ativo fosse reestimado, e nenhuma perda ou reversão por impairment foi reconhecida. Em 30 de dezembro de 2023, foram capitalizados R$ 25.000,00 para melhorar o desempenho do ativo, considerados como benfeitorias. Em 31 de dezembro de 2023, a empresa avaliou que a perda por desvalorização reconhecida em período anterior não mais existia e que o valor recuperável do ativo era de R$ 118.000,00.\n\nConsiderando-se as informações apresentadas, verifica-se que o valor da reversão da redução ao valor recuperável em 31 de dezembro de 2023, em reais, é de",
      {"A": "4.600", "B": "20.400", "C": "23.400", "D": "45.400", "E": "115.000"},
      "B",
      "Após a perda de 2019, o ativo fica em 116.000, depreciado em 10 anos (11.600 por ano). Em 31/12/2023, após 4 anos: 116.000 - 46.400 = 69.600, mais a benfeitoria de 25.000 = 94.600. A reversão tem teto: o valor contábil que existiria sem a perda, isto é, 150.000 - 4 x 15.000 = 90.000, mais 25.000 = 115.000. Como o recuperável (118.000) supera o teto, a reversão é 115.000 - 94.600 = 20.400.",
      {"A": "94.600 - 90.000: esquece de somar a benfeitoria ao teto da reversão.",
       "B": "Correta. Teto de 115.000 (sem a perda, com a benfeitoria) menos o valor contábil de 94.600.",
       "C": "118.000 - 94.600: ignora o teto da reversão, que não pode superar o valor contábil que existiria sem a perda.",
       "D": "115.000 - 69.600: soma a benfeitoria ao teto, mas esquece de somá-la ao valor contábil atual.",
       "E": "115.000 é o teto (valor contábil sem a perda), não o valor da reversão."},
      "CPC 01, itens 114 a 117 (reversão limitada ao valor contábil que existiria sem a perda)"),

    q(42, GERAL_AMBOS, "Contabilidade Geral", "Análise das demonstrações: liquidez, giro, margem e rentabilidade do ativo",
      "Duas empresas S.A. de ramos diferentes (energia e varejo) apresentaram as seguintes informações, em reais, em 31/12/X4.\n\nBalanço Patrimonial em 31/12/X4 (Energia; Varejo)\nTotal do Ativo: 12.100.000; 6.200.000\nAtivo Circulante: 100.000; 200.000\nAtivo Não Circulante: 12.000.000; 6.000.000\nImobilizado: 10.000.000; 5.000.000\nIntangível: 2.000.000; 1.000.000\nPassivo Circulante: 100.000; 500.000\nFornecedores: 100.000; 500.000\nPassivo Não Circulante: 9.000.000; 4.000.000\nFornecedores: 1.000.000; 0\nEmpréstimos: 8.000.000; 4.000.000\nPatrimônio Líquido (PL): 3.000.000; 1.700.000\nTotal do Passivo e PL: 12.100.000; 6.200.000\n\nDemonstração do Resultado do Exercício (20X4) (Energia; Varejo)\nReceitas: 6.050.000; 31.000.000\nCustos: 3.000.000; 27.000.000\nLucro Bruto: 3.050.000; 4.000.000\nDespesas Operacionais: 1.000.000; 2.500.000\nReceitas Financeiras: 100.000; 250.000\nDespesas Financeiras: 200.000; 700.000\nImpostos: 135.000; 120.000\nLucro Líquido: 1.815.000; 930.000\n\nConsiderando-se as informações apresentadas, identificou-se que a(s):",
      {"A": "empresa de energia possui um índice de liquidez corrente menor que 1.",
       "B": "empresa de varejo possui um giro do ativo de 5 e uma margem de 30%.",
       "C": "empresa de energia apresenta um giro de 0,5 e uma margem de 3%.",
       "D": "empresas possuem o mesmo índice de liquidez corrente 1.",
       "E": "empresas possuem o mesmo índice de rentabilidade do ativo de 15%."},
      "E",
      "Rentabilidade do ativo (lucro líquido / ativo total): energia 1.815.000 / 12.100.000 = 15%; varejo 930.000 / 6.200.000 = 15%. As duas chegam ao mesmo retorno por caminhos opostos: energia com giro baixo (0,5) e margem alta (30%); varejo com giro alto (5) e margem baixa (3%). Retorno do ativo = giro x margem.",
      {"A": "Liquidez corrente da energia: 100.000 / 100.000 = 1, não menor que 1.",
       "B": "O giro do varejo é 5 (31.000.000 / 6.200.000), mas a margem é 3% (930.000 / 31.000.000), não 30%.",
       "C": "O giro da energia é 0,5 (6.050.000 / 12.100.000), mas a margem é 30% (1.815.000 / 6.050.000), não 3%. A alternativa troca as margens das empresas.",
       "D": "A liquidez corrente do varejo é 200.000 / 500.000 = 0,4; só a da energia é 1.",
       "E": "Correta. 1.815.000 / 12.100.000 = 930.000 / 6.200.000 = 15%."},
      "Análise das demonstrações contábeis: liquidez corrente, giro do ativo, margem líquida e retorno sobre o ativo (análise Du Pont)"),

    q(43, GERAL_AUDITOR, "Contabilidade Avançada", "Consolidação: intangível e ativo total consolidados",
      "Duas empresas S.A. apresentaram as seguintes informações constantes na Tabela a seguir, em 31/12/X4. A empresa E1 detém 100% das ações de E2.\n\nBalanço Patrimonial (em reais) (E1; E2)\nAtivo Circulante\nCaixa: 600.000; 300.000\nContas a Receber - E2: 500.000; 0\nContas a Receber - E1: 0; 300.000\nEstoques: 600.000; 400.000\nAtivo Não Circulante\nInvestimentos - E2: 2.100.000; 0\nImobilizado: 800.000; 600.000\nIntangível: 200.000; 500.000\nTotal do Ativo: 4.800.000; 2.100.000\nPassivo Circulante\nFornecedores: 1.600.000; 50.000\nContas a Pagar - E2: 300.000; 0\nContas a Pagar - E1: 0; 500.000\nProvisões: 1.300.000; 350.000\nPatrimônio Líquido (PL): 1.600.000; 1.200.000\nCapital Social: 1.000.000; 800.000\nReservas de Lucros: 600.000; 400.000\nTotal do Passivo e PL: 4.800.000; 2.100.000\n\nNa data de aquisição do controle (01/01/X4) de E2, a empresa E1 pagou R$ 1.900.000,00, que compreendeu R$ 200.000,00 de Goodwill, R$ 100.000,00 de mais-valia do ativo imobilizado, R$ 500.000,00 de mais-valia dos estoques, R$ 200.000,00 referentes à carteira de clientes e R$ 100.000,00 decorrentes de uma provisão identificada e não reconhecida pela E2 S.A. Em 31/12/X4, E1 apropriou, pelo método de equivalência patrimonial, R$ 200.000,00. Não há estoques entre empresas.\n\nConsiderando-se as informações apresentadas, os valores do Ativo Intangível Consolidado e do Ativo Total Consolidado, ambos de E1 S.A., em 31/12/X4 são, respectivamente, em reais, de",
      {"A": "700.000 e 4.000.000", "B": "700.000 e 4.600.000", "C": "1.100.000 e 4.600.000",
       "D": "1.100.000 e 5.000.000", "E": "1.500.000 e 5.100.000"},
      "D",
      "Intangível consolidado: 200.000 (E1) + 500.000 (E2) + 200.000 (goodwill) + 200.000 (carteira de clientes) = 1.100.000. Ativo total: 4.800.000 + 2.100.000 = 6.900.000; elimina-se o investimento em E2 (2.100.000) e os saldos entre as empresas (500.000 e 300.000), chegando a 4.000.000; somam-se as mais-valias e o goodwill que estavam dentro do investimento: imobilizado 100.000, estoques 500.000, carteira 200.000 e goodwill 200.000, total 5.000.000. A provisão de 100.000 é passivo e não altera o ativo.",
      {"A": "Soma os balanços e faz as eliminações, mas esquece de reconhecer o goodwill e as mais-valias que compunham o investimento.",
       "B": "O intangível consolidado precisa incluir o goodwill e a carteira de clientes (1.100.000), e o total correto é 5.000.000.",
       "C": "O intangível está certo, mas o ativo total omite parte das mais-valias (o total correto é 5.000.000).",
       "D": "Correta. Intangível de 1.100.000 e ativo total de 5.000.000, após eliminar investimento e saldos entre as empresas e reconhecer mais-valias e goodwill.",
       "E": "Superestima o intangível e o ativo total; os valores corretos são 1.100.000 e 5.000.000."},
      "CPC 36 (eliminações na consolidação) e CPC 15 (goodwill e mais-valias na combinação de negócios)"),

    q(45, GERAL_AUDITOR, "Contabilidade Avançada", "Instrumentos financeiros: teste de somente principal e juros (CPC 48)",
      "Analise as transações a seguir:\n\nI - Um empréstimo de R$ 200 mil a uma empresa S.A. pelo prazo de 2 anos, em que o contrato não pode ser pago antecipadamente, e os juros de 20% a.a. serão pagos anualmente.\nII - Um empréstimo de 10 anos, com pagamentos anuais de 14% a.a., fixos, mais adicional para cobertura de risco de crédito, ajustado anualmente.\nIII - Um empréstimo perpétuo, com pagamentos de juros trimestrais e opção de exigir o pagamento antecipadamente se o devedor sofrer mudanças que deteriorem sua classificação de risco de crédito a um determinado nível.\nIV - Um título conversível em número fixo de instrumentos patrimoniais do emissor deve ser avaliado pelo detentor na sua totalidade, sem o desmembramento do derivativo embutido no contrato.\nV - Um empréstimo a juros fixos, pagáveis em 36 meses, no qual o tomador tem a opção de prorrogação por mais 24 meses, podendo optar por continuar pagando juros fixos ou um percentual da taxa de juros básica.\n\nConsiderando-se as informações apresentadas e os preceitos do CPC 48, as transações que seriam aprovadas no teste de somente pagamentos de principal e de juros são:",
      {"A": "I e II, apenas.", "B": "I, II e III, apenas.", "C": "I, II e V, apenas.",
       "D": "I, II, III e V, apenas.", "E": "I, II, III, IV e V."},
      "D",
      "Passam no teste os contratos cujos fluxos são só principal e juros, entendidos como remuneração pelo valor do dinheiro no tempo, pelo risco de crédito e por outros riscos e custos de um empréstimo básico. I, II, III e V se enquadram. IV não: o retorno do título conversível em número fixo de ações depende do valor patrimonial do emissor.",
      {"A": "Deixa de fora III e V, que também passam: o direito de exigir pagamento antecipado diante da piora do crédito protege o credor, e a prorrogação mantém fluxos de principal e juros.",
       "B": "Deixa de fora V: a opção de prorrogação com juros fixos ou atrelados à taxa básica mantém fluxos de somente principal e juros.",
       "C": "Deixa de fora III: a falta de vencimento não impede o teste, e a cláusula ligada à deterioração do crédito é compatível com um empréstimo básico.",
       "D": "Correta. I, II, III e V têm fluxos de somente principal e juros; IV falha porque o retorno se vincula ao valor das ações do emissor.",
       "E": "Inclui IV. É verdade que o ativo financeiro híbrido é avaliado inteiro, sem separar o derivativo embutido, mas justamente por isso o contrato todo falha no teste, já que a conversão em ações não é pagamento de principal e juros."},
      "CPC 48, item 4.1.2(b) e itens B4.1.7 a B4.1.14 (características contratuais dos fluxos de caixa)"),

    q(46, GERAL_AMBOS, "Contabilidade Geral", "Arrendamento no arrendatário (CPC 06 R2): taxa de desconto",
      "Em 1º de janeiro de 2024, uma empresa S.A. contratou um arrendamento de equipamentos por 5 anos, customizado especialmente para ela, concordando em fazer um pagamento de R$ 120.987,00 no início de cada ano, a partir de 1º de janeiro de 2024. O equipamento deverá ser capitalizado em R$ 550.000,00. A taxa incremental de financiamento é de 6%, e a taxa implícita no arrendamento é de 5%, que é conhecida pela empresa S.A. A titularidade do equipamento será transferida para a empresa S.A. no final do contrato, sendo que ela possui a opção de comprar o ativo a um preço mais baixo do que o valor justo. O ativo possui vida útil estimada de 5 anos e não possui valor residual.\n\nConsiderando-se as informações apresentadas e os preceitos do CPC 06 (R2), constata-se que o(s)",
      {"A": "ativo deve ser contabilizado como arrendamento operacional, dada a característica de o ativo ser de natureza customizada para a empresa.",
       "B": "ativo deve ser contabilizado como arrendamento operacional, dada a característica de o prazo do arrendamento ser equivalente à vida econômica do ativo.",
       "C": "ativo deve ser reclassificado, para fins contábeis, caso as estimativas da vida econômica ou do valor residual do ativo subjacente se alterem.",
       "D": "ativo deve ser contabilizado como arrendamento financeiro, visto que o arrendamento não transfere substancialmente durante o termo do contrato todos os riscos e benefícios inerentes ao ativo.",
       "E": "pagamentos do arrendamento devem ser descontados, utilizando-se a taxa de juros implícita de 5%, visto que essa taxa pode ser determinada."},
      "E",
      "No CPC 06 (R2), o arrendatário não classifica o arrendamento em operacional ou financeiro: reconhece o direito de uso e o passivo. O passivo é medido pelo valor presente dos pagamentos, descontados pela taxa implícita quando ela pode ser determinada; só na falta dela usa-se a taxa incremental. Aqui a taxa implícita (5%) é conhecida.",
      {"A": "O arrendatário não faz essa classificação; e ativo customizado, com transferência de propriedade, seria indicador de arrendamento financeiro para o arrendador, não de operacional.",
       "B": "Prazo equivalente à vida econômica indica transferência dos riscos e benefícios (financeiro, na ótica do arrendador), não operacional.",
       "C": "Mudança de estimativa de vida econômica ou de valor residual não provoca reclassificação do arrendamento.",
       "D": "A justificativa contradiz a conclusão: não transferir os riscos e benefícios define o operacional, e não o financeiro.",
       "E": "Correta. A taxa implícita de 5% é determinável e deve ser usada para descontar os pagamentos."},
      "CPC 06 (R2), item 26 (taxa de desconto do arrendatário) e itens 61 a 66 (classificação, aplicável ao arrendador)"),

    q(50, GERAL_AUDITOR, "Legislação Tributária Federal", "IRPJ: alíquota e adicional",
      "São contribuintes e, portanto, estão sujeitas ao pagamento do Imposto de Renda das Pessoas Jurídicas (IRPJ) as pessoas jurídicas domiciliadas no Brasil.\n\nNesse contexto, a taxa da alíquota do IRPJ a ser pago por essas pessoas é de",
      {"A": "10%, com base no lucro real, presumido e arbitrado, assim como um adicional de 15% sobre a parcela do lucro que exceder R$ 20.000,00 por mês.",
       "B": "12%, com base no lucro real e arbitrado, assim como um adicional de 15% com base no lucro presumido e sobre a parcela do lucro que exceder R$ 20.000,00 por mês.",
       "C": "15%, com base no lucro real, presumido e arbitrado, assim como um adicional de 6% sobre a parcela do lucro que exceder R$ 20.000,00 por mês.",
       "D": "15 %, com base no lucro real e presumido, assim como um adicional de 12% com base no lucro arbitrado e sobre a parcela do lucro que exceder R$ 20.000,00 por mês.",
       "E": "15%, com base no lucro real, presumido e arbitrado, assim como um adicional de 10% sobre a parcela do lucro que exceder R$ 20.000,00 por mês."},
      "E",
      "O IRPJ tem alíquota de 15% sobre o lucro real, presumido ou arbitrado, mais adicional de 10% sobre a parcela do lucro que exceder R$ 20.000,00 multiplicado pelo número de meses do período de apuração.",
      {"A": "Inverte os percentuais: a alíquota é 15% e o adicional, 10%.",
       "B": "A alíquota é a mesma (15%) nas três formas de tributação, e o adicional é 10%, não 15%.",
       "C": "O adicional é de 10%, não de 6%.",
       "D": "Não há alíquota diferente para o lucro arbitrado; a alíquota de 15% e o adicional de 10% valem para as três formas.",
       "E": "Correta. 15% mais adicional de 10% sobre o que exceder R$ 20.000,00 por mês."},
      "Lei nº 9.249/1995, art. 3º, caput e § 1º"),

    q(51, GERAL_AUDITOR, "Contabilidade de Custos - Métodos", "Custeio por absorção e rateio dos custos indiretos",
      "Existe um método de custeio que consiste na apropriação de todos os custos de produção aos produtos e/ou serviços produzidos, sendo que a alocação dos custos indiretos é efetuada por meio do cálculo do(a)",
      {"A": "custo padrão estimado", "B": "consumo de recursos", "C": "rateio de custos", "D": "despesa fixa",
       "E": "margem de contribuição"},
      "C",
      "O método descrito é o custeio por absorção: todos os custos de produção, diretos e indiretos, fixos e variáveis, vão para os produtos. Os custos diretos são apropriados diretamente; os indiretos, por rateio, segundo critérios de distribuição.",
      {"A": "Custo padrão é um custo predeterminado, usado para controle e comparação com o custo real; não é o mecanismo de alocação dos indiretos no absorção.",
       "B": "Alocar custos pelo consumo de recursos pelas atividades caracteriza o custeio baseado em atividades (ABC).",
       "C": "Correta. No custeio por absorção, os custos indiretos chegam aos produtos por rateio.",
       "D": "Despesa fixa não é custo de produção e não é apropriada aos produtos no custeio por absorção.",
       "E": "Margem de contribuição é o conceito central do custeio variável, que não apropria custos fixos aos produtos."},
      "Custeio por absorção (base da contabilidade societária e fiscal); comparação com custeio variável e ABC"),

    q(52, GERAL_AUDITOR, "Contabilidade de Custos", "Análise custo-volume-lucro: ponto de equilíbrio",
      "O tomador de decisão por meio da análise de Custo-Volume-Lucro pode examinar várias alternativas de resultados que afetam o lucro operacional.\n\nNesse contexto, o ponto de equilíbrio se traduz no nível de atividade em que as",
      {"A": "receitas totais são maiores que os custos totais.", "B": "receitas totais são menores que os custos totais.",
       "C": "receitas totais e os custos totais são iguais.",
       "D": "receitas e os custos devem estar segregados em diretos e indiretos.",
       "E": "receitas e os custos devem estar segregados em fixos e variáveis."},
      "C",
      "Ponto de equilíbrio é o nível de atividade em que receitas totais igualam custos e despesas totais, com lucro operacional zero.",
      {"A": "Receitas acima dos custos indicam lucro, situação posterior ao ponto de equilíbrio.",
       "B": "Receitas abaixo dos custos indicam prejuízo, situação anterior ao ponto de equilíbrio.",
       "C": "Correta. No ponto de equilíbrio, receitas totais = custos totais, e o lucro é zero.",
       "D": "A separação em diretos e indiretos serve à apropriação aos produtos, não define o ponto de equilíbrio.",
       "E": "A separação em fixos e variáveis é necessária para calcular o ponto de equilíbrio, mas não é a definição dele."},
      "Análise custo-volume-lucro: ponto de equilíbrio contábil"),

    q(53, GERAL_AUDITOR, "Legislação Tributária Federal", "Obrigações acessórias: Escrituração Contábil Fiscal (ECF)",
      "Há um documento que substituiu a Declaração de Informações Econômico-Fiscais da Pessoa Jurídica a partir do ano-calendário 2014, sendo de preenchimento obrigatório para todas as pessoas jurídicas, inclusive as imunes e as isentas.\n\nTal documento é a(o)",
      {"A": "Declaração de Débitos e Créditos Tributários Federais (DCTF)", "B": "Escrituração Contábil Digital (ECD)",
       "C": "Escrituração Fiscal Digital (EFD)", "D": "Escrituração Contábil Fiscal (ECF)",
       "E": "Livro de Apuração do Lucro Real (Lalur)"},
      "D",
      "A Escrituração Contábil Fiscal (ECF), instituída no Sped, substituiu a DIPJ a partir do ano-calendário 2014 e é obrigatória para todas as pessoas jurídicas, inclusive imunes e isentas, com as exceções previstas na norma da Receita Federal.",
      {"A": "A DCTF declara débitos e créditos de tributos federais apurados; não substituiu a DIPJ.",
       "B": "A ECD é a escrituração contábil digital (livros Diário e Razão no Sped), não a declaração econômico-fiscal.",
       "C": "A EFD reúne a escrituração fiscal de tributos como ICMS, IPI e contribuições; não substituiu a DIPJ.",
       "D": "Correta. A ECF substituiu a DIPJ a partir do ano-calendário 2014.",
       "E": "O Lalur foi incorporado à ECF em formato digital; não é o documento que substituiu a DIPJ."},
      "Instrução Normativa RFB nº 1.422/2013 (ECF) e normas posteriores da Receita Federal"),

    q(57, GERAL_AUDITOR, "Legislação Tributária Federal", "CSLL no lucro presumido: alíquota",
      "Uma pessoa jurídica apurou seu IRPJ pelo lucro presumido.\n\nSendo assim, a Contribuição Social sobre o Lucro Líquido (CSLL) é apurada sobre a base de cálculo, aplicando-se a alíquota de",
      {"A": "8%", "B": "9%", "C": "10%", "D": "12%", "E": "15%"},
      "B",
      "A alíquota geral da CSLL é de 9%. No lucro presumido, ela incide sobre uma base presumida, obtida pela aplicação de um percentual à receita bruta; não se confundem o percentual de presunção da base e a alíquota.",
      {"A": "8% é o percentual de presunção da base do IRPJ para atividades comerciais e industriais, não a alíquota da CSLL.",
       "B": "Correta. A alíquota geral da CSLL é de 9%.",
       "C": "10% é o adicional do IRPJ sobre a parcela do lucro acima de R$ 20.000,00 por mês.",
       "D": "12% é o percentual de presunção da base da CSLL para atividades comerciais e industriais, não a alíquota.",
       "E": "15% é a alíquota básica do IRPJ (e a da CSLL de certas instituições financeiras), não a geral da CSLL."},
      "Lei nº 7.689/1988, art. 3º (alíquotas da CSLL); Lei nº 9.249/1995, arts. 15 e 20 (bases presumidas)"),

    q(60, GERAL_AMBOS, "Contabilidade Geral", "Passivo contingente: obrigação sem mensuração confiável (CPC 25)",
      "De acordo com a Resolução CMN nº 3.823, conforme COSIF, de 16 de dezembro de 2009, as instituições financeiras e as demais instituições autorizadas a funcionar pelo Banco Central do Brasil devem observar o Pronunciamento Técnico CPC 25, emitido pelo Comitê de Pronunciamentos Contábeis (CPC), no reconhecimento, na mensuração e divulgação de provisões, nas contingências passivas e contingências ativas.\n\nConsiderando-se um processo judicial contra uma instituição financeira, que foi julgado como uma obrigação presente com provável desembolso, mas com valor não mensurado com confiabilidade, essa informação nas demonstrações financeiras dessa instituição deve ser apresentada como",
      {"A": "Ativo contingente", "B": "Contas a pagar", "C": "Passivo contingente",
       "D": "Passivo derivado de apropriação por competência", "E": "Provisão"},
      "C",
      "A provisão exige três condições: obrigação presente, saída de recursos provável e estimativa confiável do valor. Sem mensuração confiável, a provisão não é reconhecida, e a obrigação é divulgada como passivo contingente.",
      {"A": "Ativo contingente é possível entrada de recursos; o processo é contra a instituição, logo gera saída.",
       "B": "Contas a pagar são passivos de valor e prazo certos, o que não é o caso.",
       "C": "Correta. Obrigação presente cujo valor não pode ser mensurado com confiabilidade é passivo contingente, apenas divulgado.",
       "D": "Passivo por competência (apropriação) também pressupõe valor mensurável com confiabilidade.",
       "E": "A provisão exige estimativa confiável do valor, condição que falta no caso."},
      "CPC 25, itens 10 (definição de passivo contingente), 14 (condições da provisão) e 26 (falta de estimativa confiável)"),

    q(63, GERAL_AUDITOR, "Contabilidade Geral", "Indicadores de criação de valor: EVA",
      "A supremacia de empresas em ambientes competitivos deve-se ao fato de descobrirem suas ineficiências antes de seus rivais de mercado, o que é difícil, mas pode resultar em um diferencial competitivo. Para criar valor aos acionistas, devem ser adotadas diferentes e novas estratégias financeiras, com o intuito de agregar riqueza a seus proprietários.\n\nA ferramenta que sinaliza a capacidade de a empresa arcar com todas as suas despesas, de remunerar o capital próprio e de gerar resultados positivos é a seguinte:",
      {"A": "Economic Value Aded (EVA)", "B": "Grau de alavancagem financeira (GAF)",
       "C": "Earning Before Interest, Taxes, Depreciation and Amortization (EBITDA)",
       "D": "Earning Before Interest and Taxes (EBIT)", "E": "Market Value Added (MVA)"},
      "A",
      "O EVA (valor econômico agregado; a grafia \"Aded\" está assim no caderno oficial) é o lucro operacional após os tributos menos o custo de todo o capital empregado, inclusive o próprio. EVA positivo indica que a empresa cobriu todas as despesas, remunerou o capital dos acionistas e ainda gerou valor.",
      {"A": "Correta. O EVA desconta do resultado o custo do capital próprio; positivo, indica criação de valor.",
       "B": "O GAF mede o efeito do endividamento sobre o retorno do acionista, não a remuneração do capital próprio.",
       "C": "O EBITDA aproxima a geração operacional de caixa, antes de juros, tributos, depreciação e amortização; não considera o custo do capital.",
       "D": "O EBIT é o lucro operacional antes de juros e tributos; também não desconta o custo do capital próprio.",
       "E": "O MVA é a diferença entre o valor de mercado e o capital investido, visão de mercado acumulada, e não a medida do período descrita."},
      "Gestão baseada em valor: EVA = lucro operacional após tributos - custo de oportunidade do capital total"),

    q(65, GERAL_AUDITOR, "Auditoria Fiscal - Planejamento", "Planejamento da auditoria inicial (NBC TA 300)",
      "Segundo consta na NBC TA 300 (R1) - Planejamento da auditoria de demonstrações contábeis, a finalidade e o objetivo do planejamento da auditoria não mudam, caso a auditoria seja inicial ou em trabalho recorrente. Entretanto, no caso de auditoria inicial, o auditor pode ter a necessidade de estender as atividades de planejamento por falta da experiência anterior, que é normalmente utilizada durante o planejamento dos trabalhos.\n\nNesse sentido, como tema adicional na definição da estratégia global e do plano de uma auditoria inicial, considera-se",
      {"A": "a estrutura de relatório financeiro sobre o qual a informação financeira a ser auditada foi elaborada, inclusive a eventual necessidade de conciliação com outra estrutura de relatório financeiro.",
       "B": "a natureza dos segmentos de negócio, inclusive a necessidade de conhecimento especializado.",
       "C": "o efeito da tecnologia da informação nos procedimentos de auditoria, inclusive a disponibilidade de dados e a previsão de uso de técnicas de auditoria assistidas por computador.",
       "D": "a manutenção de contato com o auditor antecessor, para, por exemplo, conduzir a revisão de seus papéis de trabalho, exceto se houver proibição para tal por lei ou norma.",
       "E": "a moeda de apresentação das demonstrações contábeis a ser utilizada, inclusive eventual necessidade de conversão monetária da informação auditada."},
      "D",
      "Na auditoria inicial, falta ao auditor a experiência de trabalhos anteriores; por isso a norma lista temas adicionais, como os entendimentos com o auditor antecessor, inclusive para revisar seus papéis de trabalho, salvo proibição legal ou normativa. As demais alternativas são temas da estratégia global de qualquer auditoria, inicial ou recorrente.",
      {"A": "A estrutura de relatório financeiro é característica do trabalho considerada em toda auditoria, não tema adicional da inicial.",
       "B": "A natureza dos segmentos e a necessidade de especialistas são consideradas em toda auditoria.",
       "C": "O efeito da TI e o uso de técnicas assistidas por computador entram na estratégia de qualquer auditoria.",
       "D": "Correta. O contato com o auditor antecessor é o tema adicional típico da auditoria inicial.",
       "E": "A moeda de apresentação e a eventual conversão são características do trabalho em qualquer auditoria."},
      "NBC TA 300 (R1): considerações adicionais em trabalhos iniciais de auditoria e apêndice sobre a estratégia global"),

    q(66, GERAL_AUDITOR, "Auditoria Fiscal", "Responsabilidades do auditor independente (NBC TA 700)",
      "A NBC TA 700, de 17 junho de 2016, dentre outros aspectos, trata da responsabilidade do auditor independente frente às demonstrações contábeis.\n\nNesse sentido, considerando-se uma instituição financeira, a auditoria independente, dentre outras responsabilidades, deve",
      {"A": "elaborar as Notas Explicativas.", "B": "elaborar a Demonstração do Resultado.",
       "C": "planejar e executar procedimentos que respondam aos riscos das demonstrações contábeis.",
       "D": "supervisionar o processo de apresentação das Notas Explicativas.",
       "E": "supervisionar o processo de apresentação da Demonstração do Resultado."},
      "C",
      "Elaborar as demonstrações contábeis, inclusive as notas explicativas, é responsabilidade da administração; supervisionar o processo de elaboração cabe aos responsáveis pela governança. Ao auditor cabe identificar e avaliar os riscos de distorção relevante e planejar e executar procedimentos que respondam a esses riscos, para fundamentar sua opinião.",
      {"A": "Elaborar as notas explicativas é responsabilidade da administração da entidade, não do auditor.",
       "B": "Elaborar a Demonstração do Resultado também cabe à administração.",
       "C": "Correta. O auditor planeja e executa procedimentos em resposta aos riscos de distorção relevante.",
       "D": "Supervisionar o processo de elaboração das demonstrações é papel dos responsáveis pela governança.",
       "E": "Mesma razão da D: a supervisão do processo de apresentação é da governança, não do auditor."},
      "NBC TA 700 (descrição das responsabilidades da administração, da governança e do auditor no relatório)"),

    q(67, GERAL_AUDITOR, "Auditoria Fiscal", "Principais assuntos de auditoria (NBC TA 701)",
      "A NBC TA 701 trata da responsabilidade do auditor em comunicar os principais assuntos de auditoria em seu relatório sobre as demonstrações contábeis.\n\nA comunicação dos principais assuntos de auditoria visa",
      {"A": "tornar o relatório de auditoria mais informativo, auxiliando o entendimento dos assuntos que, segundo o julgamento profissional do auditor, foram os de maior importância.",
       "B": "substituir a emissão de opinião modificada por parte do auditor.",
       "C": "substituir a emissão de opinião não modificada por parte do auditor.",
       "D": "substituir a apresentação de relatório sobre a capacidade de continuidade operacional da entidade.",
       "E": "apresentar uma opinião separada sobre os assuntos tomados individualmente."},
      "A",
      "Os principais assuntos de auditoria aumentam o valor informativo do relatório, mostrando o que, no julgamento do auditor, foi mais importante na auditoria do período. A comunicação não substitui opinião modificada, nem o relato sobre continuidade operacional, e não é opinião separada sobre cada assunto.",
      {"A": "Correta. A finalidade é tornar o relatório mais informativo sobre os assuntos de maior importância.",
       "B": "A comunicação dos principais assuntos não substitui a opinião modificada quando ela é exigida.",
       "C": "Também não substitui a opinião; é seção adicional do relatório.",
       "D": "Não substitui o relato sobre incerteza relevante de continuidade operacional, tratado na NBC TA 570.",
       "E": "O auditor não emite opinião separada sobre esses assuntos; eles são tratados no contexto da auditoria como um todo."},
      "NBC TA 701, itens 2 a 4 (finalidade e limites da comunicação dos principais assuntos de auditoria)"),

    q(68, GERAL_AUDITOR, "Contabilidade Pública", "Relatório de gestão na forma de relato integrado (TCU)",
      "A partir do exercício de 2018, o Tribunal de Contas da União estabeleceu a elaboração do Relatório de Gestão na forma de Relatório Integrado, com base na Estrutura Internacional de Relato Integrado, da Value Reporting Foundation.\n\nO Relatório Integrado difere dos demais relatórios corporativos por permitir a verificação do valor",
      {"A": "socioambiental da organização, de forma extensa, a partir das informações de capital e de futuro estratégico da organização.",
       "B": "econômico da organização, de forma concisa, a partir da comunicação direta sobre os requisitos ambientais e indireta sobre os financeiros.",
       "C": "público da organização, de forma extensa, a partir das informações financeiras da organização e das atitudinais de seus membros.",
       "D": "público da organização, de forma concisa, a partir das informações de diferentes áreas da organização.",
       "E": "público da organização, de forma concisa, a partir de números e métricas sobre as finanças da organização."},
      "D",
      "O relato integrado é uma comunicação concisa sobre como a estratégia, a governança, o desempenho e as perspectivas levam à geração de valor. No setor público, o valor gerado é o valor público, e o relatório integra informações de diferentes áreas da organização, financeiras e não financeiras.",
      {"A": "O relato integrado é conciso, não extenso, e no setor público trata do valor público, não apenas do socioambiental.",
       "B": "O foco no setor público é o valor público, e o relatório integra as informações, sem privilegiar umas e tratar outras de forma indireta.",
       "C": "O relato integrado é conciso, não extenso.",
       "D": "Correta. Valor público, comunicação concisa e integração de informações de diferentes áreas.",
       "E": "Limitar-se a números financeiros contraria a ideia de integrar informações financeiras e não financeiras."},
      "Estrutura Internacional para Relato Integrado; orientações do TCU para o relatório de gestão na forma de relato integrado"),

    q(70, GERAL_AUDITOR, "Contabilidade Pública", "Transações sem efetivo fluxo de caixa: encontro de contas (MCASP)",
      "Um analista de controle estava conduzindo uma ação de fiscalização em uma autarquia pública e analisando especificamente o tratamento dado pela autarquia a transações sem efetivo fluxo de caixa. O analista observou que a entidade fiscalizada registrava compensações entre dívida ativa e precatórios sob a forma de encontro de contas.\n\nEle consultou as disposições do Manual de Contabilidade Aplicada ao Setor Público (MCASP) acerca do tratamento de transações sem efetivo fluxo de caixa e verificou que",
      {"A": "as referidas transações não geram ingresso financeiro de receita e não devem ser consideradas na execução orçamentária.",
       "B": "tais transações requerem prioritariamente os registros de natureza patrimonial para fins de controle.",
       "C": "o registro em contas orçamentárias e de controle é facultativo nos casos de dação em pagamento de dívida ativa.",
       "D": "o registro por meio da compensação entre ativos e passivos pode causar distorções na apuração de resultados fiscais.",
       "E": "o encontro de contas é recomendável quando inexistir fluxo financeiro, mais especificamente de caixa."},
      "D",
      "Mesmo sem fluxo de caixa, a compensação entre dívida ativa e precatórios corresponde a uma receita (recebimento do crédito) e a uma despesa (pagamento do precatório). O MCASP orienta registrá-las na execução orçamentária; o simples encontro de contas entre ativo e passivo omite receita e despesa e distorce os resultados fiscais.",
      {"A": "Transações sem fluxo de caixa devem, sim, ser registradas na execução orçamentária, como receita e despesa.",
       "B": "Não basta o registro patrimonial: o manual exige também os registros orçamentários e de controle.",
       "C": "O registro orçamentário e de controle não é facultativo na dação em pagamento.",
       "D": "Correta. Compensar diretamente ativos e passivos esconde a receita e a despesa e distorce os resultados fiscais.",
       "E": "O manual não recomenda o encontro de contas; recomenda o registro completo da receita e da despesa."},
      "MCASP, Parte I (Procedimentos Contábeis Orçamentários): transações sem efetivo fluxo de caixa"),
]


def validar(item):
    letras = sorted(item["options"])
    assert letras == ["A", "B", "C", "D", "E"], f"{item['id']}: alternativas {letras}"
    assert item["correct"] in item["options"], f"{item['id']}: gabarito fora das alternativas"
    assert sorted(item["option_explanations"]) == letras, f"{item['id']}: justificativas incompletas"
    assert item["option_explanations"][item["correct"]].startswith("Correta"), f"{item['id']}: justificativa do gabarito"
    for letra, texto in item["option_explanations"].items():
        if letra != item["correct"]:
            assert not texto.startswith("Correta"), f"{item['id']}: alternativa {letra} marcada como correta"


def conferir_gabarito_oficial():
    """Compara o gabarito de cada questão com o gabarito final oficial lido do PDF."""
    import sys
    pasta = os.path.join(BASE, "dados", "cesgranrio_provas")
    sys.path.insert(0, pasta)
    from analise_gabaritos_cesgranrio import segmentos_bndes
    segs, _ = segmentos_bndes()
    oficial = {36 + i: r for i, r in enumerate(segs[7]["respostas"])}
    assert segs[7]["nome"].startswith("Prova 7"), segs[7]["nome"]
    for item in QUESTOES:
        n = int(item["id"].rsplit("_", 1)[1])
        assert oficial[n] == item["correct"], f"{item['id']}: gabarito {item['correct']} x oficial {oficial[n]}"


def main():
    with open(ARQ, encoding="utf-8") as f:
        banco = json.load(f)
    backup = os.path.join(BASE, f"questions.backup_{date.today():%Y%m%d}_antes_lote_b1.json")
    if not os.path.exists(backup):
        shutil.copyfile(ARQ, backup)
    for item in QUESTOES:
        validar(item)
    conferir_gabarito_oficial()
    ids = [item["id"] for item in QUESTOES]
    assert len(ids) == len(set(ids)), "ids repetidos no lote"
    restantes = [x for x in banco if not str(x.get("id", "")).startswith(PREFIXO)]
    banco_novo = restantes + QUESTOES
    with open(ARQ, "w", encoding="utf-8") as f:
        json.dump(banco_novo, f, ensure_ascii=False, indent=2)
    print(f"Lote B1 (Contabilidade, BNDES 2024): {len(QUESTOES)} questões (banco: {len(restantes)} -> {len(banco_novo)})")
    print(f"Backup: {os.path.basename(backup)}")


if __name__ == "__main__":
    main()
