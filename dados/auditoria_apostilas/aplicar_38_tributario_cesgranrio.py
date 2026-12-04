"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Direito Tributário.

1. Correções da releitura de 03/12/2026: "non olet" misturado com a ideia de que tributo não é sanção; COSIP
   atribuída ao art. 149 (é o art. 149-A); INSS como exemplo atual de capacidade tributária ativa delegada;
   enunciado contraditório no exercício 2 de decadência; "por fim" sem acento; título que atribuía as armadilhas
   à FGV e ao CEBRASPE sem fonte; dica opinativa sobre a carreira; exclamações e caixa alta em dicas.
2. Acréscimos: art. 4º do CTN (BNDES 2024, Contábeis, 54); seguro garantia e fiança na certidão; ordem de
   preferência na falência após a Lei nº 14.112/2020; LC nº 214/2025. Seções novas 12 (limitações
   constitucionais ao poder de tributar e imunidades; BNDES 2024, Direito, 44 e 58) e 13 ("Como a Cesgranrio
   cobra", 5 questões reais); seção 14 de referências, que a apostila não tinha.
Idempotente. Relatório: dados/auditoria_apostilas/38_tributario_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_38_tributario_cesgranrio.py
"""
import json
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261203_antes_tributario.json")
with open(ARQ, encoding="utf-8") as f:
    dados = json.load(f)
ap = next(a for a in dados if a["title"] == "Manual: Direito Tributário")
S = ap["sections"]

if any(s["title"].startswith("13. Como a Cesgranrio") for s in S):
    print("Apostila de Direito Tributário já atualizada para a Cesgranrio; nada a fazer.")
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


# ------------------------------------------------------------ 1. Conceito, art. 4º, COSIP
s1 = sec("1. Conceito de Tributo")
b = bul(s1, "Elementos Estruturais")
b[1] = trocar(b[1], "3. Não constitui sanção de ato ilícito (tributo é receita derivada de fato lícito; multa é penalidade por fato ilícito - Princípio do 'Non Olet' / Art. 118 do CTN);",
              "3. Não constitui sanção de ato ilícito (a hipótese de incidência descreve fato lícito; a multa é que é sanção. Isso não se confunde "
              "com o 'non olet' do art. 118: a renda obtida em atividade ilícita é tributável, porque o fato gerador, auferir renda, é lícito em si);")
b = bul(s1, "Empréstimos Compulsórios e Contribuições Especiais")
b[1] = trocar(b[1], "Contribuições de Interesse das Categorias Profissionais/Corporativas e COSIP municipal).",
              "Contribuições de Interesse das Categorias Profissionais ou Econômicas). A contribuição de iluminação pública, municipal e "
              "distrital, está no art. 149-A, que a EC 132/2023 ampliou para incluir sistemas de monitoramento para segurança e preservação de "
              "logradouros públicos.")
s1["bullets"].insert(1, [
    "Natureza Jurídica Específica (Art. 4º do CTN)",
    "A natureza jurídica específica do tributo é determinada pelo fato gerador da respectiva obrigação, sendo irrelevantes a denominação e "
    "as demais características formais adotadas pela lei e a destinação legal do produto da arrecadação. É por isso que uma 'taxa' cujo fato "
    "gerador seja típico de imposto é, na verdade, imposto. A regra vale bem para impostos, taxas e contribuições de melhoria; para "
    "empréstimos compulsórios e contribuições especiais, a destinação também conta. Cobrado na questão 54 do BNDES 2024 (Contábeis)."])

# ------------------------------------------------------------ 2. dica
s2 = sec("2. Legislação Tributária")
s2["tip"][1] = trocar(s2["tip"][1], "NUNCA admitem", "não admitem")

# ------------------------------------------------------------ 3. INSS
s3 = sec("3. Obrigação Tributária")
b = bul(s3, "Sujeito Ativo e Competência")
b[1] = trocar(b[1], "(autarquias como o INSS).",
              "(por exemplo, autarquias e conselhos de fiscalização profissional; desde a Lei nº 11.457/2007, as contribuições previdenciárias "
              "são arrecadadas pela Receita Federal, e não mais pelo INSS).")

# ------------------------------------------------------------ 6. seguro garantia e fiança
s6 = sec("6. Suspensão")
s6["tip"][1] = s6["tip"][1] + (" Essas garantias podem, porém, garantir a execução fiscal e dar direito à certidão positiva com efeitos de "
                               "negativa (art. 206), o que não equivale a suspender a exigibilidade.")

# ------------------------------------------------------------ 7. acento
s7 = sec("7. Extinção")
b = bul(s7, "As 11 Hipóteses")
b[1] = trocar(b[1], "para por fim a litígios", "para pôr fim a litígios")

# ------------------------------------------------------------ 8. falência
s8 = sec("8. Exclusão")
b = bul(s8, "Garantias e Preferência")
b[1] = b[1] + (" Antes de todos vêm os créditos extraconcursais e as importâncias passíveis de restituição (art. 186, parágrafo único, I). "
               "As multas tributárias não têm essa preferência: na Lei nº 11.101/2005, com a redação da Lei nº 14.112/2020, ficam depois dos "
               "créditos quirografários.")

# ------------------------------------------------------------ 9. LC 214/2025 e dica
s9 = sec("9. A Reforma Tributária")
s9["bullets"].append([
    "Regulamentação e Diagnóstico",
    "A Lei Complementar nº 214/2025 instituiu o IBS, a CBS e o Imposto Seletivo. O diagnóstico que motivou a reforma, cobrado na questão 64 de "
    "Economia do BNDES 2024, é o de um sistema regressivo, concentrado em tributos indiretos, com incidências cumulativas e não cumulativas "
    "misturadas nas cadeias produtivas, nos investimentos e nas exportações."])
s9["tip"] = ["ICMS e IBS Convivem na Transição",
             "Para quem presta concurso estadual, o ICMS continua sendo cobrado até 2032, com alíquotas reduzidas a partir de 2029, e convive com "
             "o IBS. Estados, Distrito Federal e Municípios fiscalizam, lançam e cobram o IBS de forma integrada, coordenados pelo Comitê "
             "Gestor (art. 156-B da Constituição)."]

# ------------------------------------------------------------ 10. exercício 2 e dica
s10 = sec("10. Aprofundamento")
b = bul(s10, "Exercício 2")
b[1] = trocar(b[1], "IPTU relativo ao exercício de 2020, lançado de ofício, mas o município só poderia ter lançado a partir de 2021 (o próprio exercício de ocorrência do fato gerador).",
              "IPTU relativo ao exercício de 2020, lançado de ofício; o lançamento poderia ter sido feito já em 2020, o exercício do fato gerador, "
              "e não foi.")
s10["tip"][1] = trocar(s10["tip"][1], "de forma aproximada!", "de forma aproximada.")

# ------------------------------------------------------------ 11. título e dica
s11 = sec("11. As 10 Grandes Armadilhas")
s11["title"] = "11. As 10 Grandes Armadilhas de Direito Tributário"
s11["tip"] = ["Síntese Final de Memorização",
              "Depósito só suspende se for integral e em dinheiro (Súmula 112 do STJ); denúncia espontânea exige pagamento antes da fiscalização "
              "e não vale para tributo declarado e não pago (Súmula 360 do STJ); quem arremata imóvel em leilão judicial não responde pelo IPTU antigo."]

# ------------------------------------------------------------ 12. Limitações constitucionais
S.append({
    "title": "12. Limitações Constitucionais ao Poder de Tributar e Imunidades",
    "content": "Os arts. 150 a 152 da Constituição limitam o poder de tributar com princípios (legalidade, anterioridade, irretroatividade, "
               "isonomia, vedação ao confisco) e imunidades. Duas das três questões reais de Direito Tributário da Cesgranrio no banco caem aqui.",
    "bullets": [
        ["Legalidade (Art. 150, I) e Exceções",
         "Só a lei institui ou aumenta tributo. Exceções quanto às alíquotas, alteráveis por ato do Executivo nos limites da lei: Imposto de "
         "Importação, Imposto de Exportação, IPI e IOF (art. 153, § 1º); CIDE-combustíveis, reduzida e restabelecida (art. 177, § 4º); "
         "ICMS monofásico sobre combustíveis, por convênio (art. 155, § 4º, IV). A Súmula Vinculante 50 diz que mudar o prazo de recolhimento "
         "não se sujeita à anterioridade."],
        ["Irretroatividade e Anterioridades (Art. 150, III)",
         "É vedado cobrar tributo sobre fatos anteriores à lei que o instituiu ou aumentou (a), no mesmo exercício financeiro da publicação "
         "da lei (b, anterioridade anual) e antes de 90 dias da publicação (c, anterioridade nonagesimal, incluída pela EC 42/2003). As duas "
         "anterioridades se somam: vale a data mais distante."],
        ["Exceções às Anterioridades (Art. 150, § 1º)",
         "Não se sujeitam a nenhuma das duas: Imposto de Importação, Imposto de Exportação, IOF, imposto extraordinário de guerra e empréstimo "
         "compulsório de guerra ou calamidade. Sujeitam-se só à nonagesimal: IPI, contribuições da seguridade social (art. 195, § 6º) e o "
         "restabelecimento de alíquotas da CIDE-combustíveis e do ICMS monofásico. Sujeitam-se só à anual: Imposto de Renda e fixação da base "
         "de cálculo do IPVA e do IPTU."],
        ["Imposto de Renda e a Questão 58 do BNDES 2024",
         "Lei de 2020 que aumenta o IR vale a partir do exercício seguinte (anterioridade anual), sem esperar 90 dias. A antiga Súmula 584 do "
         "STF, que mandava aplicar ao IR a lei vigente no exercício da declaração, foi cancelada em 2020; no caso de incentivos à exportação, "
         "de caráter extrafiscal, o STF já afastava a aplicação ao ano-base em curso. Por isso o gabarito B fala em exercício seguinte e em "
         "objetivos extrafiscais."],
        ["Imunidades do Art. 150, VI",
         "Vedam a instituição de impostos (não de taxas nem de contribuições) sobre: a) patrimônio, renda ou serviços uns dos outros "
         "(recíproca); b) entidades religiosas e templos de qualquer culto, inclusive suas organizações assistenciais e beneficentes "
         "(redação da EC 132/2023); c) patrimônio, renda ou serviços de partidos políticos e suas fundações, sindicatos de trabalhadores e "
         "instituições de educação e de assistência social sem fins lucrativos, atendidos os requisitos da lei (art. 14 do CTN); d) livros, "
         "jornais, periódicos e o papel destinado à sua impressão (a Súmula Vinculante 57 inclui o livro eletrônico); e) fonogramas e "
         "videofonogramas musicais produzidos no Brasil (EC 75/2013)."],
        ["Imunidade Recíproca e a Questão 44 do BNDES 2024",
         "A imunidade recíproca alcança autarquias e fundações públicas quanto às finalidades essenciais (art. 150, § 2º) e não alcança "
         "atividade econômica com cobrança de preço ou tarifa (§ 3º). O STF a estendeu a empresas públicas que prestam serviço público, como "
         "a ECT: por isso os Correios não pagam IPVA sobre a frota. As alternativas erradas da questão inventavam figuras ('estruturação "
         "elisiva', 'isenção qualificada', 'equiparação de impostos') ou trocavam imunidade por não incidência."],
        ["Imunidade, Isenção, Não Incidência e Alíquota Zero",
         "Imunidade: a Constituição impede a tributação. Isenção: a lei dispensa o pagamento de tributo cujo fato gerador ocorreu (exclusão do "
         "crédito). Não incidência: o fato está fora da hipótese de incidência. Alíquota zero: o tributo incide, mas o valor é nulo, e o Executivo "
         "pode restabelecer a alíquota nos casos em que a Constituição permite."],
    ],
    "tip": ["Tabela das Anterioridades",
            "Monte a tabela de duas colunas (anual e nonagesimal) e decore os três grupos: nenhuma (II, IE, IOF, guerra, empréstimo compulsório "
            "de guerra ou calamidade); só nonagesimal (IPI, contribuições da seguridade); só anual (IR, base do IPVA e do IPTU)."],
})

# ------------------------------------------------------------ 13. Como a Cesgranrio cobra
S.append({
    "title": "13. Como a Cesgranrio Cobra Direito Tributário",
    "content": "Base real: 3 questões de Direito Tributário do BNDES 2024 (Contábeis, 54; Direito, 44 e 58) e 2 de Economia sobre sistema "
               "tributário (44 e 64), todas no banco do simulado. O CNU 2024 não teve questão de Direito Tributário nos cadernos consultados. "
               "Como a SEFAZ-BA terá peso maior em tributário, essa base é pequena para o tamanho da matéria.",
    "bullets": [
        ["1. Conceito Literal do CTN",
         "Contábeis 54 (gabarito B): transcreve o art. 3º e pergunta o que determina a natureza do tributo; a resposta é o fato gerador (art. 4º). "
         "As erradas misturam espécies (imposto, taxa, contribuição) com um elemento sem relação (vencimento)."],
        ["2. Caso Concreto com Fundamento Constitucional",
         "Direito 44 (gabarito D): os Correios e o IPVA levam à imunidade recíproca. A banca cobra o nome do instituto, e as erradas inventam "
         "expressões com aparência técnica. Saber a diferença entre imunidade, isenção e não incidência (seção 12) resolve."],
        ["3. Aplicação da Lei no Tempo",
         "Direito 58 (gabarito B): lei de 2020 que aumenta o IR sobre exportações incentivadas. As erradas trazem argumentos que já foram aceitos "
         "e depois superados (fato gerador complexivo, Súmula 584) ou que tratam de outra regra (art. 105, fatos geradores pendentes). Leia a "
         "alternativa inteira: a correta combina a regra (exercício seguinte) com o fundamento (extrafiscalidade)."],
        ["4. Tributário Visto pela Economia",
         "Economia 44 (gabarito D): princípio da simplicidade de um sistema tributário ideal; as erradas trocam as definições (regressividade "
         "como 'tributar mais quem ganha mais'). Economia 64 (gabarito D): o diagnóstico que motivou a EC 132/2023. Em prova fazendária, a "
         "reforma tributária pode vir em Direito, em Economia ou em Finanças Públicas."],
        ["5. Alternativas Longas com Justificativa",
         "Nas questões 58 e 64, cada alternativa tem regra mais justificativa. A errada costuma ter uma das duas partes falsa. Confira as duas."],
    ],
    "tip": ["Estratégia de Prova",
            "Em caso concreto, nomeie o instituto antes de ler as alternativas (imunidade? isenção? anterioridade?). Depois, procure a alternativa "
            "que traz esse nome; desconfie de expressões que você nunca viu na Constituição nem no CTN."],
})

# ------------------------------------------------------------ 14. Referências
S.append({
    "title": "14. Referências e Conferência",
    "content": "Revisão para o padrão Cesgranrio em 03/12/2026 (seções 12 a 14 e ajustes nas anteriores). A apostila não tinha seção de "
               "referências; esta foi criada na revisão.",
    "bullets": [
        ["Referências",
         "Constituição Federal de 1988, arts. 145 a 162, com as Emendas Constitucionais nº 42/2003, nº 75/2013 e nº 132/2023; Código Tributário "
         "Nacional (Lei nº 5.172/1966), com as Leis Complementares nº 104/2001 e nº 118/2005; Lei Complementar nº 214/2025; Lei nº 11.101/2005, "
         "com a redação da Lei nº 14.112/2020; Lei nº 11.457/2007; Súmulas Vinculantes 50 e 57 e Súmulas 544 e 584 (cancelada) do STF; Súmulas "
         "112, 360, 430 e 435 do STJ; Súmula 227 do TFR; cadernos e gabaritos oficiais do BNDES 2024 (Direito, Ciências Contábeis e Economia)."],
        ["Corrigido na revisão de 03/12/2026",
         "'Non olet' misturado com a ideia de que tributo não é sanção; contribuição de iluminação pública atribuída ao art. 149 (é o art. "
         "149-A); INSS como exemplo atual de capacidade tributária ativa; enunciado contraditório no exercício 2 de decadência; 'por fim' sem "
         "acento; armadilhas atribuídas a duas bancas sem fonte; dica opinativa sobre a carreira; exclamações e caixa alta em dicas."],
        ["A conferir",
         "Leis complementares posteriores à LC 214/2025 sobre o Comitê Gestor do IBS e o processo administrativo do IBS; cronograma da transição "
         "na data da prova; jurisprudência do STF sobre imunidade recíproca de empresas estatais, que muda caso a caso."],
        ["Limites desta apostila",
         "Os tributos estaduais da Bahia (ICMS, IPVA, ITD) e o processo administrativo fiscal baiano estão na apostila de Legislação Tributária "
         "do Estado da Bahia."],
    ],
    "tip": ["Regra de Conteúdo",
            "Prevalecem o texto da Constituição, do CTN e das súmulas na data da prova. Em caso de divergência com esta apostila, vale a fonte oficial."],
})

ap["subtitle"] = ap["subtitle"] + ", Limitações Constitucionais e Imunidades e como a Cesgranrio cobra"

with open(ARQ, "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)
print(f"Apostila de Direito Tributário atualizada: {len(S)} seções.")
