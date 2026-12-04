"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Igualdade Racial e de Gênero.

Correções de conteúdo conferidas na web em 03/12/2026: cotas federais pela Lei nº 15.142/2025 (30%, pretos, pardos,
indígenas e quilombolas); feminicídio como crime autônomo (art. 121-A do CP, Lei nº 14.994/2024); aumentos de pena da
Lei nº 14.532/2023 (arts. 2º-A, 20, § 2º-A, 20-A e 20-B da Lei nº 7.716/1989); nome do sistema baiano (SISEPIR) e do
sistema de financiamento (SEFPIR); conceitos do art. 1º do Estatuto da Igualdade Racial; Súmula 588 do STJ; regime
inicial fechado para hediondos; caráter da norma do art. 68 do ADCT; alcance do art. 216, § 5º. Base real: 11
questões do CNU 2024 (lote B12). Seções novas 11 (povos indígenas, direitos humanos e outras discriminações),
12 (Como a Cesgranrio cobra) e 13 (referências, que não existiam).
Idempotente. Relatório: dados/auditoria_apostilas/43_igualdade_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_43_igualdade_cesgranrio.py
"""
import json
import os
import re
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261203_antes_igualdade.json")
with open(ARQ, encoding="utf-8") as f:
    dados = json.load(f)
ap = next(a for a in dados if a["title"] == "Manual: Igualdade Racial e de Gênero")
S = ap["sections"]

if any(s["title"].startswith("12. Como a Cesgranrio") for s in S):
    print("Apostila de Igualdade já atualizada para a Cesgranrio; nada a fazer.")
    sys.exit(0)

if not os.path.exists(BACKUP):
    shutil.copyfile(ARQ, BACKUP)


def sec(inicio):
    return next(s for s in S if s["title"].startswith(inicio))


def bul(secao, inicio):
    return next(b for b in secao["bullets"] if b[0].strip().startswith(inicio))


def trocar(obj, idx, velho, novo):
    assert velho in obj[idx], f"não encontrado: {velho[:60]}"
    obj[idx] = obj[idx].replace(velho, novo)


def dica(secao, titulo, texto):
    secao["tip"] = [titulo, texto]


# ------------------------------------------------------------ 1. fundamentos
s1 = sec("1. Fundamentos")
dica(s1, "Status Constitucional do Decreto nº 10.932/2022",
     "Aprovada pelo rito do art. 5º, § 3º, da CF (três quintos dos votos, em dois turnos, em cada Casa), a Convenção "
     "Interamericana contra o Racismo tem equivalência de emenda constitucional. Poucos tratados têm esse status; entre "
     "eles, a Convenção sobre os Direitos das Pessoas com Deficiência e o Tratado de Marraqueche.")
s1["bullets"].append([
    "Mito da Democracia Racial",
    "Crença de que a mestiçagem teria produzido convivência harmônica entre as raças no Brasil, o que oculta o racismo e as "
    "desigualdades. Florestan Fernandes o descreveu como 'o preconceito de não ter preconceito'; Lélia Gonzalez o criticou "
    "ao mostrar a 'cidadania dilacerada' da população negra (CNU 2024, bloco 4, tarde, 26)."])
s1["bullets"].append([
    "Interseccionalidade",
    "Conceito formulado por Kimberlé Crenshaw (1989): raça, gênero, classe, idade, orientação sexual e outras marcas se cruzam "
    "e produzem formas específicas de discriminação e de privilégio. Não confundir com intersetorialidade, que é a articulação "
    "entre setores de políticas públicas (CNU 2024, bloco 5, tarde, 44). O Estatuto da Igualdade Racial aplica a ideia na "
    "'desigualdade de gênero e raça' das mulheres negras."])

# ------------------------------------------------------------ 2. Estatuto nacional
s2 = sec("2. Estatuto Nacional")
bul(s2, "Conceitos Legais")[1] = (
    "Discriminação racial ou étnico-racial (inciso I): toda distinção, exclusão, restrição ou preferência baseada em raça, cor, "
    "descendência ou origem nacional ou étnica que tenha por objeto anular ou restringir direitos humanos e liberdades "
    "fundamentais. Desigualdade racial (inciso II): situação injustificada de diferenciação de acesso e fruição de bens, "
    "serviços e oportunidades, nas esferas pública e privada, em virtude de raça, cor, descendência ou origem nacional ou "
    "étnica. Desigualdade de gênero e raça (inciso III): assimetria que acentua a distância social entre mulheres negras e os "
    "demais segmentos sociais. População negra (inciso IV): pessoas que se autodeclaram pretas e pardas, conforme o quesito cor "
    "ou raça usado pelo IBGE, ou que adotam autodefinição análoga. Políticas públicas (inciso V): ações, iniciativas e programas "
    "adotados pelo Estado no cumprimento de suas atribuições institucionais. Ações afirmativas (inciso VI): programas e medidas "
    "especiais adotados pelo Estado e pela iniciativa privada para a correção das desigualdades raciais e para a promoção da "
    "igualdade de oportunidades.")
trocar(bul(s2, "Direitos Fundamentais"), 1, "nas redes de ensino fundamental e médio - Leis 10.639/2003 e 11.645/2008)",
       "nos estabelecimentos de ensino fundamental e médio, públicos e privados, pelo art. 26-A da LDB, incluído pelas Leis "
       "10.639/2003 e 11.645/2008, esta última com a história e cultura indígena)")
dica(s2, "Definição Legal de População Negra",
     "No Estatuto da Igualdade Racial, população negra é o conjunto das pessoas autodeclaradas pretas e pardas, pelo quesito "
     "cor ou raça do IBGE, ou que adotam autodefinição análoga.")

# ------------------------------------------------------------ 3. Estatuto da Bahia
s3 = sec("3. Estatuto da Igualdade Racial da Bahia")
s3["content"] = ("O Estatuto da Igualdade Racial e de Combate à Intolerância Religiosa do Estado da Bahia (Lei Estadual nº "
                 "13.182, de 6 de junho de 2014) estabelece diretrizes e mecanismos para a população negra e os povos e "
                 "comunidades tradicionais no território baiano.")
bul(s3, "Cota Estadual")[1] = (
    "O art. 49 reserva à população negra no mínimo 30% das vagas dos concursos públicos e processos seletivos da administração "
    "direta e indireta do Estado (o que alcança a SEFAZ-BA). A aplicação foi regulamentada pelo Decreto nº 15.353/2014; o número "
    "mínimo de vagas a partir do qual a reserva incide deve ser conferido no decreto e no edital.")
s3["bullets"][1] = [
    "SISEPIR e SEFPIR",
    "A lei institui o Sistema Estadual de Promoção da Igualdade Racial (SISEPIR), coordenado pela Secretaria de Promoção da "
    "Igualdade Racial (SEPROMI) e articulado ao SINAPIR, e o Sistema Estadual de Financiamento de Políticas de Promoção da "
    "Igualdade Racial (SEFPIR), regulamentados pelo Decreto nº 15.670/2014. O papel do Conselho de Desenvolvimento da Comunidade "
    "Negra (CDCN) no sistema está marcado para conferir."]
dica(s3, "Percentual de Cotas: Bahia e União",
     "Os dois entes reservam hoje 30%. Na Bahia (Lei nº 13.182/2014, art. 49), a reserva é para a população negra. Na União, a "
     "Lei nº 15.142/2025 revogou a Lei nº 12.990/2014 (que previa 20% para negros) e reservou 30% para pessoas pretas, pardas, "
     "indígenas e quilombolas; concursos com edital publicado antes dela seguem a lei antiga.")

# ------------------------------------------------------------ 4. crimes de racismo
s4 = sec("4. Crimes de Racismo")
s4["bullets"][1][0] = "Injúria Racial na Lei nº 7.716/1989 (Lei nº 14.532/2023)"
bul(s4, "Imprescritibilidade")[1] = (
    "A injúria racial passou a integrar a Lei do Crime Racial e é tratada como racismo: inafiançável e imprescritível (CF, art. "
    "5º, XLII), em linha com o que o STF já havia decidido no HC 154.248 (2021).")
bul(s4, "Causas de Aumento")[1] = (
    "Injúria racial cometida mediante concurso de duas ou mais pessoas: pena aumentada de metade (art. 2º-A, parágrafo único). "
    "Crimes do art. 20 cometidos no contexto de atividades esportivas, religiosas, artísticas ou culturais destinadas ao público: "
    "reclusão de 2 a 5 anos e proibição de frequência, por 3 anos, a esses locais (art. 20, § 2º-A). Racismo recreativo, em "
    "contexto ou com intuito de descontração, diversão ou recreação: aumento de 1/3 até a metade (art. 20-A). Crimes dos arts. "
    "2º-A e 20 cometidos por funcionário público no exercício das funções ou a pretexto de exercê-las: aumento de 1/3 até a "
    "metade (art. 20-B).")
dica(s4, "Racismo e Injúria Racial",
     "Desde a Lei nº 14.532/2023, a injúria racial está na Lei nº 7.716/1989 e é tratada como racismo: não cabe fiança e não "
     "prescreve. A afirmação de que ela prescreve em 8 anos está errada.")

# ------------------------------------------------------------ 5. ações afirmativas
s5 = sec("5. Ações Afirmativas")
bul(s5, "Critérios de Heteroidentificação")[1] = (
    "A heteroidentificação complementa a autodeclaração (ADC 41) e considera apenas os aspectos fenotípicos do candidato, como "
    "cor da pele, textura do cabelo e traços faciais. Não se consideram ascendência, registros ou documentos pretéritos, nem "
    "decisões de comissões de outros concursos (Portaria Normativa SGP/MP nº 4/2018, art. 9º; conferir a norma em vigor após a "
    "Lei nº 15.142/2025, que também trata da verificação da autodeclaração).")
s5["bullets"].append([
    "Concorrência Concomitante e Vaga Não Preenchida",
    "O candidato cotista concorre ao mesmo tempo às vagas reservadas e às de ampla concorrência, conforme sua classificação "
    "(Lei nº 12.990/2014, art. 3º; CNU 2024, bloco 4, tarde, 17). Aprovado na ampla concorrência, não ocupa vaga reservada. A "
    "vaga reservada não preenchida volta para a ampla concorrência no mesmo concurso. Na Lei nº 15.142/2025, a reserva incide "
    "quando o concurso oferece 2 ou mais vagas (eram 3 na Lei nº 12.990/2014)."])
dica(s5, "Regra de Ouro da Heteroidentificação",
     "A comissão verifica se o candidato é socialmente lido como negro pelo fenótipo visível, e não se ele tem antepassados "
     "negros.")

# ------------------------------------------------------------ 6. gênero
s6 = sec("6. Igualdade de Gênero")
trocar(bul(s6, "Participação Política"), 1, "para mulheres (ADI 5617/STF).",
       "para mulheres (ADI 5617/STF). A EC nº 117/2022 levou à Constituição o mínimo de 30% dos recursos do fundo eleitoral e do "
       "fundo partidário destinados a campanhas, e do tempo de propaganda, para candidaturas femininas.")
trocar(bul(s6, "Protocolo para Julgamento"), 1, "Diretriz obrigatória para todo o Poder Judiciário",
       "Diretriz de adoção obrigatória pelo Poder Judiciário desde a Resolução CNJ nº 492/2023,")
s6["tip"][0] = "Fraude à Cota de Gênero"

# ------------------------------------------------------------ 7. Maria da Penha
s7 = sec("7. Lei Maria da Penha")
bul(s7, "Âmbito de Incidência")[1] = (
    "Qualquer ação ou omissão baseada no gênero que cause morte, lesão, sofrimento físico, sexual ou psicológico e dano moral ou "
    "patrimonial, ocorrida: no âmbito da unidade doméstica (espaço de convívio permanente, com ou sem vínculo familiar, inciso "
    "I); no âmbito da família (indivíduos unidos por parentesco natural, por afinidade ou por vontade expressa, inciso II); ou em "
    "qualquer relação íntima de afeto em que o agressor conviva ou tenha convivido com a ofendida, independentemente de "
    "coabitação (inciso III). Desde a Lei nº 14.550/2023, a lei se aplica independentemente da causa ou motivação dos atos e da "
    "condição do ofensor ou da ofendida (art. 40-A).")
trocar(bul(s7, "As 5 Formas"), 1, "vigilância constante, gaslighting)", "vigilância constante, ridicularização, limitação do direito de ir e vir)")
s7["bullets"][1][1] += (" Na Cesgranrio: ofensa à integridade corporal é violência física; calúnia, difamação ou injúria é "
                        "violência moral (CNU 2024, bloco 5, tarde, 32).")
bul(s7, "Regime Jurídico Processual")[1] = (
    "Ação penal pública incondicionada na lesão corporal, ainda que leve (ADI 4424 e Súmula 542 do STJ). Não se aplica a Lei nº "
    "9.099/1995 (art. 41), nem a suspensão condicional do processo e a transação penal (Súmula 536 do STJ). É vedada a pena de "
    "cesta básica ou outras de prestação pecuniária, e a substituição por pagamento isolado de multa (art. 17). Crime ou "
    "contravenção com violência ou grave ameaça no ambiente doméstico impede a substituição da pena privativa de liberdade por "
    "restritiva de direitos (Súmula 588 do STJ). Não se aplica o princípio da insignificância (Súmula 589 do STJ).")
dica(s7, "Súmula 600 do STJ: Coabitação",
     "Para a configuração da violência doméstica e familiar prevista na Lei Maria da Penha, não se exige coabitação: o casal não "
     "precisa morar sob o mesmo teto.")

# ------------------------------------------------------------ 8. feminicídio
s8 = sec("8. Feminicídio")
s8["content"] = (
    "O feminicídio foi criado pela Lei nº 13.104/2015 como qualificadora do homicídio (art. 121, § 2º, VI, do Código Penal). A "
    "Lei nº 14.994/2024 (pacote antifeminicídio) o transformou em crime autônomo, no art. 121-A do Código Penal, com pena de "
    "reclusão de 20 a 40 anos, e manteve a natureza hedionda (Lei nº 8.072/1990, art. 1º, I-B). A nova regra vale para fatos "
    "praticados a partir da vigência da lei, em outubro de 2024.")
bul(s8, "Conceito Legal")[1] = (
    "Matar mulher por razões da condição do sexo feminino (art. 121-A). Há essas razões quando o crime envolve violência "
    "doméstica e familiar ou menosprezo ou discriminação à condição de mulher (art. 121-A, § 1º).")
s8["bullets"][1] = [
    "Qualificadora Objetiva: Regra Anterior",
    "Antes da Lei nº 14.994/2024, quando o feminicídio era qualificadora, o STJ firmou que ela tinha natureza objetiva e podia "
    "coexistir com qualificadoras subjetivas, como motivo torpe ou fútil. Com o tipo autônomo, algumas qualificadoras do homicídio "
    "(incisos III, IV e VIII do § 2º do art. 121) passaram a funcionar como causas de aumento do feminicídio."]
bul(s8, "Causas de Aumento")[1] = (
    "A pena do art. 121-A é aumentada de 1/3 até a metade (§ 2º) se o crime é praticado: durante a gestação, nos 3 meses "
    "posteriores ao parto ou se a vítima é mãe ou responsável por criança, adolescente ou pessoa com deficiência; contra pessoa "
    "menor de 14 anos, maior de 60 anos, com deficiência ou portadora de doença degenerativa que a torne vulnerável; na presença "
    "física ou virtual de descendente ou ascendente da vítima; em descumprimento das medidas protetivas dos incisos I, II e III do "
    "art. 22 da Lei Maria da Penha; ou nas circunstâncias dos incisos III, IV e VIII do § 2º do art. 121. Conferir a redação "
    "exata dos incisos no Código Penal.")
trocar(bul(s8, "Violência Política"), 1, "Tipifica como crime eleitoral", "Incluiu no Código Eleitoral o art. 326-B, que tipifica como crime")
dica(s8, "Feminicídio: Crime Autônomo e Hediondo",
     "Desde a Lei nº 14.994/2024, o feminicídio é o art. 121-A do Código Penal, com pena de 20 a 40 anos, e é hediondo: "
     "insuscetível de anistia, graça, indulto e fiança, com frações maiores para a progressão de regime (a lei criou fração "
     "própria para o feminicídio na LEP; conferir o percentual). O regime inicial fechado obrigatório para hediondos foi declarado "
     "inconstitucional pelo STF (HC 111.840), e o regime inicial segue as regras gerais do Código Penal.")

# ------------------------------------------------------------ 9. quilombolas
s9 = sec("9. Proteção às Comunidades")
trocar(bul(s9, "Artigo 68 do ADCT"), 1, "Trata-se de direito originário, imprescritível e autoaplicável.",
       "Na ADI 3239, o STF tratou a norma como de aplicação imediata, que não depende de lei para produzir efeitos.")
trocar(bul(s9, "Decreto Federal nº 4.887/2003"), 1, "1. Autoatribuição / Autodeclaração étnica e identitária pela própria comunidade quilombola;",
       "1. A caracterização dos remanescentes é atestada pela autodefinição da própria comunidade (art. 2º, § 1º; CNU 2024, "
       "bloco 5, tarde, 34);")
s9["bullets"][2] = [
    "Tombamento dos Sítios Quilombolas (Art. 216, § 5º da CF)",
    "'Ficam tombados todos os documentos e os sítios detentores de reminiscências históricas dos antigos quilombos.' O tombamento "
    "é direto, pela própria Constituição. Terreiros de candomblé, por sua vez, são protegidos por tombamento ou registro feitos "
    "pelo IPHAN e, na Bahia, pelo IPAC, em atos próprios."]
s9["bullets"][3] = [
    "Templos e Incentivos",
    "Templos de qualquer culto, inclusive os terreiros, têm imunidade de impostos (CF, art. 150, VI, b), com redação ampliada "
    "pela EC nº 132/2023 para alcançar as organizações assistenciais e beneficentes das entidades religiosas. Na Bahia, o "
    "Fazcultura é um programa geral de incentivo fiscal à cultura, não restrito à cultura afro-brasileira."]
dica(s9, "Titulação de Terras Quilombolas",
     "O título é coletivo e pró-indiviso, emitido em nome da associação da comunidade, com cláusulas de inalienabilidade, "
     "imprescritibilidade e impenhorabilidade. Nenhum membro pode vender, penhorar ou transferir uma parcela.")

# ------------------------------------------------------------ 10. armadilhas
s10 = sec("10. As 10 Grandes")
s10["title"] = "10. Armadilhas Recorrentes em Igualdade Racial e de Gênero"
s10["content"] = "Pontos conceituais que costumam gerar erro em questões do tema. A base de cada ponto está nas seções anteriores."
bul(s10, "Pegadinha 2")[:] = [
    "Pegadinha 2: Cotas de 30% na Bahia e na União, com Públicos Diferentes",
    "Na Bahia (Lei nº 13.182/2014), 30% para a população negra. Na União, desde a Lei nº 15.142/2025, 30% para pretos, pardos, "
    "indígenas e quilombolas. O percentual de 20% era o da Lei nº 12.990/2014, revogada."]
bul(s10, "Pegadinha 6")[:] = [
    "Pegadinha 6: Cesta Básica é Proibida na Maria da Penha",
    "O art. 17 da Lei Maria da Penha veda pena de cesta básica, outras prestações pecuniárias e pagamento isolado de multa. A "
    "Súmula 588 do STJ trata de outro ponto: proíbe substituir a pena por restritiva de direitos quando há violência ou grave ameaça."]
bul(s10, "Pegadinha 9")[:] = [
    "Pegadinha 9: Feminicídio é Crime Autônomo",
    "Desde a Lei nº 14.994/2024, o feminicídio é o art. 121-A do Código Penal (20 a 40 anos), e não mais qualificadora do homicídio. "
    "Para fatos anteriores, vale a regra antiga."]
dica(s10, "Síntese Final de Memorização",
     "Injúria racial é racismo, inafiançável e imprescritível; cotas de 30% na Bahia e na União; Maria da Penha não exige morar "
     "junto; heteroidentificação só olha o fenótipo; feminicídio é crime autônomo desde 2024.")

# ------------------------------------------------------------ hífens remanescentes e exclamações
HIFENS = {"(leve, grave ou gravíssima - ADI 4424": "(leve, grave ou gravíssima, ADI 4424"}
for s in S:
    for b in s["bullets"]:
        for velho, novo in HIFENS.items():
            b[1] = b[1].replace(velho, novo)
    if s.get("tip") and s["tip"][1].rstrip().endswith("!"):
        s["tip"][1] = s["tip"][1].rstrip()[:-1] + "."
    if s.get("tip"):
        s["tip"][0] = s["tip"][0].replace("Alerta de Prova - ", "Alerta de Prova: ")

# ------------------------------------------------------------ 11, 12 e 13
S.append({
    "title": "11. Povos Indígenas, Direitos Humanos e Outras Discriminações",
    "content": "Temas vizinhos cobrados pela Cesgranrio no CNU 2024 em provas de direitos humanos e de conhecimentos gerais.",
    "bullets": [
        ["Terras Indígenas (CF, art. 231)",
         "São reconhecidos aos índios os direitos originários sobre as terras que tradicionalmente ocupam. Essas terras são bens da "
         "União (art. 20, XI), de posse permanente dos índios, inalienáveis e indisponíveis, e os direitos sobre elas, imprescritíveis "
         "(art. 231, § 4º; CNU 2024, bloco 5, tarde, 36). A ideia de que haveria 'muita terra para pouco índio' é tratada pela banca "
         "como fruto de um modelo predatório de desenvolvimento (CNU 2024, manhã, 6)."],
        ["Acesso à Justiça dos Povos Indígenas",
         "Os índios, suas comunidades e organizações são partes legítimas para ingressar em juízo na defesa de seus direitos, com "
         "intervenção do Ministério Público (CF, art. 232). A Resolução CNJ nº 454/2022 adota, entre outros princípios, a "
         "autoidentificação e o diálogo interétnico e intercultural, com procedimentos adaptados às especificidades culturais "
         "(CNU 2024, bloco 5, tarde, 33)."],
        ["Convenção nº 169 da OIT",
         "Trata de povos indígenas e tribais (no Brasil, consolidada no Decreto nº 10.088/2019): autoidentificação como critério, "
         "consulta prévia, livre e informada sobre medidas que os afetem e, no trabalho (art. 20), plena proteção da legislação, "
         "proibição de trabalho forçado e de servidão por dívidas, e igualdade de oportunidade e tratamento entre homens e mulheres, "
         "com proteção contra o acossamento sexual (CNU 2024, bloco 5, tarde, 38)."],
        ["PNDH-3 (Decreto nº 7.037/2009)",
         "Seis eixos orientadores: I, interação democrática entre Estado e sociedade civil; II, desenvolvimento e direitos humanos; "
         "III, universalizar direitos em um contexto de desigualdades; IV, segurança pública, acesso à justiça e combate à violência; "
         "V, educação e cultura em direitos humanos; VI, direito à memória e à verdade. O fortalecimento dos direitos humanos como "
         "instrumento transversal das políticas públicas é diretriz do eixo I (CNU 2024, manhã, 15)."],
        ["Etarismo e Capacitismo",
         "Etarismo (idadismo, ageísmo) é a discriminação por idade; discriminar, desdenhar, humilhar ou menosprezar pessoa idosa é "
         "crime do Estatuto da Pessoa Idosa (Lei nº 10.741/2003, art. 96; CNU 2024, manhã, 9). Capacitismo é a discriminação contra "
         "pessoa com deficiência, crime da Lei Brasileira de Inclusão (Lei nº 13.146/2015, art. 88)."],
    ],
    "tip": ["Inalienáveis, Indisponíveis, Imprescritíveis",
            "Terras indígenas: inalienáveis e indisponíveis, com direitos imprescritíveis. Terras quilombolas: propriedade "
            "definitiva da comunidade, com título coletivo inalienável. Não troque os regimes: as indígenas são da União."],
})
S.append({
    "title": "12. Como a Cesgranrio Cobra Igualdade e Direitos Humanos",
    "content": "Base real: 11 questões do CNU 2024, todas do lote B12, importado nesta revisão. Prova da manhã (Conhecimentos "
               "Gerais): 6 (povos indígenas e desenvolvimento, C), 9 (etarismo, B) e 15 (PNDH-3, C). Tarde, bloco 4: 17 (cotas "
               "e concorrência concomitante, C) e 26 (mito da democracia racial, D). Tarde, bloco 5: 32 (formas de violência da "
               "Lei Maria da Penha, A), 33 (diálogo interétnico e intercultural, E), 34 (autodefinição quilombola, C), 36 (terras "
               "indígenas, E), 38 (Convenção 169 da OIT, E) e 44 (interseccionalidade, D). Nenhuma trata do Estatuto baiano.",
    "bullets": [
        ["1. Texto de Apoio e Interpretação",
         "Várias questões partem de texto (Loureiro, Lélia Gonzalez, notícia sobre etarismo) e pedem o conceito que ele expressa. "
         "As alternativas erradas costumam inverter a tese do autor."],
        ["2. Letra da Lei com Distratores Vizinhos",
         "Nas questões de lei (Lei Maria da Penha, art. 231 da CF, Decreto 4.887), as alternativas trocam pares de conceitos "
         "próximos: física e psicológica, moral e patrimonial, alienável e indisponível."],
        ["3. Conceito Sociológico pelo Nome",
         "Interseccional e intersetorial, etarismo e capacitismo, democracia racial e complexo de vira-latas: a banca coloca "
         "palavras de grafia parecida lado a lado."],
        ["4. Lei Revogada em Questão Antiga",
         "A questão de cotas do CNU 2024 foi feita com a Lei nº 12.990/2014. Em prova nova, vale a Lei nº 15.142/2025 (30%, a "
         "partir de 2 vagas, com indígenas e quilombolas)."],
    ],
    "tip": ["Estratégia de Prova",
            "Ache o conceito central do enunciado e elimine as alternativas que trocam o termo por um vizinho de grafia ou de "
            "sentido parecido."],
})
S.append({
    "title": "13. Referências e Conferência",
    "content": "Revisão para o padrão Cesgranrio em 03/12/2026, com conferência na web da Lei nº 15.142/2025, da Lei nº "
               "14.994/2024, da Lei nº 14.532/2023, da Lei Estadual nº 13.182/2014 e da Resolução CNJ nº 454/2022.",
    "bullets": [
        ["Referências",
         "CF, arts. 3º, IV, 5º, I, XLII e § 3º, 20, XI, 150, VI, b, 216, § 5º, 231 e 232; ADCT, art. 68; Decreto nº 10.932/2022; "
         "Lei nº 12.288/2010; Lei Estadual nº 13.182/2014 e Decretos nº 15.353/2014 e 15.670/2014 (BA); Lei nº 7.716/1989, com a "
         "Lei nº 14.532/2023; Lei nº 12.990/2014 e Lei nº 15.142/2025; Portaria Normativa SGP/MP nº 4/2018; Lei nº 14.611/2023; "
         "Lei nº 9.504/1997, art. 10, § 3º; EC nº 117/2022; Resolução CNJ nº 492/2023; Lei nº 11.340/2006, com a Lei nº "
         "14.550/2023; Súmulas 536, 542, 588, 589 e 600 do STJ; Lei nº 14.994/2024 (CP, art. 121-A); Lei nº 14.192/2021; Decreto "
         "nº 4.887/2003; Lei nº 10.741/2003; Lei nº 13.146/2015; Decreto nº 7.037/2009; Convenção nº 169 da OIT (Decreto nº "
         "10.088/2019); Resolução CNJ nº 454/2022; STF, ADPF 186, ADC 41, ADI 3239, ADI 4424, ADI 5617, HC 154.248 e HC 111.840; "
         "TSE, Súmula 73; cadernos e gabaritos oficiais do CNU 2024."],
        ["Corrigido na revisão de 03/12/2026",
         "Cota federal de 20% atualizada para a Lei nº 15.142/2025; feminicídio como crime autônomo (Lei nº 14.994/2024) e novas "
         "causas de aumento; aumentos de pena da Lei nº 14.532/2023 (concurso de pessoas, contexto esportivo e cultural, racismo "
         "recreativo, funcionário público); regime inicial fechado obrigatório para hediondos retirado (HC 111.840); Súmula 588 "
         "separada da vedação de cesta básica (art. 17); conceitos do art. 1º do Estatuto da Igualdade Racial pelo texto legal; "
         "SISEPROIR corrigido para SISEPIR e fundo para SEFPIR; art. 68 do ADCT sem o rótulo de 'direito originário'; art. 216, "
         "§ 5º, sem a extensão aos terreiros; 'gaslighting' retirado das formas de violência do art. 7º; título da seção de "
         "armadilhas sem atribuição a bancas; travessões, caixa alta e exclamações nas dicas."],
        ["A conferir",
         "Regra de concorrência concomitante e de verificação da autodeclaração na Lei nº 15.142/2025 e norma infralegal em vigor; "
         "número mínimo de vagas para a reserva no Decreto nº 15.353/2014 (BA); papel do CDCN no SISEPIR; redação exata dos "
         "incisos do art. 121-A, § 2º, e fração de progressão do feminicídio na LEP; estado do debate no TSE sobre a Súmula 73."],
    ],
    "tip": ["Regra de Conteúdo",
            "Este material não afirma nada sem fonte. Se houver divergência com a norma vigente, a norma prevalece."],
})

ap["subtitle"] = ap["subtitle"] + ", Povos Indígenas e Direitos Humanos e como a Cesgranrio cobra"

with open(ARQ, "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)
print(f"Apostila de Igualdade atualizada: {len(S)} seções.")
