"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Direito Constitucional.

1. Correções da releitura de 03/12/2026: imunidade recíproca restrita a estatais "em monopólio" (o STF a
   reconhece à ECT também em atividades concorrenciais e a nega à mista com ações em bolsa, Tema 508); Súmula
   Vinculante 57 com "suportes magnéticos"; imunidade musical incompleta; redação da imunidade religiosa após a
   EC 132/2023; repasse do ICMS aos municípios (os 35% seguem lei estadual, com mínimo de 10 pontos por educação);
   regra antiga "75%/25%"; Imposto Seletivo fora da base do IBS e da CBS (integra, art. 153, § 6º, IV); "teto de
   referência" do IBS; instâncias do contencioso do IBS (LC nº 227/2026); lista incompleta de matérias vedadas a
   medida provisória; ADC "contra" lei; Governador do DF fora dos legitimados; exceções de anterioridade da
   CIDE e do ICMS sobre combustíveis sem a palavra "restabelecimento"; "Cláusula de Barreira" para medidas
   provisórias; mnemônico chulo; "crucial", "no que tange"; armadilhas atribuídas à FGV e ao CEBRASPE; exclamações
   e caixa alta em dicas; "alta probabilidade de cobrança" sem fonte.
2. Acréscimos: Tema 225 nos estados (ADI 2859); igualdade na jurisprudência do STF (CNU 2024, manhã, 1);
   terceirização e livre iniciativa (BNDES 2024, Direito, 49); emissão de moeda pelo BCB (43). Seções novas 13
   (separação de poderes, sistema de governo e Poder Legislativo: CNU 2024, manhã, 2, 3 e 12; BNDES 2024, Direito,
   51, 52 e 61), 14 ("Como a Cesgranrio cobra", 9 questões reais) e 15 (referências, que a apostila não tinha).
Idempotente. Relatório: dados/auditoria_apostilas/39_constitucional_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_39_constitucional_cesgranrio.py
"""
import json
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261203_antes_constitucional.json")
with open(ARQ, encoding="utf-8") as f:
    dados = json.load(f)
ap = next(a for a in dados if a["title"] == "Manual: Direito Constitucional")
S = ap["sections"]

if any(s["title"].startswith("14. Como a Cesgranrio") for s in S):
    print("Apostila de Direito Constitucional já atualizada para a Cesgranrio; nada a fazer.")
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


# ------------------------------------------------------------ 1. dica e livre iniciativa
s1 = sec("1. Teoria Geral")
s1["tip"][0] = "Fundamentos, Objetivos e Princípios"
s1["bullets"].append([
    "Livre Iniciativa e Terceirização",
    "Os valores sociais do trabalho e da livre iniciativa (art. 1º, IV) e a livre iniciativa e a livre concorrência da ordem econômica (art. 170) "
    "fundamentaram a decisão do STF que julgou lícita a terceirização de atividade-meio ou de atividade-fim, mantida a responsabilidade "
    "subsidiária da contratante (ADPF 324 e Tema 725). Cobrado na questão 49 do BNDES 2024 (Direito)."])

# ------------------------------------------------------------ 2. jargão, Tema 225 nos estados, igualdade
s2 = sec("2. Direitos e Garantias")
s2["content"] = trocar(s2["content"], "em especial no que tange à inviolabilidade", "em especial quanto à inviolabilidade")
b = bul(s2, "Transferência de Sigilo Bancário")
b[1] = b[1] + (" Nas ações diretas sobre o mesmo tema (como a ADI 2859), o STF condicionou o uso por Estados e Municípios à regulamentação "
               "local, com garantias equivalentes às do Decreto federal nº 3.724/2001 (processo instaurado, notificação do contribuinte, sigilo "
               "dos dados e controle de acesso).")
s2["bullets"].append([
    "Igualdade na Jurisprudência do STF",
    "A questão 1 da manhã do CNU 2024 reuniu cinco decisões: separar presos provisórios pelo diploma de curso superior fere a igualdade (ADPF "
    "334, 2023, gabarito); o trabalho do preso pode ser pago abaixo do salário mínimo (ADPF 336, 2021); o Judiciário não aumenta vencimentos "
    "com base na isonomia (Súmula Vinculante 37); a união homoafetiva tem o regime da união estável (ADI 4277 e ADPF 132, 2011); a reserva de "
    "recursos para candidaturas femininas é ação afirmativa definida pelo STF (ADI 5617) e pela lei, e não critério livre do partido."])

# ------------------------------------------------------------ 4. emissão de moeda e dica
s4 = sec("4. Organização Político")
b = bul(s4, "Competências Exclusivas da União")
b[1] = b[1] + (" A competência para emitir moeda é exercida exclusivamente pelo Banco Central (art. 164). Por isso o STF não viu ofensa ao "
               "regime de emissão de moeda na lei que permite ao BCB comprar papel-moeda e moeda metálica de fornecedores estrangeiros, além "
               "da Casa da Moeda (BNDES 2024, Direito, 43).")
s4["tip"] = ["Competência Concorrente (Art. 24, I)",
             "Direito tributário, financeiro, penitenciário, econômico e urbanístico são de competência legislativa concorrente da União, dos "
             "Estados e do Distrito Federal; a União edita normas gerais. Municípios não constam do art. 24, mas suplementam a legislação no "
             "interesse local (art. 30, II)."]

# ------------------------------------------------------------ 6. MP, ADC, legitimados
s6 = sec("6. Organização dos Poderes")
b = bul(s6, "Processo Legislativo Constitucional")
b[1] = trocar(b[1], "Medidas Provisórias (requisitos de relevância e urgência, vedadas em matéria penal, processual e orçamentária)",
              "Medidas Provisórias (requisitos de relevância e urgência; vedadas, entre outras, em matéria de nacionalidade, cidadania, direitos "
              "políticos, partidos e direito eleitoral, direito penal, processual penal e processual civil, organização do Judiciário e do "
              "Ministério Público, planos plurianuais, diretrizes orçamentárias, orçamento e créditos adicionais, ressalvados os extraordinários, "
              "matéria reservada a lei complementar e confisco de bens, art. 62, § 1º)")
b = bul(s6, "Controle Concentrado")
b[1] = trocar(b[1], "Ação Declaratória de Constitucionalidade (ADC - contra lei federal com controvérsia judicial relevante)",
              "Ação Declaratória de Constitucionalidade (ADC, para confirmar a constitucionalidade de lei ou ato normativo federal, com "
              "controvérsia judicial relevante)")
b = bul(s6, "Legitimados")
b[1] = trocar(b[1], "Presidente da República, Procurador-Geral da República e Governadores de Estado;",
              "Presidente da República, Procurador-Geral da República e Governadores de Estado e do Distrito Federal;")

# ------------------------------------------------------------ 7. combustíveis e dica
s7 = sec("7. Sistema Tributário")
b = bul(s7, "Exceções à Anterioridade")
b[1] = trocar(b[1], "IPI, Contribuições Sociais da Seguridade Social (Art. 195, § 6º), CIDE-Combustíveis e ICMS-Combustíveis.",
              "IPI, Contribuições Sociais da Seguridade Social (Art. 195, § 6º) e o restabelecimento de alíquotas da CIDE-Combustíveis e do "
              "ICMS monofásico sobre combustíveis.")
s7["tip"] = ["Quadro das Exceções às Anterioridades",
             "Imediatos: II, IE, IOF, imposto extraordinário e empréstimo compulsório de guerra ou calamidade. Só 90 dias: IPI e contribuições da "
             "seguridade. Só o ano seguinte: IR e base de cálculo do IPVA e do IPTU. A apostila de Direito Tributário (seção 12) traz o mesmo quadro."]

# ------------------------------------------------------------ 8. imunidades
s8 = sec("8. Imunidades")
b = bul(s8, "Imunidade Recíproca")
b[1] = trocar(b[1], "Extensiva às Autarquias e Fundações Públicas vinculadas às suas finalidades essenciais e às Empresas Estatais prestadoras de serviços públicos exclusivos em regime de monopólio (ex: Correios - ECT e Infraero). Não se aplica a estatais exploradoras de atividade econômica em concorrência (ex: Petrobras, Banco do Brasil).",
              "Extensiva às autarquias e fundações públicas, nas finalidades essenciais (art. 150, § 2º). O STF a estende a empresas estatais que "
              "prestam serviço público, como a ECT, que tem imunidade inclusive em atividades exercidas em concorrência (por exemplo, ISS sobre "
              "serviços não postais e ICMS sobre transporte de encomendas), e a Infraero. Não alcança estatal que explora atividade econômica em "
              "concorrência nem sociedade de economia mista com ações negociadas em bolsa e voltada a remunerar acionistas (Tema 508).")
b = bul(s8, "Imunidade Religiosa")
b[1] = trocar(b[1], "Veda a cobrança de impostos sobre templos de qualquer culto,",
              "Veda impostos sobre entidades religiosas e templos de qualquer culto, inclusive suas organizações assistenciais e beneficentes "
              "(redação da EC 132/2023),")
b = bul(s8, "Imunidade Cultural")
b[1] = trocar(b[1], "A Súmula Vinculante nº 57 do STF estendeu a imunidade aos livros eletrônicos (e-books), suportes magnéticos e aparelhos leitores exclusivos (e-readers).",
              "A Súmula Vinculante nº 57 do STF estendeu a imunidade ao livro eletrônico (e-book) e aos suportes usados exclusivamente para fixá-lo, "
              "como os leitores de livros eletrônicos (e-readers), ainda que tenham funções acessórias.")
b = bul(s8, "Imunidade Musical")
b[1] = trocar(b[1], "contendo obras de autores brasileiros.",
              "contendo obras musicais ou literomusicais de autores brasileiros ou obras em geral interpretadas por artistas brasileiros, e os "
              "suportes materiais ou arquivos digitais que os contenham, salvo na etapa de replicação industrial de mídias ópticas (EC 75/2013).")
s8["tip"] = ["Imunidade Alcança Impostos",
             "As imunidades do art. 150, VI, alcançam só impostos; não afastam taxas (coleta de lixo, fiscalização) nem contribuições de melhoria."]

# ------------------------------------------------------------ 9. ICMS aos municípios
s9 = sec("9. Repartição")
b = bul(s9, "Repartição de Receitas dos Estados para os Municípios")
b[1] = trocar(b[1], "(dos quais pelo menos 65% distribuídos na proporção do Valor Adicionado Fiscal e até 35% com base em indicadores de melhoria de aprendizagem e equidade na educação básica).",
              "(dos quais no mínimo 65% na proporção do valor adicionado nas operações realizadas no território do município e até 35% conforme "
              "lei estadual, com no mínimo 10 pontos percentuais distribuídos por indicadores de melhoria da aprendizagem e de aumento da "
              "equidade, EC 108/2020).")
s9["tip"] = ["EC nº 108/2020 e o ICMS Educação",
             "Antes da EC 108/2020, eram três quartos, no mínimo, pelo valor adicionado e até um quarto por lei estadual. Depois, 65% no mínimo "
             "pelo valor adicionado e até 35% por lei estadual, dos quais pelo menos 10 pontos por indicadores educacionais."]

# ------------------------------------------------------------ 10. base do IBS e alíquota
s10 = sec("10. A Reforma Tributária")
b = bul(s10, "Princípio da Não Cumulatividade Plena")
b[1] = trocar(b[1], "o próprio IBS, a CBS, o Imposto Seletivo e o ICMS/ISS residuais não integram a base de cálculo desses novos tributos, ao contrário do ICMS atual, calculado 'por dentro'.",
              "o IBS e a CBS não integram a própria base de cálculo nem a um do outro, ao contrário do ICMS atual, calculado 'por dentro'. O "
              "Imposto Seletivo, ao contrário, integra a base do IBS e da CBS (art. 153, § 6º, IV).")
s10["tip"] = ["Alíquota Própria de Cada Ente",
              "Cada Estado, o Distrito Federal e cada Município fixam por lei a própria alíquota do IBS. A alíquota de referência, fixada por "
              "resolução do Senado, vale para o ente que não fixar a sua; não é teto. A arrecadação vai para o local de destino do consumo."]

# ------------------------------------------------------------ 11. contencioso do IBS
s11 = sec("11. Aprofundamento")
s11["content"] = trocar(s11["content"], "Dois temas de alta probabilidade de cobrança completam", "Dois temas completam")
b = bul(s11, "Estrutura do Contencioso Administrativo do IBS")
b[1] = ("Três instâncias no Comitê Gestor: 1ª, 27 câmaras de julgamento (uma por Estado e pelo Distrito Federal), compostas por servidores "
        "estaduais e municipais; 2ª, 27 câmaras recursais, paritárias, com representantes dos contribuintes; 3ª, a Câmara Superior do IBS, que "
        "uniformiza a jurisprudência. Câmaras com muitos processos podem se dividir em turmas. A Câmara Nacional de Integração do Contencioso "
        "Administrativo do IBS e da CBS, com 4 representantes do CARF, 4 do Comitê Gestor e 4 dos contribuintes, uniformiza a interpretação "
        "entre o IBS (Comitê Gestor) e a CBS (CARF).")
s11["tip"] = ["Quórum da Modulação",
              "A modulação de efeitos no controle concentrado exige dois terços dos ministros do STF (8 de 11), quórum maior que a maioria "
              "absoluta (6 de 11) exigida para declarar a inconstitucionalidade."]

# ------------------------------------------------------------ 12. armadilhas
s12 = sec("12. As 10 Grandes Armadilhas")
s12["title"] = "12. As 10 Grandes Armadilhas de Direito Constitucional"
b = bul(s12, "Pegadinha 3")
b[1] = ("Aplica-se à ECT, inclusive em atividades exercidas em concorrência, mas não se aplica a estatais que exploram atividade econômica em "
        "mercado concorrencial nem a sociedade de economia mista com ações em bolsa e voltada ao lucro (Tema 508).")
b = bul(s12, "Pegadinha 6")
b[0] = "Pegadinha 6: Matérias Vedadas a Medida Provisória"
b[1] = b[1] + " A lista completa está no art. 62, § 1º (seção 6)."
s12["tip"] = ["Síntese Final",
              "O Fisco tem acesso a dados bancários sem ordem judicial (Tema 225), mas não entra em domicílio sem ordem judicial e de dia; e a "
              "imunidade tributária alcança impostos, não taxas."]

# ------------------------------------------------------------ 13. Poderes, governo, Legislativo
S.append({
    "title": "13. Separação de Poderes, Sistema de Governo e Poder Legislativo",
    "content": "Tema em que caem 6 das 9 questões reais da Cesgranrio sobre Direito Constitucional no banco (CNU 2024, manhã, 2, 3 e 12; "
               "BNDES 2024, Direito, 51, 52 e 61).",
    "bullets": [
        ["Controle Judicial e Separação de Poderes",
         "O Judiciário pode intervir em políticas públicas de direitos fundamentais quando há ausência ou deficiência grave do serviço, sem "
         "ofender a separação de poderes; em regra, aponta a finalidade e deixa à Administração a escolha dos meios (Tema 698, gabarito da "
         "questão 2 do CNU). A interpretação de normas regimentais das Casas Legislativas é interna corporis, sem controle judicial, salvo "
         "ofensa direta à Constituição (Tema 1120). CPIs estaduais podem quebrar sigilo bancário (ACO 730). Sanções políticas para cobrar "
         "tributo são vedadas e controláveis pelo Judiciário (Súmulas 70, 323 e 547 do STF)."],
        ["Sistema de Governo",
         "O Brasil é presidencialista desde 1889, com o intervalo parlamentarista de 1961 a 1963. A ciência política chama o modelo atual de "
         "presidencialismo de coalizão (Abranches, 1988): o presidente governa com uma base de vários partidos no Congresso, porque o sistema "
         "proporcional e o número de partidos raramente dão maioria ao partido do presidente (questão 3 do CNU)."],
        ["Câmara dos Deputados e Senado Federal",
         "Câmara: representantes do povo, eleitos pelo sistema proporcional, em número proporcional à população, de 8 a 70 por Estado e pelo DF, "
         "mandato de 4 anos (art. 45; questão 12 do CNU). Senado: representantes dos Estados e do DF, 3 por unidade, eleitos pelo princípio "
         "majoritário, mandato de 8 anos, renovação alternada de um terço e dois terços a cada 4 anos (art. 46)."],
        ["Competências Privativas do Senado (Art. 52)",
         "Entre elas: processar e julgar o Presidente nos crimes de responsabilidade; aprovar ministros do TCU indicados pelo Presidente, "
         "presidente e diretores do Banco Central e o Procurador-Geral da República; autorizar operações externas de natureza financeira de "
         "interesse da União, dos Estados, do DF, dos Territórios e dos Municípios (inciso V; BNDES 2024, Direito, 51); fixar limites globais "
         "da dívida consolidada; e suspender lei declarada inconstitucional pelo STF em controle difuso (inciso X)."],
        ["Iniciativa de Leis e Criação de Despesa",
         "O art. 61, § 1º, reserva ao Presidente (e, por simetria, ao Governador e ao Prefeito) a iniciativa de leis sobre estrutura e atribuições "
         "de órgãos do Executivo e regime jurídico de servidores. Lei de iniciativa parlamentar que cria despesa, mas não trata desses temas, é "
         "válida (Tema 917; BNDES 2024, Direito, 61, lei estadual de distribuição gratuita de protetor solar)."],
        ["Leis Orçamentárias (Art. 165)",
         "Plano plurianual: diretrizes, objetivos e metas para despesas de capital e programas de duração continuada. Lei de diretrizes "
         "orçamentárias: metas e prioridades, orientação da lei orçamentária anual, alterações na legislação tributária e política de aplicação "
         "das agências financeiras oficiais de fomento (§ 2º; BNDES 2024, Direito, 52). Lei orçamentária anual: orçamentos fiscal, de "
         "investimento das estatais e da seguridade social."],
    ],
    "tip": ["Câmara Proporcional, Senado Majoritário",
            "Câmara representa o povo e usa o sistema proporcional (8 a 70 por unidade); Senado representa Estados e DF e usa o majoritário "
            "(3 por unidade). A banca pode descrever a Casa sem dizer o nome, como na questão 12 do CNU."],
})

# ------------------------------------------------------------ 14. Como a Cesgranrio cobra
S.append({
    "title": "14. Como a Cesgranrio Cobra Direito Constitucional",
    "content": "Base real: 9 questões no banco. BNDES 2024, Direito: 43 (emissão de moeda, B), 49 (terceirização e livre iniciativa, D), 51 "
               "(operações externas, Senado, A), 52 (LDO e agências de fomento, E) e 61 (iniciativa parlamentar e despesa, C). CNU 2024, "
               "Conhecimentos Gerais da manhã, iguais nos blocos 1 a 7 (lote B8, importado nesta revisão): 1 (igualdade, E), 2 (separação de "
               "poderes, A), 3 (presidencialismo de coalizão, E) e 12 (Câmara dos Deputados, D).",
    "bullets": [
        ["1. Caso Concreto Ligado ao Cargo",
         "No BNDES, os enunciados partem do dia a dia do banco (empréstimo externo, orçamento de investimentos, terceirização em instituição "
         "financeira). Para a SEFAZ-BA, espere casos de fiscalização, sigilo, repartição de receitas e competência tributária."],
        ["2. Jurisprudência do STF em Alternativas Longas",
         "As questões 1 e 2 do CNU e a 61 do BNDES trazem cinco teses do STF, uma correta e quatro invertidas ou superadas. Decorar a tese pelo "
         "resultado (pode ou não pode) resolve; o número do processo não é cobrado."],
        ["3. Letra da Constituição Pelo Conteúdo",
         "As questões 51, 52 e 12 cobram um dispositivo (art. 52, V; art. 165, § 2º; art. 45) descrito com outras palavras, e as alternativas "
         "trazem órgãos ou leis vizinhos (Congresso, Banco Central, CMN; Lei de Responsabilidade Fiscal; Senado, STF, CGU)."],
        ["4. Conceito de Ciência Política",
         "A questão 3 do CNU cobrou 'presidencialismo de coalizão', conceito da ciência política, e não da letra da Constituição. Em prova de "
         "conhecimentos gerais, a banca mistura Direito Constitucional com ciência política e administração pública."],
    ],
    "tip": ["Estratégia de Prova",
            "Nas alternativas longas com tese do STF, leia só o resultado de cada uma (viola ou não viola; pode ou não pode) e compare com a "
            "regra que você conhece. Depois confira a justificativa da que sobrou."],
})

# ------------------------------------------------------------ 15. Referências
S.append({
    "title": "15. Referências e Conferência",
    "content": "Revisão para o padrão Cesgranrio em 03/12/2026 (seções 13 a 15 e ajustes nas anteriores). A apostila não tinha seção de "
               "referências; esta foi criada na revisão.",
    "bullets": [
        ["Referências",
         "Constituição Federal de 1988, com as Emendas Constitucionais nº 75/2013, nº 108/2020 e nº 132/2023; Lei Complementar nº 105/2001; Lei "
         "Complementar nº 214/2025; Lei Complementar nº 227/2026; Lei nº 9.868/1999; Lei nº 14.129/2021; Decreto nº 3.724/2001; STF: Temas 225, "
         "508, 698, 725, 917 e 1120 da repercussão geral, ADPF 132, 324, 334 e 336, ADI 2859, 4277 e 5617, ACO 730, Súmulas Vinculantes 37 e 57, "
         "Súmulas 70, 323 e 547; Abranches, Presidencialismo de coalizão (Dados, 1988); cadernos e gabaritos oficiais do BNDES 2024 (Direito) "
         "e do CNU 2024 (Conhecimentos Gerais, manhã). Conferidos na web em 03/12/2026: ADPF 334, ADPF 336, Tema 698 e LC nº 227/2026."],
        ["Corrigido na revisão de 03/12/2026",
         "Imunidade recíproca das estatais; Súmula Vinculante 57; imunidade musical; redação da imunidade religiosa; repasse do ICMS aos "
         "municípios e a regra anterior à EC 108/2020; Imposto Seletivo na base do IBS e da CBS; alíquota de referência do IBS; instâncias do "
         "contencioso do IBS; matérias vedadas a medida provisória; ADC; Governador do DF entre os legitimados; restabelecimento de alíquotas "
         "da CIDE e do ICMS sobre combustíveis; nome da pegadinha 6; mnemônico impróprio; 'crucial' e 'no que tange'; armadilhas atribuídas a "
         "duas bancas sem fonte; exclamações e caixa alta em dicas."],
        ["A conferir",
         "Texto oficial da LC nº 227/2026 (arts. 88 a 96, composição das câmaras); tratamento do ICMS e do ISS na base do IBS e da CBS durante "
         "a transição, na LC nº 214/2025; jurisprudência do STF sobre imunidade recíproca de estatais, que muda caso a caso."],
    ],
    "tip": ["Regra de Conteúdo",
            "Prevalecem o texto da Constituição, das leis e das teses do STF na data da prova. Em caso de divergência com esta apostila, vale a fonte oficial."],
})

ap["subtitle"] = ap["subtitle"] + ", Poderes e Sistema de Governo e como a Cesgranrio cobra"

with open(ARQ, "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)
print(f"Apostila de Direito Constitucional atualizada: {len(S)} seções.")
