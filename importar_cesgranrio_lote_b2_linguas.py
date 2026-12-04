"""Fase B, lote B2: questões reais de Língua Portuguesa e Língua Inglesa da Cesgranrio (BNDES 2024).

Fonte: BNDES, Seleção Pública Edital nº 01/2024 (Fundação Cesgranrio), prova objetiva da manhã de
13/10/2024, Conhecimentos Básicos comuns a todos os perfis de Analista (questões 21 a 35). Caderno e
"Gabarito Final, após avaliação dos recursos" baixados da página oficial do BNDES em 01/12/2026.

Português: entram 21, 22, 23, 24, 27, 28 e 30 (25, 26 e 29 já estão no lote piloto). Inglês: 31 a 35.
Os termos que o caderno destaca em negrito foram identificados pela fonte do PDF (Arial-BoldMT) e vão em
maiúsculas, com aviso no enunciado. Seguindo a convenção do lote piloto, a questão traz só os trechos do
texto-base de que precisa, citados literalmente e com a referência, e não o texto integral.

A Transpetro 2023 (nível superior) ficou fora: não há caderno nem gabarito em fonte oficial aberta
(só portal com login e sites de terceiros).

Uso: python importar_cesgranrio_lote_b2_linguas.py   (idempotente: substitui o lote se já existir)
"""
import json
import os
import shutil
import sys
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(BASE, "questions.json")
PREFIXO = "cesg_b2_bndes2024_basicos_"
URL_PAGINA = "https://www.bndes.gov.br/wps/portal/site/home/quem-somos/trabalhar-no-bndes/concursos-selecao-publica-2024"

PORTUGUES = dict(subject="Língua Portuguesa", category="general", cargos=["auditor_ti", "agente"], escopo="edital_ba_2022")
INGLES = dict(subject="Língua Inglesa", category="ti", cargos=["auditor_ti"], escopo="correlato")

REF_PT = ("KIFFER, Danielle. O consumo como forma de expressão e de pertencimento. Rio Pesquisa, ano 9, nº 39, "
          "junho de 2017 (adaptado no caderno da prova).")
REF_EN = ("Regeneration: Why businesses are moving beyond sustainability and thinking about regrowth. World Economic "
          "Forum, jun. 2024 (adaptado no caderno da prova).")


def contexto_pt(trechos):
    return "Texto-base: \"O consumo como forma de expressão e de pertencimento\" (" + REF_PT + ")\nTrechos:\n" + trechos


def contexto_en(trechos):
    return "Texto-base: \"Regeneration: Why businesses are moving beyond sustainability and thinking about regrowth\" (" + REF_EN + ")\n" + trechos


def q(numero, perfil, topic, question, options, correct, explanation, option_explanations, fundamento):
    item = {
        "id": f"{PREFIXO}{numero}",
        "topic": topic,
        "source": f"Cesgranrio - BNDES (2024) - Conhecimentos Básicos (comuns a todos os perfis de Analista), questão {numero}",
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
        "lote": "B2",
    }
    item.update(perfil)
    return item


QUESTOES = [
    # ------------------------------------------------------------------ Língua Portuguesa
    q(21, PORTUGUES, "Interpretação: relação entre ideias do texto",
      contexto_pt(
          "§1: \"Ele faz uma análise da expansão das lojas de departamentos no século XIX e explica como ocorreu a consolidação do consumo na modernidade. 'Os grandes magazines foram, de fato, a virada fundamental que reuniu diversas potencialidades para fazer do consumo um fenômeno central da nossa cultura', afirma o antropólogo.\"\n"
          "§2: \"De acordo com Rocha, passados mais de um século e meio desde a inauguração do primeiro grande magazine em Paris, diversas características desse modelo de negócios continuam atuantes na cultura de consumo que vivemos hoje. Por exemplo, as lojas de departamentos do século XIX impulsionaram inovações no comércio da época que permanecem no nosso cotidiano presente [...]. 'Esses empreendimentos contribuíram para dar forma ao sistema de consumo moderno.'\"\n"
          "§6: \"[...] muitos dos rituais e dos valores de hoje já eram partilhados, de certa maneira, naquela época e até antes dela.\"")
      + "\n\nAo longo do texto, estabelece-se uma relação entre os grandes magazines no século XIX e a consolidação do consumo na modernidade.\n\nEssa relação se baseia na ideia de que esses grandes magazines",
      {"A": "definiram grupos urbanos em função do poder aquisitivo dos consumidores.",
       "B": "inauguraram a compra e a venda de produtos como atividades de expressão de afeto.",
       "C": "conceberam espaços de venda como territórios de expressão de identidades individuais.",
       "D": "elaboraram uma nova cultura de venda definidora de práticas de consumo que perduram até hoje.",
       "E": "criaram o exibicionismo que se reproduziu em diversas práticas modernas e contemporâneas."},
      "D",
      "O texto apresenta os grandes magazines como a virada que deu forma ao sistema de consumo moderno: suas inovações de venda (vitrines, etiquetas de preço, datas promocionais, lojas como entretenimento) permanecem no cotidiano atual.",
      {"A": "Os grupos urbanos formados por gostos, estilos e poder aquisitivo são descritos como traço da vida moderna (§3), não como algo definido pelos magazines.",
       "B": "O texto diz que o consumo expressa afeto, mas não atribui aos magazines a inauguração desse sentido; ao contrário, afirma que muitos rituais e valores são até anteriores a eles (§6).",
       "C": "O texto não trata as lojas como territórios de expressão de identidades individuais; fala de sociabilidade e de pertencimento a grupos.",
       "D": "Correta. Os magazines criaram uma cultura de venda cujas práticas continuam atuantes no consumo de hoje (§1 e §2).",
       "E": "O texto liga as redes sociais a um prolongamento da 'vitrinização', mas mostra que a exibição de si (retratos e autorretratos) já existia antes (§6); os magazines não criaram o exibicionismo."},
      "Compreensão global e relação entre partes do texto"),

    q(22, PORTUGUES, "Interpretação: relações temporais no texto",
      contexto_pt(
          "§5: \"[...] todas essas publicações são um prolongamento da 'vitrinização' da vida social levada a efeito pelos grandes magazines do século XIX\".\n"
          "§6: \"Analisando o fenômeno do consumo desde a época da inauguração dos primeiros grandes magazines, no século XIX, Rocha afirma que, apesar do avanço tecnológico e da aceleração da globalização, muitos dos rituais e dos valores de hoje já eram partilhados, de certa maneira, naquela época e até antes dela. 'As técnicas e os veículos de comunicação mudaram, mas não certos hábitos, formas de expressão e de relacionamento.'\"\n"
          "§7: \"Quando perguntado sobre o futuro do nosso consumo, Rocha diz que, como antropólogo, seria inconsequente tentar predizer o que veremos ao longo dos próximos anos: 'Apesar da celeridade tecnológica, os processos de mudança cultural são bem mais lentos do que se imagina.'\"")
      + "\n\nNo texto, discute-se como as práticas de consumo definidas no passado se relacionam com as do presente e projetam, ao final, possibilidades para seu futuro.\n\nAcerca dessas relações temporais, no texto, afirma-se que as(os)",
      {"A": "redes sociais substituem hoje o lugar ocupado pelas lojas de departamentos no passado.",
       "B": "novas tecnologias devem gerar futuramente mudanças rápidas na cultura consumista de hoje.",
       "C": "experiências fundadas pelas lojas de departamentos se contrapõem às práticas de consumo contemporâneas.",
       "D": "rituais e os valores que baseiam o consumismo contemporâneo já existiam antes da criação das lojas de departamentos.",
       "E": "bens de consumo deixaram de ser prioridade em função da inserção das mídias digitais na vida cotidiana dos consumidores."},
      "D",
      "No §6, o antropólogo afirma que muitos rituais e valores de hoje já eram partilhados na época dos primeiros magazines e até antes dela.",
      {"A": "As redes sociais são um prolongamento da 'vitrinização' feita pelos magazines, não um substituto delas.",
       "B": "O texto diz o contrário: seria inconsequente prever o futuro, e a mudança cultural é mais lenta do que se imagina (§7).",
       "C": "O texto afirma a permanência, e não a oposição, entre as práticas criadas pelos magazines e as atuais.",
       "D": "Correta. \"muitos dos rituais e dos valores de hoje já eram partilhados, de certa maneira, naquela época e até antes dela\" (§6).",
       "E": "O texto não afirma que os bens de consumo perderam prioridade; as mídias digitais aparecem como vitrine do consumo."},
      "Compreensão de relações temporais e de causa no texto"),

    q(23, PORTUGUES, "Tempos verbais: valor do futuro do pretérito",
      "Texto-base: \"O consumo como forma de expressão e de pertencimento\" (" + REF_PT + ")\n\n"
      "Na passagem \"Rocha diz que, como antropólogo, SERIA inconsequente tentar predizer o que veremos ao longo dos próximos anos\" (parágrafo 7), o tempo verbal destacado em negrito (aqui em maiúsculas) expressa uma noção de",
      {"A": "possibilidade", "B": "permissão", "C": "obrigatoriedade", "D": "necessidade", "E": "compromisso"},
      "A",
      "\"Seria\" está no futuro do pretérito, tempo que exprime fato hipotético, possível sob uma condição implícita (se ele tentasse predizer). O valor é de possibilidade ou hipótese, com efeito de atenuação da afirmação.",
      {"A": "Correta. O futuro do pretérito apresenta a avaliação como hipótese: seria inconsequente, caso o fizesse.",
       "B": "Permissão se expressa por verbos ou locuções como \"poder\" ou \"ser permitido\", não pelo futuro do pretérito.",
       "C": "Obrigatoriedade exigiria formas como \"dever\" ou \"ter de\".",
       "D": "Necessidade se expressa por \"ser necessário\" ou \"precisar\", não pelo tempo verbal em si.",
       "E": "Compromisso supõe promessa ou engajamento futuro, valor que o futuro do pretérito não tem aqui."},
      "Valores dos tempos verbais: futuro do pretérito (hipótese, possibilidade, atenuação)"),

    q(24, PORTUGUES, "Organização temática e progressão do texto",
      contexto_pt(
          "§3: \"Para o antropólogo, na vida moderna, as pessoas são identificadas e se reúnem, em larga medida, de acordo com suas práticas de consumo. 'Fazemos parte de grupos urbanos que se formam de acordo com gostos, estilos e poder aquisitivo [...]'\"\n"
          "§4: \"O porquê disso pode ser resumido a uma só questão: a vontade de pertencer a um nicho social diferente. Não basta ser, é preciso ter, e, se possível, mostrar que tem.\"\n"
          "§5: \"Se consumir é importante para ser e se estabelecer na sociedade moderna, dispositivos que tornam isso particularmente evidente são as mídias sociais, que servem como vitrines das vivências e experimentações de cada um. [...] Retratos e selfies existem para o outro [...]\"")
      + "\n\nNa organização temática do texto, depois de explicar que as pessoas têm determinadas práticas de consumo devido à sua vontade de pertencer a um nicho social, desenvolve-se a ideia de que",
      {"A": "a exposição de produtos em vitrines foi uma inovação das lojas de departamentos do século XIX.",
       "B": "as mídias sociais servem como vitrines de vivências e experimentações de cada um, de modo que retratos e selfies existem para o outro.",
       "C": "as pessoas são o que consomem e também aquilo que deixam de consumir, de acordo com a lógica capitalista.",
       "D": "os modelos de negócios dos grandes magazines do século XIX continuam atuantes na cultura de consumo atual.",
       "E": "cada um de nós faz parte de grupos urbanos que se formam de acordo com gostos, estilos e poder aquisitivo."},
      "B",
      "A vontade de pertencer a um nicho social é explicada no §4; o parágrafo seguinte (§5) desenvolve a ideia das mídias sociais como vitrines das vivências de cada um.",
      {"A": "As vitrines como inovação dos magazines aparecem no §2, antes da explicação sobre o pertencimento.",
       "B": "Correta. O §5, que vem logo depois, trata das mídias sociais como vitrines e dos retratos e selfies feitos para o outro.",
       "C": "\"Você é o que você consome\" abre o texto (§1), antes da explicação sobre o pertencimento.",
       "D": "A permanência do modelo dos magazines é tratada no §2.",
       "E": "Os grupos urbanos aparecem no §3, antes do §4; não são o desenvolvimento posterior."},
      "Progressão temática e ordem de apresentação das ideias"),

    q(27, PORTUGUES, "Interpretação: relação entre afirmação e exemplo",
      contexto_pt(
          "§4: \"Não basta ser, é preciso ter, e, se possível, mostrar que tem.\"\n"
          "§5: \"Se consumir é importante para ser e se estabelecer na sociedade moderna, dispositivos que tornam isso particularmente evidente são as mídias sociais, que servem como vitrines das vivências e experimentações de cada um. [...] Retratos e selfies existem para o outro [...]\"")
      + "\n\nA afirmação \"Não basta ser, é preciso ter, e, se possível, mostrar que tem.\" (parágrafo 4) explica a valorização, na atualidade, da exposição por meio de",
      {"A": "criação de novos modelos de estratégias de negócios", "B": "idas às lojas como oportunidades de entretenimento",
       "C": "publicações nas redes sociais, como retratos e selfies", "D": "elaboração de vitrines atraentes nas lojas de departamentos",
       "E": "estabelecimento de espaços de sociabilidade em certas datas"},
      "C",
      "\"Mostrar que tem\" se concretiza, na atualidade, nas mídias sociais, vitrines das vivências de cada um, onde retratos e selfies existem para o outro.",
      {"A": "Novos modelos de negócio não são a forma atual de exposição pessoal tratada no trecho.",
       "B": "Transformar visitas às lojas em entretenimento é inovação dos magazines do século XIX (§2), não a exposição de si na atualidade.",
       "C": "Correta. As publicações nas redes sociais são o meio atual de \"mostrar que tem\".",
       "D": "Vitrines das lojas de departamentos são do século XIX e expõem produtos, não as pessoas.",
       "E": "Os espaços de sociabilidade e as datas especiais são legado dos magazines, não a exposição pessoal atual."},
      "Compreensão: relação entre afirmação geral e sua concretização no texto"),

    q(28, PORTUGUES, "Semântica: analogia construída por palavra do texto",
      contexto_pt(
          "§2: \"[...] as lojas de departamentos do século XIX impulsionaram inovações no comércio da época que permanecem no nosso cotidiano presente, tais como: a exposição dos produtos em vitrines [...]\"\n"
          "§5: \"[...] as mídias sociais, que servem como vitrines das vivências e experimentações de cada um. [...] Retratos e selfies existem para o outro e, em certo sentido, todas essas publicações são um prolongamento da 'vitrinização' da vida social levada a efeito pelos grandes magazines do século XIX\".")
      + "\n\nNa defesa da tese a respeito da cultura de consumo, a palavra \"vitrinização\" (parágrafo 5) estabelece, no texto, uma analogia entre",
      {"A": "datas comemorativas e visitas às lojas", "B": "celeridade tecnológica e mudança cultural",
       "C": "grupos urbanos e inovações comerciais", "D": "redes sociais e grandes magazines do século XIX",
       "E": "felicidade da vida real e compartilhamento de fotos"},
      "D",
      "A palavra liga as vitrines dos grandes magazines do século XIX às redes sociais, descritas como vitrines das vivências de cada um: as publicações prolongam a \"vitrinização\" da vida social iniciada pelos magazines.",
      {"A": "Datas comemorativas e visitas às lojas são ambas inovações dos magazines; a palavra não compara uma com a outra.",
       "B": "Celeridade tecnológica e mudança cultural aparecem no §7, sem relação com \"vitrinização\".",
       "C": "Grupos urbanos (§3) e inovações comerciais (§2) não são os termos da analogia.",
       "D": "Correta. Redes sociais como vitrines e magazines do século XIX como origem da \"vitrinização\" da vida social.",
       "E": "O contraste entre a vida real e a felicidade exibida é mencionado, mas a analogia de \"vitrinização\" é entre redes sociais e magazines."},
      "Semântica e argumentação: analogia e construção da tese"),

    q(30, PORTUGUES, "Coesão referencial: identificação do referente",
      "Texto-base: \"O consumo como forma de expressão e de pertencimento\" (" + REF_PT + ")\n\n"
      "No texto, o referente do termo em destaque (em negrito no caderno; aqui em maiúsculas) está corretamente explicitado entre colchetes no",
      {"A": "primeiro parágrafo: \"Quem faz essa afirmação é o antropólogo Everardo Rocha, QUE, há cerca de 40 anos, estuda a Antropologia do Consumo e da Mídia\" [afirmação]",
       "B": "primeiro parágrafo: \"Em SEU livro 'O Paraíso do Consumo: Émile Zola, a magia e os grandes magazines', Rocha avalia os impactos socioculturais do principal personagem do livro\" [Émile Zola]",
       "C": "primeiro parágrafo: \"'Os grandes magazines foram, de fato, a virada fundamental QUE reuniu diversas potencialidades para fazer do consumo um fenômeno central da nossa cultura'\" [os grandes magazines]",
       "D": "segundo parágrafo: \"as lojas de departamentos do século XIX impulsionaram inovações no comércio da época QUE permanecem no nosso cotidiano presente\" [comércio da época]",
       "E": "quinto parágrafo: \"Em conjunto, as fotos e status compartilhados devem significar aquilo QUE, em sociedade, geralmente se considera adequado e interessante\" [aquilo]"},
      "E",
      "O pronome relativo retoma o termo imediatamente anterior que ele qualifica: em E, \"que\" retoma \"aquilo\". Nas demais, o referente indicado entre colchetes está errado.",
      {"A": "\"que\" retoma \"o antropólogo Everardo Rocha\" (é ele quem estuda), não \"afirmação\".",
       "B": "\"seu\" refere-se a Rocha, autor do livro, e não a Émile Zola, que é parte do título.",
       "C": "\"que\" retoma \"a virada fundamental\" (foi a virada que reuniu potencialidades), não \"os grandes magazines\".",
       "D": "\"que\" retoma \"inovações\" (são as inovações que permanecem), não \"comércio da época\".",
       "E": "Correta. \"aquilo que [...] se considera adequado e interessante\": o relativo retoma \"aquilo\"."},
      "Coesão referencial: pronomes relativos e possessivos"),

    # ------------------------------------------------------------------ Língua Inglesa
    q(31, INGLES, "Reading comprehension: main purpose of the text",
      contexto_en(
          "Summary of the text structure: §1 says that \"sustainability is out, regeneration is in\" and that regeneration \"goes beyond sustainability by creating a deeper and wider socioeconomic impact\"; §2 contrasts sustainable brands, which \"strive to just do less harm\", with regenerative businesses, which \"fight to do more good to society and the planet\"; §3 to §7 give examples of companies and initiatives in Brazil (Natura and the murumuru butter), Japan (Meiji Yasuda), food and apparel makers investing in regenerative agriculture, and the US (Reimagine Appalachia); §8 concludes that \"it is time that businesses think and act beyond sustainability\".")
      + "\n\nThe main purpose of the text is to",
      {"A": "repudiate current criticism to sustainability carried out by the actions of several well-known companies in South America and in Asia.",
       "B": "introduce a promising theory to address climate change concerns that hasn't been put to practice so far, in hopes that major companies and brands will apply it.",
       "C": "inform about a new trend among businesses around the world that have striven to produce a more meaningful socioeconomic and environmental impact.",
       "D": "disavow worldwide firms' defense of unnecessary carbon emissions in order to produce socioeconomic growth, in spite of environmental damage.",
       "E": "explain that regenerative brands act in diametrical opposition to sustainable ones, since the concept of regeneration presupposes environmental damage."},
      "C",
      "O texto apresenta a regeneração como tendência empresarial que vai além da sustentabilidade e ilustra com empresas de vários países que buscam impacto socioeconômico e ambiental maior.",
      {"A": "O texto não rebate críticas à sustentabilidade; ele diz que a regeneração vai além dela.",
       "B": "A ideia já está em prática: o texto dá exemplos de empresas que a aplicam (Natura, Meiji Yasuda, Danone e outras).",
       "C": "Correta. Informa uma nova tendência (regeneração) entre empresas do mundo todo, que buscam impacto socioeconômico e ambiental mais profundo.",
       "D": "O texto não trata de defesa de emissões de carbono pelas empresas.",
       "E": "Regeneração vai além da sustentabilidade, não é o oposto dela, e não pressupõe dano ambiental."},
      "Reading comprehension: main idea and purpose"),

    q(32, INGLES, "Word formation: comparative suffix -er",
      contexto_en("§1: \"Regeneration goes beyond sustainability by creating a deeper and wider socioeconomic impact.\"")
      + "\n\nIn the sentence of paragraph 1 \"Regeneration goes beyond sustainability by creating a deeper and wider socioeconomic impact.\", the words \"deeper\" and \"wider\" (in bold in the original booklet) are formed by the addition of a suffix.\n\nThe same suffix is found in",
      {"A": "delay", "B": "water", "C": "together", "D": "stronger", "E": "wired"},
      "D",
      "\"Deeper\" e \"wider\" são comparativos de superioridade formados pelo sufixo -er (deep + er, wide + r). \"Stronger\" (strong + er) tem o mesmo sufixo.",
      {"A": "\"Delay\" é palavra simples; não há sufixo comparativo.",
       "B": "Em \"water\", o \"-er\" faz parte da própria palavra; não é sufixo acrescentado a um adjetivo.",
       "C": "\"Together\" não é comparativo; o \"-er\" final não é sufixo de grau.",
       "D": "Correta. strong + -er = stronger, comparativo de superioridade como deeper e wider.",
       "E": "\"Wired\" tem o sufixo -ed (particípio/adjetivo), não -er."},
      "Formação de palavras em inglês: sufixo comparativo -er"),

    q(33, INGLES, "Vocabulary in context: adverb",
      contexto_en("§2: \"Specifically, regenerative firms seek to boost the health and vitality of people, places and the planet simultaneously in a synergistic manner.\"")
      + "\n\nIn the fragment of paragraph 2 \"regenerative firms seek to boost the health and vitality of people, places and the planet simultaneously\", the term \"simultaneously\" means",
      {"A": "at the same time", "B": "with different methods", "C": "during asymmetric periods", "D": "in specific opportunities", "E": "on a daily basis"},
      "A",
      "\"Simultaneously\" significa ao mesmo tempo, sentido reforçado por \"in a synergistic manner\": as empresas buscam beneficiar pessoas, lugares e planeta juntos.",
      {"A": "Correta. Simultaneously = at the same time.",
       "B": "\"Com métodos diferentes\" não é o sentido do advérbio.",
       "C": "\"Em períodos assimétricos\" contradiz a ideia de simultaneidade.",
       "D": "\"Em oportunidades específicas\" indicaria ocasiões pontuais, não simultaneidade.",
       "E": "\"Diariamente\" (on a daily basis) indica frequência, não simultaneidade."},
      "Vocabulário em contexto"),

    q(34, INGLES, "Reference: possessive pronoun",
      contexto_en("§3: \"The murumuru is a palm tree that grows in the Amazon forest. The Amazon's indigenous peoples chop this palm tree down and use its wood to produce and sell items such as brooms.\"")
      + "\n\nIn the section of paragraph 3 \"The Amazon's indigenous peoples chop this palm tree down and use its wood to produce and sell items such as brooms.\", the pronoun \"its\" refers to",
      {"A": "brooms", "B": "items", "C": "chop", "D": "palm tree", "E": "indigenous peoples"},
      "D",
      "\"Its\" é possessivo singular de terceira pessoa para coisas: a madeira é da palmeira (this palm tree).",
      {"A": "\"Brooms\" é plural e é o produto feito com a madeira, não o dono dela.",
       "B": "\"Items\" é plural; exigiria \"their\".",
       "C": "\"Chop\" é verbo; pronome possessivo não retoma verbo.",
       "D": "Correta. its wood = the palm tree's wood.",
       "E": "\"Indigenous peoples\" é plural; o possessivo seria \"their\"."},
      "Coesão referencial em inglês: pronomes possessivos"),

    q(35, INGLES, "Cohesion: discourse markers",
      contexto_en("§7: \"By joining these initiatives, businesses can accelerate their own transition to a regenerative model. For instance, Reimagine Appalachia (RI) is a multi-stakeholder coalition that aims to revitalize abandoned coal mines and restore the natural ecosystems in Appalachia.\"")
      + "\n\nIn the fragment of paragraph 7 \"For instance, Reimagine Appalachia (RI) is a multi-stakeholder coalition that aims to revitalize abandoned coal mines and restore the natural ecosystems in Appalachia\", the term \"for instance\" establishes cohesion by means of indicating a/an",
      {"A": "result", "B": "example", "C": "opposition", "D": "condition", "E": "purpose"},
      "B",
      "\"For instance\" equivale a \"for example\": introduz um exemplo da afirmação anterior (iniciativas de desenvolvimento local que as empresas podem integrar).",
      {"A": "Resultado seria introduzido por marcadores como \"therefore\" ou \"as a result\".",
       "B": "Correta. For instance = for example.",
       "C": "Oposição exigiria \"however\" ou \"but\".",
       "D": "Condição exigiria \"if\" ou \"unless\".",
       "E": "Finalidade exigiria \"in order to\" ou \"so that\"."},
      "Marcadores discursivos em inglês"),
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
    """Compara cada gabarito com o gabarito final oficial (Conhecimentos Básicos, 1 a 35)."""
    sys.path.insert(0, os.path.join(BASE, "dados", "cesgranrio_provas"))
    from analise_gabaritos_cesgranrio import segmentos_bndes
    segs, _ = segmentos_bndes()
    assert segs[0]["nome"].startswith("Conhecimentos Básicos"), segs[0]["nome"]
    oficial = {i + 1: r for i, r in enumerate(segs[0]["respostas"])}
    for item in QUESTOES:
        n = int(item["id"].rsplit("_", 1)[1])
        assert oficial[n] == item["correct"], f"{item['id']}: gabarito {item['correct']} x oficial {oficial[n]}"


def main():
    with open(ARQ, encoding="utf-8") as f:
        banco = json.load(f)
    backup = os.path.join(BASE, f"questions.backup_{date.today():%Y%m%d}_antes_lote_b2.json")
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
    print(f"Lote B2 (Português e Inglês, BNDES 2024): {len(QUESTOES)} questões (banco: {len(restantes)} -> {len(banco_novo)})")
    print(f"Backup: {os.path.basename(backup)}")


if __name__ == "__main__":
    main()
