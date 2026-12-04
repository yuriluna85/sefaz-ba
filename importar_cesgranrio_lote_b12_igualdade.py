"""Fase B, lote B12: Igualdade racial e de gênero, povos indígenas e direitos humanos (Cesgranrio), aberto para a Fase E.

Fontes: CNU 2024, gabarito 1. Prova da manhã, Conhecimentos Gerais (blocos 1 a 7), questões 6, 9 e 15 (caderno
caderno_manha_b2_gab1.pdf). Prova da tarde: bloco 4 (Trabalho e Saúde do Servidor), questões 17 e 26; bloco 5
(Educação, Saúde, Desenvolvimento Social e Direitos Humanos), questões 32, 33, 34, 36, 38 e 44. Gabaritos em
cnu2024_cadernos_unicos.json.

Uso: python importar_cesgranrio_lote_b12_igualdade.py   (idempotente)
"""
import json
import os
import shutil
import sys
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(BASE, "questions.json")
PREFIXO = "cesg_b12_"
URL_CNU = "https://www.gov.br/gestao/pt-br/concursonacional/caderno-de-provas-e-gabaritos"
SUBJECT = "Igualdade Racial e de Gênero"
COMUM = dict(category="general", cargos=["auditor_ti", "agente"], banca="CESGRANRIO", nivel="superior",
             gabarito_oficial_conferido=True, gabarito_status="definitivo", lote="B12", certame="CNU 2024",
             origem=URL_CNU, subject=SUBJECT)


def q(turno, bloco, numero, topic, question, options, correct, explanation, option_explanations, fundamento, escopo):
    if turno == "manha":
        ident = f"{PREFIXO}cnu2024_manha_{numero}"
        source = f"Cesgranrio - CNU (2024) - Conhecimentos Gerais (blocos 1 a 7), prova da manhã, gabarito 1, questão {numero}"
    else:
        ident = f"{PREFIXO}cnu2024_tarde_b{bloco}_{numero}"
        source = f"Cesgranrio - CNU (2024) - Bloco {bloco}, prova da tarde, gabarito 1, questão {numero}"
    d = {"id": ident, "topic": topic, "source": source, "question": question, "options": options, "correct": correct,
         "explanation": explanation, "option_explanations": option_explanations, "fundamento": fundamento,
         "escopo": escopo}
    d.update(COMUM)
    return d


QUESTOES = [
    q("manha", None, 6, "Povos indígenas, terra e modelo de desenvolvimento",
      "No contexto da redemocratização política do Brasil, em especial em função da promulgação da Constituição Federal de 1988 e graças à mobilização da sociedade civil e de lideranças indígenas, observou-se a ampliação do direito à proteção e ao usufruto das terras dos povos originários. No entanto,\n\n\"É muito comum nos depararmos com afirmações de que, no Brasil, 'há muita terra para pouco índio', geralmente acompanhadas de assertivas segundo as quais as populações indígenas e tradicionais são um 'entrave ao desenvolvimento'. A primeira questão a se colocar quanto a isso seria justamente a respeito da definição do modelo de desenvolvimento. Essas são certamente duas imagens cristalizadas cuja origem remonta às décadas de 1950-1970, quando vigorava um conceito de desenvolvimento associado ao nacional-desenvolvimentismo, e que têm voltado com muita força no atual contexto brasileiro, em meio a violentas disputas pelos territórios indígenas. [...] Por outro lado, a extensão das terras brasileiras que são propriedade particular de grandes produtores rurais abrange cerca de 20% do território nacional, repartidas em pouco mais de cem mil propriedades. [...] A renda do setor, que cresceu 13% em 2017, é a que, por anos, vem carregando o Produto Interno Bruto (PIB) brasileiro, correspondeu nos últimos 15 anos, em média, a 23% do PIB nacional (CEPEA, s.d). Em função desse modelo de desenvolvimento, voltado para a exportação de produtos primários, os povos indígenas continuam sendo considerados um 'empecilho' ao desenvolvimento, mas um desenvolvimento praticado de forma predatória, ao bem dos interesses particulares de poucos, e não do interesse comum.\"\n\nLOUREIRO, C. D. Direitos dos povos indígenas e desenvolvimento na Amazônia. Revista de Estudios Brasileños. Universidad de Salamanca, v. 6, n. 11, p. 56-57, 2019. Adaptado.\n\nLevando em conta o texto acima, a noção de que \"há muita terra para pouco índio\"",
      {"A": "justifica-se pela condescendência da legislação indigenista, própria da Constituição Federal de 1988, a qual, complacente com a ociosidade que marca as culturas indígenas no país, privilegia os povos originários, promovendo, assim, a concentração de terras e riquezas nas mãos de poucos indivíduos.",
       "B": "legitima-se pelo avanço do agronegócio no Brasil, uma vez que concorre para a ampliação das fronteiras agrícolas, na mesma medida em que contribui para a proteção do direito à terra e para a manutenção dos modos de vida dos povos originários.",
       "C": "relaciona-se com uma certa concepção de desenvolvimento, associada a um tipo de exploração predatória da terra, da qual decorre desacertadamente que o reconhecimento da propriedade indígena representaria um suposto entrave à economia sustentável do país.",
       "D": "sustenta-se numa premissa nacional-desenvolvimentista, que encontrou sua máxima expressão no período chamado de \"milagre econômico\", cuja atualização em nossos dias tem como principal objetivo a produção de riqueza e sua distribuição mais equânime, justa e igualitária.",
       "E": "fundamenta-se no reconhecimento da natureza conservacionista dos povos originários, que, por causa dessa característica, representam um obstáculo ao desenvolvimento sustentável do país."}, "C",
      "O texto liga a frase a um modelo de desenvolvimento predatório e voltado a poucos, e trata como falsa a ideia de que os povos indígenas seriam entrave. A alternativa C reproduz essa leitura.",
      {"A": "O texto não atribui à Constituição complacência nem às culturas indígenas ociosidade; quem concentra terra, segundo ele, são os grandes produtores (cerca de 20% do território).",
       "B": "O texto aponta o modelo agroexportador como fonte do conflito, e não como proteção dos povos originários.",
       "C": "Correta. A noção decorre de um modelo predatório de desenvolvimento e é apresentada como equivocada.",
       "D": "O texto não diz que o modelo atual distribui riqueza de forma equânime; diz que atende a interesses particulares de poucos.",
       "E": "O texto não trata a conservação como obstáculo ao desenvolvimento sustentável; a ideia de 'entrave' é a que ele critica."},
      "CF, arts. 231 e 232; Loureiro (2019)", "correlato"),
    q("manha", None, 9, "Etarismo e Estatuto da Pessoa Idosa",
      "Considere o texto sobre discriminação social no Brasil.\n\n\"Os idosos correspondem a quase 15% da população brasileira. Apesar das estatísticas de aumento da longevidade nos últimos tempos, eles ainda sofrem preconceito. Em meio às limitações no mercado de trabalho e estereótipos que ditam os locais, roupas e estilo de vida que devem ser adotados, essa parcela da população tem se mostrado cada vez mais ativa, revelando como a longevidade pode ser positiva. O tema ganhou repercussão no Brasil no início de 2023 após a divulgação de um vídeo em que estudantes de uma universidade particular debocham de uma colega de 40 anos. No vídeo, uma das estudantes ironiza: 'Gente, quiz do dia: como desmatricula um colega de sala?'. Logo na sequência, outra jovem responde: 'Mano, ela tem 40 anos já. Era para estar aposentada'. 'Realmente', concorda a terceira fazendo uma cara de deboche.\"\n\nDisponível em: https://www.cnnbrasil.com.br/saude/[...]. Acesso em: 26 fev. 2024.\n\nO tipo de discriminação social mencionado e a sua qualificação legal correspondem especificamente ao",
      {"A": "idadismo, previsto como delito na Constituição Federal.",
       "B": "etarismo, considerado como crime no Estatuto da Pessoa Idosa.",
       "C": "ageísmo, tratado como direito pela Constituição Federal.",
       "D": "racismo, concebido como contravenção no Código Penal.",
       "E": "capacitismo, considerado como delito no Estatuto da Pessoa Idosa."}, "B",
      "Etarismo (também chamado idadismo ou ageísmo) é a discriminação por idade. O Estatuto da Pessoa Idosa (Lei nº 10.741/2003) tipifica no art. 96 a discriminação da pessoa idosa, inclusive desdenhar, humilhar ou menosprezar, como crime. Observação: o Estatuto protege pessoas com 60 anos ou mais; a vítima do exemplo tinha 40, e a questão pede o tipo de discriminação e sua qualificação legal em geral.",
      {"A": "A Constituição veda preconceito de idade (art. 3º, IV), mas não define crime de idadismo; os tipos penais estão em lei.",
       "B": "Correta. Etarismo; crime previsto no Estatuto da Pessoa Idosa (art. 96).",
       "C": "Ageísmo é forma de discriminação, não um direito.",
       "D": "O caso é de idade, não de raça; e racismo é crime (Lei nº 7.716/1989), não contravenção.",
       "E": "Capacitismo é discriminação contra pessoa com deficiência, punida na Lei Brasileira de Inclusão (art. 88)."},
      "Lei nº 10.741/2003 (Estatuto da Pessoa Idosa), art. 96; CF, art. 3º, IV", "correlato"),
    q("manha", None, 15, "PNDH-3: eixos orientadores e diretrizes",
      "Um grupo de cidadãos pretende desenvolver atividades vinculadas aos direitos da pessoa humana, buscando aplicação prática dos conhecimentos teóricos que lhe foram ensinados em vários locais e com diversos níveis de abordagem. Nos termos do Decreto nº 7.037/2009, existem vários eixos e diretrizes que devem pautar o Programa Nacional de Direitos Humanos (PNDH 3).\n\nO fortalecimento dos Direitos Humanos como instrumento transversal das políticas públicas e de interação democrática é uma diretriz vinculada ao seguinte eixo orientador:",
      {"A": "Desenvolvimento e Transparência",
       "B": "Educação e Cultura nas Comunidades",
       "C": "Interação democrática entre Estado e sociedade civil",
       "D": "Segurança Pública e Acesso à Justiça",
       "E": "Universalizar direitos em contexto de desigualdade"}, "C",
      "No PNDH-3 (Decreto nº 7.037/2009), o Eixo Orientador I, Interação democrática entre Estado e sociedade civil, reúne as diretrizes 1 a 3; a diretriz 2 é o fortalecimento dos Direitos Humanos como instrumento transversal das políticas públicas e de interação democrática.",
      {"A": "O eixo II é 'Desenvolvimento e Direitos Humanos'; não há eixo 'Desenvolvimento e Transparência'.",
       "B": "O eixo V é 'Educação e Cultura em Direitos Humanos', com nome e conteúdo diferentes.",
       "C": "Correta. Eixo Orientador I, diretriz 2.",
       "D": "O eixo IV (segurança pública, acesso à justiça e combate à violência) não abriga essa diretriz.",
       "E": "O eixo III (universalizar direitos em um contexto de desigualdades) trata de direitos sociais e grupos vulneráveis, não dessa diretriz."},
      "Decreto nº 7.037/2009 (PNDH-3), Eixo Orientador I, diretriz 2", "correlato"),
    q("tarde", 4, 17, "Cotas raciais em concurso público: concorrência concomitante",
      "As políticas afirmativas têm como marco no Brasil a Lei de Cotas, que são reservas de vagas para determinados segmentos da população, como pessoas negras (pretas ou pardas), indígenas e pessoas com necessidades especiais.\n\nA respeito da legislação para questões étnico-raciais, é assegurada",
      {"A": "a reserva de cotas independentemente do número de vagas propostas para o cargo pleiteado no concurso.",
       "B": "a existência da cota de vagas mesmo sem constar esse número específico de vagas no edital.",
       "C": "a participação concomitantemente às vagas reservadas e às vagas destinadas à ampla concorrência, de acordo com a sua classificação.",
       "D": "a transferência da vaga para outro concurso caso essa vaga não seja preenchida por cotista.",
       "E": "a cota de 15% das vagas oferecidas nos concursos públicos para provimento de cargos efetivos e empregos públicos."}, "C",
      "Pela Lei nº 12.990/2014, vigente na prova de 2024, os candidatos negros concorrem ao mesmo tempo às vagas reservadas e às de ampla concorrência, conforme a classificação (art. 3º). A Lei nº 15.142/2025 revogou a Lei nº 12.990/2014 (ressalvados os concursos com edital anterior), elevou a reserva para 30%, incluiu indígenas e quilombolas e aplica a reserva a partir de 2 vagas; confira na nova lei a regra de concorrência concomitante.",
      {"A": "A reserva depende do número de vagas: 3 ou mais na Lei nº 12.990/2014; 2 ou mais na Lei nº 15.142/2025.",
       "B": "O edital deve especificar o total de vagas e as reservadas.",
       "C": "Correta. Concorrência concomitante às vagas reservadas e às de ampla concorrência.",
       "D": "A vaga reservada não preenchida reverte para a ampla concorrência no mesmo concurso, não para outro.",
       "E": "O percentual era de 20% na Lei nº 12.990/2014 e passou a 30% na Lei nº 15.142/2025; nunca 15%."},
      "Lei nº 12.990/2014, arts. 1º e 3º; Lei nº 15.142/2025", "edital_ba_2022"),
    q("tarde", 4, 26, "Mito da democracia racial (Lélia Gonzalez)",
      "O texto apresentado a seguir faz a crítica a uma percepção que atravessa o imaginário cultural brasileiro e marca, de forma profunda, a construção identitária de uma parcela da população brasileira, bem como as relações sociais no Brasil.\n\n\"É importante chamar a atenção para isso, porque o texto, de modo geral, é a reprodução do preconceito de não haver preconceito, como disse o Florestan Fernandes, e de tomar sempre os Estados Unidos como modelo: nos Estados Unidos é que tem racismo; aqui não tem, os negros mesmo dizem isso, e, sabemos, existe aí de montão. Portanto, essa cidadania a que estamos nos referindo aqui no decorrer destes debates, a cidadania do negro é uma cidadania estraçalhada, é uma cidadania dilacerada [...]\"\n\nGONZALES, L. A cidadania e a questão étnica. In: RIOS, F.; LIMA, M. (org). Por um feminismo afro-latino-americano: ensaios, intervenções e diálogos. Rio de Janeiro: Zahar, 2020. p. 232-241. Adaptado.\n\nA crítica citada se refere à ideia de",
      {"A": "benevolência do colonizador português",
       "B": "teoria do colonialismo subdesenvolvedor",
       "C": "mito do nativo preguiçoso",
       "D": "mito da democracia racial",
       "E": "complexo de vira-latas"}, "D",
      "O 'preconceito de não ter preconceito' (Florestan Fernandes) e a ideia de que 'aqui não tem racismo' descrevem o mito da democracia racial: a crença de que a mestiçagem teria produzido convivência harmônica entre as raças, o que oculta o racismo e as desigualdades.",
      {"A": "A suposta benevolência do colonizador é argumento associado ao mito, mas não é a ideia criticada no texto.",
       "B": "O texto não discute teoria econômica do colonialismo.",
       "C": "O texto trata da negação do racismo contra negros, não de estereótipo sobre indígenas.",
       "D": "Correta. Mito da democracia racial.",
       "E": "Complexo de vira-latas (Nelson Rodrigues) é o sentimento de inferioridade nacional, não a negação do racismo."},
      "Gonzalez (2020); Fernandes, A integração do negro na sociedade de classes", "correlato"),
    q("tarde", 5, 32, "Lei Maria da Penha: formas de violência",
      "Uma das expressões da desigualdade de gênero no Brasil é a violência doméstica e familiar contra a mulher, que constitui uma violação dos direitos humanos, manifestando-se de diferentes formas.\n\nA conduta que ofenda a integridade ou saúde corporal da mulher e a conduta que configure calúnia, difamação ou injúria são formas de violência doméstica e familiar contra a mulher denominadas, respectivamente, como violência",
      {"A": "física e violência moral", "B": "física e violência psicológica", "C": "sexual e violência moral",
       "D": "sexual e violência psicológica", "E": "sexual e violência patrimonial"}, "A",
      "Lei nº 11.340/2006, art. 7º: violência física é a conduta que ofenda a integridade ou saúde corporal (inciso I); violência moral é a conduta que configure calúnia, difamação ou injúria (inciso V).",
      {"A": "Correta. Física (art. 7º, I) e moral (art. 7º, V).",
       "B": "A violência psicológica (inciso II) envolve dano emocional, ameaça, humilhação, manipulação; calúnia, difamação e injúria são violência moral.",
       "C": "Ofensa à integridade corporal é violência física; a sexual (inciso III) envolve relação ou ato sexual não desejado.",
       "D": "Erra as duas classificações.",
       "E": "A patrimonial (inciso IV) é retenção, subtração ou destruição de bens e documentos."},
      "Lei nº 11.340/2006, art. 7º, I e V", "edital_ba_2022"),
    q("tarde", 5, 33, "Acesso à justiça dos povos indígenas: diálogo interétnico e intercultural",
      "Constitucionalmente, os povos indígenas podem ingressar em juízo para defenderem os seus direitos, mas ainda existem dificuldades no seu acesso à justiça. Uma das dificuldades acontece quando o julgamento dos conflitos, abrangendo os direitos indígenas, ocorre com pouca compreensão de tais direitos, da história dos povos indígenas, de suas culturas, práticas sociais e modos de vida. Nesse contexto, é importante acionar instrumentos de aproximação entre a atuação dos órgãos que integram o Sistema de Justiça, com as diferentes culturas e as variadas formas de compreensão da justiça e dos direitos, inclusive mediante a adoção de rotinas e procedimentos diferenciados para atender às especificidades socioculturais desses povos.\n\nEsses instrumentos, por definição, compõem a(o)",
      {"A": "comunicação intersubjetiva e intrassubjetiva", "B": "capacidade processual e postulatória",
       "C": "atuação conciliatória e homologatória", "D": "estudo etnológico e etnográfico",
       "E": "diálogo interétnico e intercultural"}, "E",
      "A Resolução CNJ nº 454/2022, que trata do acesso de pessoas e povos indígenas ao Judiciário, adota entre seus princípios o diálogo interétnico e intercultural: aproximar o sistema de justiça das diferentes culturas e formas de compreender a justiça, com rotinas e procedimentos diferenciados. A legitimidade dos índios para ingressar em juízo está no art. 232 da CF.",
      {"A": "Expressão genérica, sem relação com o instrumento descrito na norma.",
       "B": "A capacidade de estar em juízo é o ponto de partida (CF, art. 232), não o instrumento de aproximação cultural.",
       "C": "Conciliação e homologação são atos processuais, não o princípio descrito.",
       "D": "Estudos antropológicos podem apoiar o processo, mas o conceito definido no enunciado é o diálogo interétnico e intercultural.",
       "E": "Correta. Diálogo interétnico e intercultural (Resolução CNJ nº 454/2022)."},
      "Resolução CNJ nº 454/2022; CF, art. 232", "correlato"),
    q("tarde", 5, 34, "Quilombolas: autodefinição da comunidade",
      "A partir da promulgação da Constituição Federal de 1988, houve o reconhecimento da propriedade definitiva das terras aos grupos étnico-raciais que, mediante autoatribuição, possuem uma trajetória histórica própria, relações territoriais específicas e ancestralidade negra de resistência à opressão histórica sofrida no país desde a escravidão.\n\nA questão da consciência da identidade coletiva está presente na caracterização dos remanescentes das comunidades dos quilombos, que, em termos legais, é atestada por",
      {"A": "pesquisa genealógica das famílias", "B": "dados biográficos de cada indivíduo",
       "C": "autodefinição da própria comunidade", "D": "análise prosopográfica do grupo social",
       "E": "estudo antropológico da cultura do povo"}, "C",
      "Decreto nº 4.887/2003, art. 2º, § 1º: a caracterização dos remanescentes das comunidades dos quilombos é atestada mediante autodefinição da própria comunidade. O STF declarou o decreto constitucional na ADI 3239 (2018).",
      {"A": "A norma não exige genealogia.",
       "B": "O critério é coletivo, da comunidade, e não individual.",
       "C": "Correta. Autodefinição da própria comunidade.",
       "D": "Prosopografia (biografia coletiva) não é o critério legal.",
       "E": "Estudos antropológicos podem integrar o processo de titulação, mas a caracterização é atestada pela autodefinição."},
      "ADCT, art. 68; Decreto nº 4.887/2003, art. 2º, § 1º; STF, ADI 3239", "edital_ba_2022"),
    q("tarde", 5, 36, "Terras indígenas na Constituição",
      "No Brasil, os conflitos pela demarcação das terras indígenas se intensificaram a partir da segunda metade do século XX, com o avanço de atividades econômicas, como a agropecuária, o extrativismo vegetal, a mineração e o garimpo, ocasionando invasões nas terras indígenas para a exploração dos seus recursos naturais. Disso decorre a importância da demarcação e proteção das terras tradicionalmente ocupadas pelos povos indígenas, visando a preservar seus direitos originários.\n\nCom relação às terras tradicionalmente ocupadas e aos direitos dos povos indígenas sobre elas, a Constituição Federal de 1988 dispõe que essas terras são",
      {"A": "alienáveis e disponíveis, e os direitos sobre elas, prescritíveis",
       "B": "alienáveis e indisponíveis, e os direitos sobre elas, prescritíveis",
       "C": "alienáveis e disponíveis, e os direitos sobre elas, imprescritíveis",
       "D": "inalienáveis e disponíveis, e os direitos sobre elas, imprescritíveis",
       "E": "inalienáveis e indisponíveis, e os direitos sobre elas, imprescritíveis"}, "E",
      "CF, art. 231, § 4º: as terras tradicionalmente ocupadas pelos índios são inalienáveis e indisponíveis, e os direitos sobre elas, imprescritíveis. São bens da União (art. 20, XI), de posse permanente dos índios.",
      {"A": "Contraria as três qualidades do art. 231, § 4º.",
       "B": "As terras são inalienáveis e os direitos, imprescritíveis.",
       "C": "As terras são inalienáveis e indisponíveis.",
       "D": "As terras são indisponíveis.",
       "E": "Correta. Texto do art. 231, § 4º."},
      "CF, art. 231, § 4º, e art. 20, XI", "correlato"),
    q("tarde", 5, 38, "Convenção 169 da OIT: trabalhadores indígenas",
      "A Convenção nº 169 da Organização Internacional do Trabalho (OIT) sobre Povos Indígenas e Tribais dispõe que os governos deverão adotar, na legislação nacional e em cooperação com os povos interessados, medidas especiais para garantir aos trabalhadores pertencentes a esses povos uma proteção eficaz com relação à contratação e às condições de emprego, na medida em que não estejam protegidas eficazmente pela legislação aplicável aos trabalhadores em geral, bem como para evitar qualquer discriminação.\n\nAs medidas adotadas deverão garantir, particularmente, que os trabalhadores pertencentes a esses povos",
      {"A": "gozem com diferenciação da proteção conferida pela legislação e a prática nacionais a outros trabalhadores, devido ao seu direito consuetudinário.",
       "B": "não sejam submetidos a condições de trabalho perigosas nem expostos a substâncias tóxicas, com exceção dos trabalhadores sazonais e eventuais empregados na agricultura.",
       "C": "tenham acesso exclusivamente ao emprego de menor qualificação profissional, para garantir e ampliar sua inserção no mercado de trabalho.",
       "D": "não sejam submetidos a sistemas de contratação coercitivos e formas de trabalho forçado ou obrigatório, excluindo-se as formas de servidão por dívidas.",
       "E": "gozem da igualdade de oportunidade e de tratamento para homens e mulheres no emprego e de proteção contra o acossamento sexual."}, "E",
      "Convenção nº 169 da OIT, art. 20, item 3 (no Brasil, consolidada no Decreto nº 10.088/2019): as medidas devem garantir, entre outros pontos, que os trabalhadores desses povos gozem da igualdade de oportunidade e de tratamento para homens e mulheres no emprego e de proteção contra o acossamento sexual.",
      {"A": "A Convenção garante plena proteção da legislação, e não proteção 'com diferenciação'.",
       "B": "A proteção contra condições perigosas e substâncias tóxicas inclui os trabalhadores sazonais, eventuais e migrantes na agricultura; não os exclui.",
       "C": "A Convenção busca igualdade de acesso ao emprego, inclusive qualificado; 'exclusivamente menor qualificação' é discriminação.",
       "D": "A proibição de trabalho forçado inclui todas as formas de servidão por dívidas; não as exclui.",
       "E": "Correta. Igualdade de oportunidade e tratamento entre homens e mulheres e proteção contra o acossamento sexual."},
      "Convenção nº 169 da OIT, art. 20; Decreto nº 10.088/2019", "correlato"),
    q("tarde", 5, 44, "Interseccionalidade",
      "Os princípios e as práticas de diversidade, equidade, inclusão e acessibilidade (DEIA) estão cada vez mais presentes nos discursos acadêmicos, na pesquisa científica e na agenda das políticas públicas. Eles envolvem a discussão das dimensões das desigualdades, abordando aspectos étnicos, raciais, geracionais, sexuais, de gênero, classe, dentre outros, que interagem em níveis múltiplos e, muitas vezes, simultâneos. Tais princípios são permeados pela compreensão de que aspectos das identidades sociais e políticas se combinam para criar diferentes formas de discriminação e, também, de privilégios.\n\nEssa compreensão expressa uma perspectiva",
      {"A": "intersticial", "B": "intersetorial", "C": "intersubjetiva", "D": "interseccional", "E": "interdiscursiva"}, "D",
      "Interseccionalidade (conceito formulado por Kimberlé Crenshaw, 1989) é a análise de como raça, gênero, classe, idade e outras marcas se cruzam e produzem formas específicas de discriminação e de privilégio. No Estatuto da Igualdade Racial, a 'desigualdade de gênero e raça' (art. 1º, parágrafo único, III) aplica essa ideia às mulheres negras.",
      {"A": "Intersticial refere-se a interstícios, espaços intermediários; não é o conceito.",
       "B": "Intersetorial é a articulação entre setores de políticas públicas (saúde, educação, assistência).",
       "C": "Intersubjetiva diz respeito à relação entre sujeitos, não ao cruzamento de marcadores de desigualdade.",
       "D": "Correta. Perspectiva interseccional.",
       "E": "Interdiscursiva refere-se à relação entre discursos."},
      "Crenshaw (1989); Lei nº 12.288/2010, art. 1º, parágrafo único, III", "correlato"),
]


def validar(item):
    letras = sorted(item["options"])
    assert letras == ["A", "B", "C", "D", "E"], f"{item['id']}: alternativas {letras}"
    assert sorted(item["option_explanations"]) == letras, f"{item['id']}: justificativas incompletas"
    assert item["option_explanations"][item["correct"]].startswith("Correta"), f"{item['id']}: justificativa do gabarito"
    for letra, texto in item["option_explanations"].items():
        if letra != item["correct"]:
            assert not texto.startswith("Correta"), f"{item['id']}: alternativa {letra} marcada como correta"


def conferir_gabarito_oficial():
    with open(os.path.join(BASE, "dados", "cesgranrio_provas", "cnu2024_cadernos_unicos.json"), encoding="utf-8") as f:
        unicos = json.load(f)
    for item in QUESTOES:
        n = item["id"].rsplit("_", 1)[1]
        if "_manha_" in item["id"]:
            g = [c for c in unicos if c["turno"] == "manha" and "BLOCO 1 " in c["titulo"] + " " and "GABARITO 1" in c["titulo"]]
        else:
            bloco = int(item["id"].split("_tarde_b")[1].split("_")[0])
            g = [c for c in unicos if c["turno"] == "tarde" and f"BLOCO {bloco} " in c["titulo"] + " " and "GABARITO 1" in c["titulo"]]
        assert len(g) == 1, (item["id"], len(g))
        oficial = g[0]["respostas"][n]
        assert oficial == item["correct"], f"{item['id']}: {item['correct']} x oficial {oficial}"


def main():
    with open(ARQ, encoding="utf-8") as f:
        banco = json.load(f)
    backup = os.path.join(BASE, f"questions.backup_{date.today():%Y%m%d}_antes_lote_b12.json")
    if not os.path.exists(backup):
        shutil.copyfile(ARQ, backup)
    for item in QUESTOES:
        validar(item)
    conferir_gabarito_oficial()
    ids = [i["id"] for i in QUESTOES]
    assert len(ids) == len(set(ids))
    restantes = [x for x in banco if not str(x.get("id", "")).startswith(PREFIXO)]
    banco_novo = restantes + QUESTOES
    with open(ARQ, "w", encoding="utf-8") as f:
        json.dump(banco_novo, f, ensure_ascii=False, indent=2)
    print(f"Lote B12 (Igualdade, povos indígenas e direitos humanos): {len(QUESTOES)} questões (banco: {len(restantes)} -> {len(banco_novo)})")
    print(f"Backup: {os.path.basename(backup)}")


if __name__ == "__main__":
    main()
