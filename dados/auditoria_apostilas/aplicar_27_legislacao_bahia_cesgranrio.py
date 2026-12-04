"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Legislação Tributária do Estado da Bahia.

1. Correções da releitura de 01/12/2026, conferidas no texto consolidado (LegisWeb, Legislabahia, Planalto):
   RPAF/BA (Decreto 7.629/1999): recurso voluntário em 20 dias (art. 171), recurso de ofício acima de
   R$ 200 mil exonerados (art. 169, I, a), recurso extraordinário da PGE à Câmara Superior (arts. 169, II, c,
   e 172), Juntas colegiadas (julgamento monocrático só no art. 176, parágrafo único, de 2025);
   Lei 7.014/1996: alíquota de 25% revogada (Lei 13.461/2015), 12% para veículos e não para cesta básica,
   presunções do art. 4º, § 4º, transferência entre estabelecimentos do mesmo titular (art. 4º, §§ 9º e 10,
   Lei 14.790/2024; STF, ADC 49; LC 204/2023); taxas na Lei 11.631/2009; CTN art. 200 (força pública);
   regime de crédito do ICMS (não é financeiro amplo); exemplo de ICMS-ST com alíquota interestadual correta.
2. Acréscimos: essencialidade (LC 194/2022), Tema 517, Súmula 112, imunidade recíproca no IPVA,
   transição da reforma tributária e a seção "Como a Cesgranrio cobra".
Idempotente. Relatório: dados/auditoria_apostilas/27_legislacao_bahia_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_27_legislacao_bahia_cesgranrio.py
"""
import json
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261201_antes_legislacao_bahia.json")
dados = json.load(open(ARQ, encoding="utf-8"))
ap = next(a for a in dados if a["title"] == "Manual: Legislação Tributária do Estado da Bahia")
S = ap["sections"]

if any(s["title"].startswith("13. Como a Cesgranrio") for s in S):
    print("Apostila de Legislação Tributária da Bahia já atualizada para a Cesgranrio; nada a fazer.")
    sys.exit(0)

if not os.path.exists(BACKUP):
    shutil.copyfile(ARQ, BACKUP)


def bul(sec, inicio):
    return next(b for b in sec["bullets"] if b[0].strip().startswith(inicio))


def trocar(txt, velho, novo):
    assert velho in txt, "trecho não encontrado: " + velho[:80]
    return txt.replace(velho, novo)


# ------------------------------------------------------------ 1. COTEB
b = bul(S[0], "Taxas Estaduais no COTEB")
b[0] = "Taxas Estaduais (Lei nº 11.631/2009)"
b[1] = ("As taxas do Poder Executivo baiano estão na Lei nº 11.631/2009, com duas hipóteses de incidência: o exercício do poder de polícia (Anexo I) e a prestação de serviços públicos específicos e divisíveis, prestados ou postos à disposição do contribuinte (Anexo II). "
        "Os valores são atualizados anualmente por decreto (art. 10).")
b = bul(S[0], "Fiscalização e Prerrogativas")
b[1] = trocar(b[1], "podendo requisitar o auxílio da força pública estadual sempre que for vítima de desacato ou impedimento no exercício de suas funções funcionais (Art. 142 do CTN e COTEB).",
              "não se aplicando disposições legais que excluam ou limitem o direito de examinar mercadorias, livros, arquivos e documentos (CTN, art. 195), e podendo requisitar o auxílio da força pública quando vítima de embaraço ou desacato no exercício de suas funções, ou quando necessário à efetivação de medida prevista na legislação tributária (CTN, art. 200).")
b = bul(S[0], "Presunções Legais de Omissão")
b[0] = "Presunções Legais de Omissão de Saídas (Lei nº 7.014/1996, art. 4º, § 4º)"
b[1] = ("Salvo prova em contrário, presume-se a ocorrência de operações tributáveis sem pagamento do imposto quando se constatar: I - saldo credor de caixa ('estouro de caixa'); II - suprimento a caixa de origem não comprovada; III - manutenção, no passivo, de obrigações já pagas ou inexistentes; "
        "IV - entradas de mercadorias ou bens não registradas; V - pagamentos não registrados; VI - valores de operações declarados inferiores aos informados por administradoras de cartões de crédito ou débito ou por shopping centers e similares (a alínea das instituições financeiras foi revogada pela Lei 13.816/2017); "
        "VII - valores diários de vendas com cartão inferiores aos informados pelas administradoras. O art. 54 do COTEB trata de outra matéria (cancelamento de benefício fiscal e cassação de regime especial).")
S[0]["tip"] = ["Alerta de Prova - Presunção Legal de Omissão",
               "Entradas não registradas não provam venda daquelas mercadorias: a lei presume que o contribuinte pagou essas compras com receitas de vendas anteriores não declaradas, e exige o ICMS sobre essas saídas omitidas. A presunção é relativa: o contribuinte pode provar a origem dos recursos."]

# ------------------------------------------------------------ 2. Fato gerador
b = bul(S[1], "Momento da Ocorrência")
b[1] = trocar(b[1], "1. Na saída de mercadoria de estabelecimento de contribuinte, ainda que para outro estabelecimento do mesmo titular;",
              "1. Na saída de mercadoria de estabelecimento de contribuinte;")
b = bul(S[1], "Hipóteses de Não Incidência")
b[1] = trocar(b[1], "2. Operações interestaduais relativas a petróleo, inclusive lubrificantes e combustíveis dele derivados, e a energia elétrica;",
              "2. Operações interestaduais relativas a petróleo, inclusive lubrificantes e combustíveis dele derivados, e a energia elétrica, quando destinados à industrialização ou à comercialização (LC 87/1996, art. 3º, III);")
S[1]["bullets"].append(
    ["Transferência entre Estabelecimentos do Mesmo Titular",
     "Não há ICMS na saída para estabelecimento do mesmo titular: o STF julgou inconstitucional a cobrança (ADC 49), e a LC 204/2023 adaptou a Lei Kandir. Na Bahia, a Lei 14.790/2024 incluiu o § 9º no art. 4º da Lei 7.014/1996: a transferência não é fato gerador e os créditos das operações anteriores são mantidos, assegurados nas transferências interestaduais. Pelo § 10, o contribuinte pode optar por equiparar a transferência a operação tributada."])

# ------------------------------------------------------------ 3. Base e alíquotas
b = bul(S[2], "Alíquotas Internas")
b[1] = ("Alíquota interna geral de 20,5%, vigente desde 07/02/2024 (Lei nº 14.629/2023, que alterou o art. 15, I, da Lei nº 7.014/96); foi de 19% entre 22/03/2023 e 06/02/2024 e de 18% antes disso (Lei nº 13.461/2015). "
        "7% (art. 16, I): arroz, feijão, milho, macarrão, sal de cozinha, farinha, fubá de milho e farinha de mandioca, além de saídas de fabricante baiano para microempresas e empresas de pequeno porte do Simples Nacional, nas condições da lei. "
        "12% (art. 16, III): caminhões, ônibus, automóveis e motocicletas novos das posições indicadas na lei. "
        "A antiga alíquota de 25% para produtos supérfluos (art. 16, II) foi revogada pela Lei nº 13.461/2015; sobre produtos supérfluos, a Constituição permite adicional de até 2 pontos percentuais destinado ao fundo estadual de combate à pobreza (ADCT, art. 82, § 1º). Conferir a lista vigente na SEFAZ-BA.")
b = bul(S[2], "Alíquotas Interestaduais")
b[1] = ("Resolução do Senado nº 22/1989: 12% como regra; 7% nas saídas das Regiões Sul e Sudeste (exceto Espírito Santo) para o Norte, o Nordeste, o Centro-Oeste e o Espírito Santo. "
        "Assim, a Bahia aplica 12% em todas as suas saídas interestaduais (salvo os 4% dos importados), e recebe a 7% as mercadorias vindas do Sul e do Sudeste, exceto do Espírito Santo.")
S[2]["bullets"].insert(3, [
    "Essencialidade: Combustíveis, Energia e Comunicações",
    "Combustíveis, gás natural, energia elétrica, comunicações e transporte coletivo são bens e serviços essenciais e não podem ter alíquota superior à das operações em geral (LC 194/2022, que incluiu o art. 18-A no CTN). O STF já havia decidido o mesmo para energia elétrica e telecomunicações (Tema 745)."])

# ------------------------------------------------------------ 4. Crédito
b = bul(S[3], "Regime de Crédito Financeiro versus Físico")
b[1] = ("Crédito físico: só gera crédito o que integra fisicamente o produto ou é consumido no processo. Crédito financeiro: qualquer aquisição gera crédito. A LC 87/1996 adota regime intermediário: dá crédito de bens do ativo imobilizado (em 48 parcelas), mas limita a energia elétrica (consumida na industrialização, objeto de saída de energia ou proporcional à exportação) e os serviços de comunicação, e adia o crédito de bens de uso e consumo para 1º/1/2033 (art. 33, I, com a redação da LC 171/2019). "
        "Por isso não é correto dizer que o Brasil adota o crédito financeiro amplo.")
b = bul(S[3], "Vedações ao Aproveitamento")
b[1] = trocar(b[1], "2. Destinadas a uso e consumo do próprio estabelecimento (ressalvado o marco legal futuro);",
              "2. Destinadas a uso e consumo do próprio estabelecimento, até 31/12/2032 (LC 87/1996, art. 33, I);")

# ------------------------------------------------------------ 5. ST e antecipação
b = bul(S[4], "Antecipação Parcial do ICMS")
b[1] = ("Nas aquisições interestaduais de mercadorias para comercialização, o próprio adquirente recolhe antecipadamente o imposto, aplicando a alíquota interna sobre a base de cálculo e deduzindo o ICMS destacado na nota de aquisição, independentemente do regime de apuração (Lei 7.014/1996, art. 12-A). "
        "Não se aplica a mercadorias cujas operações internas sejam isentas, não tributadas ou já sujeitas a substituição que encerre a fase de tributação, e a antecipação parcial não encerra a tributação. "
        "O STF considerou constitucional a cobrança do diferencial de alíquota de empresa do Simples Nacional pelo Estado de destino (Tema 517, RE 970.821).")

# ------------------------------------------------------------ 6. IPVA
S[5]["bullets"].insert(3, [
    "Imunidade Recíproca e IPVA",
    "A Constituição veda que os entes tributem o patrimônio uns dos outros (art. 150, VI, a), e o STF estende essa imunidade a empresa pública prestadora de serviço público em regime de exclusividade, como os Correios, inclusive quanto ao IPVA da frota. A Cesgranrio cobrou exatamente isso, pedindo o nome do instituto e oferecendo 'não incidência' e 'isenção qualificada' como distratores (BNDES 2024, Direito, questão 44)."])

# ------------------------------------------------------------ 7. ITD
b = bul(S[6], "Base de Cálculo e Momento")
b[1] = b[1] + " A alíquota aplicável é a vigente ao tempo da abertura da sucessão (Súmula 112 do STF)."
b = bul(S[6], "Isenções do ITD")
b[1] = ("A Lei nº 4.826/1989 prevê isenções específicas, entre elas hipóteses ligadas a imóvel residencial de pequeno valor e a transmissões de baixo valor, além da faixa causa mortis isenta até R$ 100 mil vista no item das alíquotas. "
        "Conferir as hipóteses e os limites no texto vigente antes da prova, porque a banca cobra o número exato.")

# ------------------------------------------------------------ 8. PAF
b = bul(S[7], "Prazo de Impugnação")
b[0] = "Prazo de Impugnação (Art. 123 do RPAF, com a redação do Decreto nº 18.558/2018)"
b[1] = ("O autuado dispõe de 60 (SESSENTA) DIAS, contados da intimação, para impugnar o auto de infração ou a notificação fiscal, por escrito e com as provas. A impugnação pode atacar só parte da exigência. "
        "Antes do Decreto nº 18.558/2018, o prazo era de 30 dias; páginas que reproduzem o texto original de 1999 ainda mostram o prazo antigo.")
b = bul(S[7], "Revelia e Confissão Ficta")
b[1] = ("Sem pagamento nem defesa no prazo, o sujeito passivo é considerado revel e confesso, e o crédito tributário fica definitivamente constituído, ressalvado o controle da legalidade; lavra-se o Termo de Revelia e o processo segue para inscrição em Dívida Ativa. "
        "A defesa intempestiva é arquivada, cabendo impugnação do arquivamento.")

# ------------------------------------------------------------ 9. CONSEF
S[8]["content"] = ("O Conselho de Fazenda Estadual (CONSEF) é o órgão de julgamento administrativo tributário da SEFAZ-BA. Reúne as Juntas de Julgamento Fiscal (primeira instância), as Câmaras de Julgamento Fiscal (segunda instância) e a Câmara Superior. "
                   "Estrutura, composição e funcionamento estão no seu Regimento Interno (RPAF, art. 177).")
b = bul(S[8], "Estrutura Orgânica")
b[1] = ("1. Juntas de Julgamento Fiscal (JJF): julgam em primeira instância os autos de infração e, em instância única, as notificações fiscais (RPAF, art. 176, I). São órgãos colegiados, cujos acórdãos são assinados por todos os membros; desde o Decreto nº 23.977/2025, auditores podem ser designados para julgar monocraticamente notificações de multa por obrigação acessória ou de crédito de até R$ 20.000,00 (art. 176, parágrafo único). "
        "2. Câmaras de Julgamento Fiscal: segunda instância, com composição paritária entre representantes da Fazenda e dos contribuintes; julgam recurso de ofício, recurso voluntário e pedido de reconsideração. "
        "3. Câmara Superior: julga o recurso extraordinário (art. 176, III).")
b = bul(S[8], "Recursos Administrativos")
b[1] = ("Recurso de ofício (art. 169, I, a): interposto pela própria Junta, na decisão, quando exonerar o sujeito passivo de débito superior a R$ 200.000,00 (redação do Decreto nº 18.558/2018). "
        "Recurso voluntário (art. 169, I, b): do sujeito passivo contra a decisão de primeira instância, no prazo de 20 (VINTE) DIAS da ciência (art. 171). "
        "Pedido de reconsideração (art. 169, I, d): contra decisão de Câmara que, em recurso de ofício, reformou no mérito a decisão de primeira instância; também em 20 dias. "
        "Recurso extraordinário (art. 169, II, c): da Procuradoria Geral do Estado à Câmara Superior, em 30 dias da publicação da decisão (art. 172). "
        "Embargos de declaração: contra obscuridade ou contradição, à mesma Junta ou Câmara.")
b = bul(S[8], "Coisa Julgada Administrativa")
b[1] = trocar(b[1], "vinculando a SEFAZ-BA, que não pode recorrer ao Poder Judiciário contra suas próprias decisões colegiadas.",
              "vinculando a SEFAZ-BA; a posição majoritária é que a Fazenda não pode levar ao Judiciário a revisão de decisão definitiva de seu próprio órgão de julgamento.")
S[8]["tip"] = ["Prazos do Contencioso na Bahia",
               "Defesa: 60 dias. Recurso voluntário e pedido de reconsideração: 20 dias. Recurso extraordinário da PGE: 30 dias. Recurso de ofício: só acima de R$ 200 mil exonerados. No PAF federal (Decreto 70.235/1972), defesa e recurso voluntário são de 30 dias."]

# ------------------------------------------------------------ 10. Exemplo de ICMS-ST
b = bul(S[9], "Exemplo Numérico")
b[1] = ("Uma indústria de São Paulo vende a um distribuidor baiano, para revenda, mercadoria de R$ 1.000,00, com frete de R$ 100,00 e IPI de R$ 50,00. Suponha MVA ajustada de 40% e alíquota interna de 20,5%. "
        "1) ICMS próprio da operação interestadual: alíquota de 7% (Sudeste para Nordeste) sobre R$ 1.100,00 (o IPI fica fora da base, porque a operação é entre contribuintes e para comercialização) = R$ 77,00. "
        "2) Base da ST: (R$ 1.000,00 + R$ 100,00 + R$ 50,00) x 1,40 = R$ 1.610,00 (na ST, o IPI integra a base). "
        "3) ICMS-ST: R$ 1.610,00 x 20,5% = R$ 330,05; menos o ICMS próprio de R$ 77,00 = R$ 253,05 a recolher.")
b = bul(S[9], "Cuidado Didático")
b[1] = ("A MVA de 40% é hipotética. Nas operações interestaduais, usa-se a MVA ajustada, que compensa a diferença entre a alíquota interestadual e a interna; em prova, a banca informa a MVA. "
        "Confira sempre a alíquota interestadual pela origem: 7% para mercadorias vindas do Sul e do Sudeste (exceto Espírito Santo), 12% nas demais origens e 4% para importados.")

# ------------------------------------------------------------ 11. Armadilhas
S[10]["title"] = "11. As 10 Armadilhas Mais Comuns de Legislação Tributária da Bahia"
S[10]["content"] = "Quadro com as armadilhas mais frequentes de Legislação Tributária do Estado da Bahia em provas."
b = bul(S[10], "Pegadinha 4")
b[0] = "Pegadinha 4: Presunção de Omissão Está no Art. 4º, § 4º, da Lei 7.014/96"
b[1] = "Saldo credor de caixa, suprimento não comprovado, passivo fictício, entradas e pagamentos não registrados e vendas abaixo do informado pelas administradoras de cartão presumem omissão de saídas; a presunção é relativa."
b = bul(S[10], "Pegadinha 10")
b[0] = "Pegadinha 10: Recurso Voluntário em 20 Dias, Defesa em 60"
b[1] = "Na Bahia, a defesa contra o auto de infração é de 60 dias, mas o recurso voluntário ao CONSEF é de 20 dias (RPAF, art. 171). Não confunda com o PAF federal (30 dias para ambos)."
S[10]["tip"] = ["Síntese Final de Legislação da Bahia",
                "Defesa em 60 dias e recurso voluntário em 20; alíquota interna geral de 20,5%; transferência entre estabelecimentos do mesmo titular não é fato gerador; IPVA isento aos 15 anos; exportação mantém créditos; ITD de imóvel vai para o Estado onde ele está."]

# ------------------------------------------------------------ novas seções
S.append({
    "title": "12. Reforma Tributária: a Transição do ICMS para o IBS",
    "content": "A EC nº 132/2023 substitui ICMS e ISS pelo Imposto sobre Bens e Serviços (IBS), de competência compartilhada entre Estados, Distrito Federal e Municípios, e PIS e Cofins pela Contribuição sobre Bens e Serviços (CBS), federal. A LC nº 214/2025 instituiu IBS, CBS e o Imposto Seletivo. O ICMS continua sendo o centro do trabalho da SEFAZ-BA até 2032.",
    "bullets": [
        ["Cronograma (ADCT, arts. 125 a 129)",
         "2026: ano de teste, com CBS de 0,9% e IBS de 0,1%, compensáveis com outros tributos. 2027: CBS plena e extinção de PIS e Cofins. 2029 a 2032: as alíquotas do ICMS e do ISS caem para 9/10, 8/10, 7/10 e 6/10 das atuais, enquanto o IBS sobe. 2033: ICMS e ISS extintos."],
        ["Comitê Gestor do IBS",
         "Entidade que reúne Estados, Distrito Federal e Municípios para arrecadar o IBS, compensar créditos e distribuir o produto entre os entes, com regulamento e interpretação uniformes. A cobrança passa a ser no destino."],
    ],
    "tip": ["O que cai na prova",
            "Datas da transição e quem é competente para o quê. Para o ICMS, a regra da prova continua sendo a Lei 7.014/1996 e o RICMS/BA."],
})

S.append({
    "title": "13. Como a Cesgranrio Cobra Legislação Tributária",
    "content": "A Cesgranrio ainda não aplicou prova de legislação tributária da Bahia: a SEFAZ-BA 2026 é o primeiro certame dela no Estado, e o banco do simulado não tem questão real da banca sobre a legislação baiana. O padrão abaixo vem das questões tributárias reais do BNDES 2024 (Direito, questões 44 e 58) e das questões de legislação dos mesmos cadernos.",
    "bullets": [
        ["1. Caso Concreto e Nome do Instituto",
         "A banca descreve uma situação (os Correios pedem para não pagar IPVA; uma lei de 2020 majora o IR) e pede o instituto ou a consequência. Na questão 44, as alternativas eram 'não incidência', 'estruturação elisiva', 'isenção qualificada', 'imunidade recíproca' e 'equiparação de impostos': saber distinguir imunidade (Constituição), isenção (lei do ente) e não incidência (fora do campo do tributo) resolve."],
        ["2. Alternativas que Misturam Regra e Fundamento",
         "Na questão 58, a alternativa certa juntava a regra (anterioridade de exercício) e o fundamento (finalidade extrafiscal); as erradas tinham a regra certa com fundamento errado ou o inverso. Leia a alternativa até o fim."],
        ["3. Números da Lei",
         "Como nas questões de legislação administrativa, a cobrança deve ser pela letra: prazos (60, 20 e 30 dias), valores (R$ 200 mil de alçada), alíquotas (20,5%, 7%, 12% e 4%), frações (1/48 do CIAP) e idades (15 anos no IPVA). Um número vizinho basta para errar a alternativa."],
    ],
    "tip": ["Estratégia de Prova",
            "Monte um quadro de números com as seções 2 a 9 e revise na véspera. Quando o edital sair, confira cada número na versão consolidada da lei, porque a legislação baiana muda todo ano."],
})

ap["subtitle"] = ("COTEB, ICMS (Lei 7.014/96 e RICMS), IPVA, ITD, PAF da Bahia (Decreto 7.629/99), CONSEF, "
                  "transição para o IBS e como a Cesgranrio cobra")

json.dump(dados, open(ARQ, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"Apostila de Legislação Tributária da Bahia atualizada: {len(S)} seções.")
