"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Direito Administrativo.

1. Correções factuais da releitura de 01/12/2026, conferidas no texto oficial (Planalto e Legislabahia):
   PPP de 5 a 35 anos (Lei 11.079, art. 5º, I); diálogo competitivo sem critério fixo de julgamento
   (Lei 14.133, art. 32, § 1º, X); prescrição da improbidade contada da ocorrência do fato (Lei 8.429, art. 23);
   sanções do art. 10 da LIA com perda da função; Tema 940 com a prestadora privada de serviço público;
   Tema 532 com os requisitos da tese; Estatuto da Bahia (Lei 6.677/1994): formas de provimento do art. 10,
   penalidades do art. 187, prescrição do art. 203 (advertência em 180 dias) e recondução só por reintegração
   do anterior ocupante.
2. Lacunas: princípios e Lei 9.784/1999, extinção da concessão, consórcios públicos, alteração unilateral,
   encargos do contratado (art. 121), Tema 1199, LAI e acordo de leniência.
3. Seção "Como a Cesgranrio cobra Direito Administrativo" e título neutro na seção de armadilhas.
Idempotente. Relatório: dados/auditoria_apostilas/26_direito_administrativo_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_26_direito_administrativo_cesgranrio.py
"""
import json
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261201_antes_direito_administrativo.json")
dados = json.load(open(ARQ, encoding="utf-8"))
ap = next(a for a in dados if a["title"] == "Manual: Direito Administrativo")
S = ap["sections"]

if any(s["title"].startswith("14. Como a Cesgranrio") for s in S):
    print("Apostila de Direito Administrativo já atualizada para a Cesgranrio; nada a fazer.")
    sys.exit(0)

if not os.path.exists(BACKUP):
    shutil.copyfile(ARQ, BACKUP)


def bul(sec, inicio):
    return next(b for b in sec["bullets"] if b[0].strip().startswith(inicio))


def trocar(txt, velho, novo):
    assert velho in txt, "trecho não encontrado: " + velho[:80]
    return txt.replace(velho, novo)


# ------------------------------------------------------------ 1. Organização
S[0]["content"] = trocar(S[0]["content"], "assenta-se em dois pilares fundamentais (Princípios Pedrais):",
                         "assenta-se em dois pilares, as \"pedras de toque\" na expressão de Celso Antônio Bandeira de Mello:")
b = bul(S[0], "Entidades da Administração Indireta")
b[1] = trocar(b[1], "2. Fundações Públicas: Autorizadas por lei com patrimônio personalizado afeto a fins sociais;",
              "2. Fundações Públicas: patrimônio personalizado afeto a fins sociais; as de direito privado têm a criação autorizada por lei, e as de direito público (fundações autárquicas) são criadas por lei;")
S[0]["bullets"].append(
    ["Consórcios Públicos (Lei nº 11.107/2005)",
     "Pessoa jurídica formada por entes da Federação para a gestão associada de serviços públicos: associação pública (direito público, integra a administração indireta de todos os entes consorciados) ou pessoa jurídica de direito privado. Não tem fins econômicos. Os entes só entregam recursos ao consórcio mediante contrato de rateio (art. 8º), e o consórcio pode ser contratado pela administração dos entes consorciados com dispensa de licitação. Exemplo real: CNU 2024, bloco 6, questão 20."])

# ------------------------------------------------------------ 2. Atos
b = bul(S[1], "Desfazimento e Extinção")
b[1] = trocar(b[1], "Efeitos RETROATIVOS (Ex Tunc). Revogação:",
              "Efeitos RETROATIVOS (Ex Tunc). Limite: o direito de a Administração anular atos de que decorram efeitos favoráveis para os destinatários decai em 5 anos, salvo comprovada má-fé (Lei 9.784/1999, art. 54). Revogação:")
b[1] = trocar(b[1], "Realizada EXCLUSIVAMENTE pela Administração.",
              "Realizada EXCLUSIVAMENTE pela Administração que editou o ato (o Judiciário e o Legislativo também revogam os próprios atos administrativos, nunca os de outro Poder).")

# ------------------------------------------------------------ 3. Poderes
b = bul(S[2], "O Ciclo de Polícia")
b[1] = trocar(b[1], "O STF fixou a tese de que é CONSTITUCIONAL a delegação do poder de polícia sancionatório a empresas públicas e sociedades de economia mista prestadoras de serviços públicos exclusivos em regime não concorrencial (ex: trânsito e fiscalização).",
              "O STF fixou a tese de que é CONSTITUCIONAL a delegação do poder de polícia, por meio de lei, a pessoas jurídicas de direito privado integrantes da administração indireta, de capital social majoritariamente público, que prestem exclusivamente serviço público de atuação própria do Estado e em regime não concorrencial (RE 633.782, caso da empresa de trânsito de Belo Horizonte). Podem ser delegados o consentimento, a fiscalização e a sanção; a ordem de polícia, por ser legislação, não é delegável.")

# ------------------------------------------------------------ 4. Licitações
S[3]["content"] = trocar(S[3]["content"], "revogando definitivamente a Lei nº 8.666/1993, a Lei do Pregão (Lei nº 10.520/2002) e o RDC.",
                         "revogando a Lei nº 8.666/1993, a Lei do Pregão (Lei nº 10.520/2002) e o regime do RDC (arts. 1º a 47-A da Lei nº 12.462/2011) em 30/12/2023 (art. 193, com a redação da LC nº 198/2023). As estatais seguem a Lei nº 13.303/2016.")
b = bul(S[3], "Inversão de Fases")
b[1] = b[1] + " A habilitação pode anteceder a apresentação de propostas e o julgamento, mediante ato motivado com explicitação dos benefícios e previsão no edital (art. 17, § 1º)."
S[3]["tip"] = ["Regra de Ouro do Diálogo Competitivo",
               "Cabe quando a Administração busca inovação tecnológica ou técnica, não consegue ter a necessidade atendida sem adaptar soluções do mercado ou não consegue definir as especificações técnicas com precisão (art. 32, I). Concluído o diálogo, abre-se a fase competitiva por edital, com prazo mínimo de 60 dias úteis para as propostas, e a vencedora é definida pelos critérios divulgados no início dessa fase (art. 32, § 1º, VIII e X): a lei não fixa um critério único. Comissão de pelo menos 3 servidores efetivos ou empregados públicos dos quadros permanentes (inciso XI)."]

# ------------------------------------------------------------ 5. Contratação direta e contratos
b = bul(S[4], "Outras Hipóteses de Dispensa")
b[1] = ("Licitação deserta (não surgiram interessados) ou fracassada (não houve proposta válida ou os preços eram manifestamente superiores aos de mercado): dispensa para contratar mantidas todas as condições do edital de licitação realizada há menos de 1 ano (art. 75, III). "
        "Emergência ou calamidade pública: dispensa para obras e serviços concluídos no prazo máximo de 1 ano, contado da ocorrência, vedadas a prorrogação do contrato e a recontratação da mesma empresa com base nesse inciso (art. 75, VIII). "
        "Licitação dispensada (art. 76) é outra figura: alienações em que a própria lei afasta a licitação.")
b = bul(S[4], "Duração e Prorrogação")
b[1] = ("Regra geral (art. 105): a duração prevista no edital, observada a disponibilidade de créditos orçamentários a cada exercício e a previsão no plano plurianual quando ultrapassar um exercício. "
        "Serviços e fornecimentos contínuos: até 5 anos (art. 106), prorrogáveis sucessivamente até o limite de 10 (DEZ) ANOS (art. 107). "
        "Outros prazos que caem em prova: contratos que geram receita ou de eficiência, até 10 anos sem investimento e até 35 anos com investimento (art. 110); operação continuada de sistemas estruturantes de tecnologia da informação, até 15 anos (art. 114).")
S[4]["bullets"].append(
    ["Alteração Unilateral e Encargos do Contratado",
     "Nas alterações unilaterais, o contratado é obrigado a aceitar acréscimos ou supressões de até 25% do valor inicial atualizado do contrato; na reforma de edifício ou de equipamento, o limite para acréscimos é de 50% (art. 125). "
     "Somente o contratado responde pelos encargos trabalhistas, previdenciários, fiscais e comerciais da execução do contrato, e sua inadimplência não transfere a responsabilidade à Administração (art. 121, caput e § 1º). Exceção: nos serviços contínuos com regime de dedicação exclusiva de mão de obra, a Administração responde solidariamente pelos encargos previdenciários e subsidiariamente pelos trabalhistas, se comprovada falha na fiscalização do cumprimento das obrigações do contratado (§ 2º). Exemplo real: BNDES 2024, Direito, questão 64."])

# ------------------------------------------------------------ 6. Serviços públicos
S[5]["content"] = ("O serviço adequado é o que satisfaz as condições de Regularidade, Continuidade, Eficiência, Segurança, Atualidade, Generalidade, "
                   "Cortesia na sua prestação e Modicidade das tarifas (Lei Federal nº 8.987/1995, art. 6º, § 1º).")
b = bul(S[5], "Concessões Comuns versus Permissões")
b[1] = ("Concessão: delegação da prestação de serviço público feita pelo poder concedente, mediante licitação na modalidade CONCORRÊNCIA ou DIÁLOGO COMPETITIVO, a pessoa jurídica ou consórcio de empresas que demonstre capacidade para seu desempenho, por sua conta e risco e por prazo determinado (art. 2º, II, com a redação da Lei 14.133/2021); a remuneração típica é a tarifa paga pelo usuário, admitidas receitas alternativas. "
        "Permissão: delegação a título precário, mediante licitação, a pessoa FÍSICA ou jurídica (art. 2º, IV), formalizada por contrato de adesão, com precariedade e revogabilidade unilateral pelo poder concedente (art. 40).")
S[5]["bullets"].insert(1, [
    "Extinção da Concessão (art. 35)",
    "Advento do termo contratual; encampação (retomada durante o prazo, por interesse público, mediante lei autorizativa específica e pagamento prévio de indenização, art. 37); caducidade (por inexecução total ou parcial do contrato pela concessionária, art. 38); rescisão (por iniciativa da concessionária, por descumprimento do poder concedente, mediante ação judicial); anulação; falência ou extinção da empresa concessionária e falecimento ou incapacidade do titular, no caso de empresa individual. A intervenção (art. 32) NÃO extingue a concessão: é medida temporária para assegurar o serviço. Exemplo real: CNU 2024, bloco 6, questão 17."])
b = bul(S[5], "Parcerias Público-Privadas")
b[1] = trocar(b[1], "Contratos de concessão de longo prazo (5 a 30 anos) com valor mínimo de R$ 10 milhões.",
              "Contratos de concessão de longo prazo, com vigência de 5 a 35 anos, incluída eventual prorrogação (art. 5º, I), e valor mínimo de R$ 10 milhões (art. 2º, § 4º, I, com a redação da Lei 13.529/2017). Licitação na modalidade concorrência ou diálogo competitivo (art. 10), e constituição prévia de sociedade de propósito específico para implantar e gerir o objeto (art. 9º).")
b[1] = trocar(b[1], "adicionalmente à contraprestação pecuniária paga pelo parceiro público);",
              "adicionalmente à contraprestação pecuniária paga pelo parceiro público; se mais de 70% da remuneração do parceiro privado for paga pela Administração, exige autorização legislativa específica, art. 10, § 3º);")
b = bul(S[5], "Vedações nas PPPs")
b[1] = trocar(b[1], "cujo período de vigência seja inferior a 5 anos ou cujo objeto seja exclusivamente o fornecimento de mão de obra ou execução de obra pública sem prestação de serviço associada.",
              "cujo período de prestação do serviço seja inferior a 5 anos ou cujo objeto único seja o fornecimento de mão de obra, o fornecimento e a instalação de equipamentos ou a execução de obra pública (art. 2º, § 4º).")

# ------------------------------------------------------------ 7. Responsabilidade civil
b = bul(S[6], "Responsabilidade Subjetiva por Omissão")
b[1] = b[1] + " Exceção cobrada: na omissão ESPECÍFICA, quando o Estado tinha o dever individualizado de agir e de proteger, o STF aplica a responsabilidade objetiva; é o caso da morte de detento sob custódia (Tema 592/STF, RE 841.526)."
b = bul(S[6], "Ação Regressiva contra o Servidor")
b[1] = trocar(b[1], "O STF fixou a tese de que a ação de indenização DEVE ser proposta diretamente contra a pessoa jurídica de direito público, sendo VEDADO o ajuizamento da ação pelo particular diretamente contra o servidor público.",
              "O STF fixou a tese de que a ação por danos causados por agente público deve ser ajuizada contra o Estado ou contra a pessoa jurídica de direito privado prestadora de serviço público, sob pena de ilegitimidade passiva, assegurado o regresso contra o responsável nos casos de dolo ou culpa (RE 1.027.633). O particular não pode acionar diretamente o servidor.")

# ------------------------------------------------------------ 8. Improbidade
b = bul(S[7], "A Exigência Universal de DOLO")
b[1] = b[1] + " Texto da lei: dolo é \"a vontade livre e consciente de alcançar o resultado ilícito tipificado nos arts. 9º, 10 e 11\", não bastando a voluntariedade do agente (art. 1º, § 2º)."
b = bul(S[7], "As 3 Tipologias")
b[1] = trocar(b[1], "Sanções: ressarcimento integral do dano, suspensão dos direitos políticos até 12 anos, multa civil e proibição de contratar até 12 anos);",
              "Sanções: perda dos bens acrescidos ilicitamente, se houver, perda da função pública, suspensão dos direitos políticos até 12 anos, multa civil equivalente ao valor do dano e proibição de contratar até 12 anos);")
b[1] = b[1] + " O ressarcimento integral do dano, quando efetivo, é devido independentemente das sanções (art. 12, caput), que podem ser aplicadas isolada ou cumulativamente."
b = bul(S[7], "Prazo Prescricional Unificado")
b[1] = ("A ação para a aplicação das sanções prescreve em 8 (OITO) ANOS, contados da ocorrência do fato ou, nas infrações permanentes, do dia em que cessou a permanência (art. 23, caput). "
        "Interrompida a prescrição, o prazo recomeça a correr pela metade, 4 anos (prescrição intercorrente, art. 23, § 5º).")
S[7]["bullets"].append(
    ["Retroatividade da Lei 14.230/2021 (Tema 1199/STF)",
     "O STF decidiu (ARE 843.989) que: a revogação da modalidade culposa não retroage para alcançar condenações transitadas em julgado nem a fase de execução das penas; aplica-se aos atos culposos praticados antes da lei sem condenação definitiva, cabendo ao juiz analisar se houve dolo; e o novo regime prescricional, inclusive a prescrição intercorrente, não retroage, valendo os novos marcos a partir da publicação da lei."])

# ------------------------------------------------------------ 9. Estatuto da Bahia
S[8]["content"] = ("O Estatuto dos Servidores Públicos Civis do Estado da Bahia (Lei Estadual nº 6.677/1994) disciplina provimento, direitos, deveres, regime disciplinar e o Processo Administrativo Disciplinar (PAD) aplicáveis aos Auditores Fiscais e demais servidores do Estado. "
                   "Atenção: o Estatuto da Bahia NÃO é cópia da Lei 8.112/1990, e as diferenças são as pegadinhas mais prováveis.")
b = bul(S[8], "Formas de Provimento")
b[0] = "Formas de Provimento em Cargo Público (Art. 10)"
b[1] = ("O art. 10 lista CINCO formas: nomeação, reversão, aproveitamento, reintegração e recondução. Promoção (arts. 30 a 33) e readaptação (art. 43) existem no Estatuto, mas não constam dessa lista, ao contrário da Lei 8.112/1990. "
        "Reversão (art. 34): retorno do aposentado por invalidez quando junta médica oficial declara insubsistentes os motivos da aposentadoria; não reverte quem tem 70 anos (art. 36). "
        "Aproveitamento (art. 38): retorno obrigatório do servidor em disponibilidade, em cargo de atribuições e remuneração compatíveis com o anterior. "
        "Reintegração (art. 41): retorno do servidor demitido ao cargo anterior ou ao resultante de sua transformação, quando a demissão for invalidada por sentença judicial transitada em julgado ou na revisão do processo (art. 250). "
        "Recondução (art. 42): retorno do servidor estável ao cargo anteriormente ocupado, sem direito a indenização, em decorrência da reintegração do anterior ocupante. "
        "Estágio probatório de 3 anos (art. 27).")
b = bul(S[8], "Penalidades Disciplinares")
b[0] = "Penalidades Disciplinares (Art. 187) e Prescrição (Art. 203)"
b[1] = ("Penalidades: advertência, suspensão (até 90 dias, art. 190), demissão e cassação de aposentadoria ou disponibilidade. O art. 202, IV, trata ainda da destituição de cargo de provimento temporário. "
        "Prescrição da ação disciplinar: 180 DIAS para advertência; 2 anos para suspensão; 5 anos para demissão e cassação de aposentadoria ou disponibilidade, contados da data em que o fato se tornou conhecido (art. 203). "
        "Casos de demissão (art. 192) incluem crime contra a administração pública, abandono de cargo, faltas habituais sem justificativa, improbidade administrativa, insubordinação grave, agressão física em serviço, lesão aos cofres públicos e acumulação ilegal de cargos.")
b = bul(S[8], "Processo Administrativo Disciplinar")
b[1] = ("Sindicância: comissão de 3 membros, prazo de 30 dias úteis, prorrogável por até igual período (art. 205). "
        "PAD: comissão de 3 servidores estáveis, de hierarquia igual, equivalente ou superior à do acusado (art. 210); conclusão em até 60 dias, prorrogável por igual prazo em circunstâncias excepcionais (art. 216); assegurados o contraditório e a ampla defesa. "
        "Defesa final: 10 dias, ou prazo comum de 20 dias se houver dois ou mais acusados (art. 230). Os prazos do Estatuto contam-se em dias corridos (art. 259), salvo indicação expressa, como os dias úteis da sindicância.")
S[8]["tip"] = ["Diferenças em relação à Lei 8.112/1990",
               "Na Bahia, a advertência prescreve em 180 dias, a lista de formas de provimento tem cinco itens (sem promoção e readaptação) e a recondução só ocorre pela reintegração do anterior ocupante; a lei baiana não prevê recondução por inabilitação em estágio probatório. Na reintegração, o servidor demitido volta ao seu cargo; na recondução, o servidor estável que ocupava aquele cargo volta ao cargo que tinha antes."]

# ------------------------------------------------------------ 10. LAI, LGPD e Anticorrupção
b = bul(S[9], "Lei de Acesso à Informação")
b[1] = b[1] + (" O pedido não precisa ser motivado: são vedadas exigências relativas aos motivos (art. 10, § 3º). Negado o acesso, cabe recurso em 10 dias (art. 15). "
               "Informações pessoais relativas à intimidade, vida privada, honra e imagem têm acesso restrito por até 100 anos (art. 31). "
               "Na prática, são públicos os dados de aprovados em seleções, de beneficiários de programas sociais e os registros de entrada e saída em órgãos do Executivo federal; a instrução de PAD tem acesso restrito até a decisão (CNU 2024, bloco 4, questão 7).")
b = bul(S[9], "Lei Anticorrupção")
b[1] = b[1] + " O acordo de leniência (art. 16) reduz a multa em até 2/3 e isenta a empresa da publicação extraordinária e da proibição de receber incentivos, subsídios, doações ou empréstimos públicos; não a exime de reparar integralmente o dano."

# ------------------------------------------------------------ 11. Sanções e habilitação
b = bul(S[10], "As 4 Sanções Administrativas")
b[1] = trocar(b[1], "b) Multa: a única sanção aplicável a qualquer infração do art. 155",
              "b) Multa: de 0,5% a 30% do valor do contrato (art. 156, § 3º); a única sanção aplicável a qualquer infração do art. 155")

# ------------------------------------------------------------ 12. Armadilhas
S[11]["title"] = "12. As 10 Armadilhas Mais Comuns de Direito Administrativo"
S[11]["content"] = "Quadro com as armadilhas mais frequentes de Direito Administrativo em provas."
b = bul(S[11], "Pegadinha 8")
b[0] = "Pegadinha 8: PPP Exige R$ 10 Milhões e Prazo de 5 a 35 Anos"
b[1] = "Não é permitida Parceria Público-Privada com valor inferior a R$ 10 milhões nem com prestação de serviço inferior a 5 anos; o teto de vigência é de 35 anos, incluída a prorrogação."
S[11]["tip"] = ["Síntese Final de Direito Administrativo",
                "Improbidade só com dolo; prescrição da LIA em 8 anos desde o fato; licitação julga antes de habilitar; PPP de R$ 10 milhões e 5 a 35 anos; servidor responde em regresso só com dolo ou culpa; na Bahia, advertência prescreve em 180 dias."]

# ------------------------------------------------------------ novas seções
S.append({
    "title": "13. Princípios e Processo Administrativo (Lei nº 9.784/1999)",
    "content": "Base que a apostila pressupunha e não explicitava. A Lei 9.784/1999 regula o processo administrativo federal; a Bahia tem lei própria (Lei Estadual nº 12.209/2011), que segue a mesma estrutura e deve ser conferida quando o edital sair.",
    "bullets": [
        ["Princípios Expressos (CF, art. 37, caput): LIMPE",
         "Legalidade (a Administração só faz o que a lei autoriza), Impessoalidade (finalidade pública, vedada a promoção pessoal), Moralidade, Publicidade e Eficiência (incluída pela EC 19/1998). A Lei 9.784/1999 (art. 2º) acrescenta finalidade, motivação, razoabilidade, proporcionalidade, ampla defesa, contraditório, segurança jurídica e interesse público."],
        ["Delegação e Avocação (arts. 11 a 15)",
         "A competência é irrenunciável, mas pode ser delegada, salvo três matérias (art. 13): edição de atos de caráter normativo, decisão de recursos administrativos e matérias de competência exclusiva. A avocação é temporária e excepcional, por motivos relevantes devidamente justificados."],
        ["Recurso Administrativo (arts. 56 a 59)",
         "Cabe por razões de legalidade e de mérito, tramita por no máximo três instâncias, salvo disposição legal diversa, e não depende de caução. Prazo de 10 dias para recorrer, contado da ciência ou da divulgação oficial da decisão; a decisão do recurso sai em até 30 dias, prorrogáveis por igual período."],
        ["Anulação, Convalidação e Decadência (arts. 53 a 55)",
         "A Administração deve anular os atos ilegais e pode revogar os inconvenientes ou inoportunos (art. 53). O direito de anular atos favoráveis aos destinatários decai em 5 anos, salvo má-fé (art. 54). Atos com defeitos sanáveis podem ser convalidados quando não houver lesão ao interesse público nem prejuízo a terceiros (art. 55)."],
    ],
    "tip": ["Teste rápido do art. 13",
            "Mnemônico CE-NO-RA: Competência Exclusiva, atos NOrmativos e Recursos Administrativos não se delegam. Fora disso, a delegação é a regra."],
})

S.append({
    "title": "14. Como a Cesgranrio Cobra Direito Administrativo",
    "content": "Padrão observado nas questões reais de Direito Administrativo e de legislação administrativa da Cesgranrio presentes no simulado: BNDES 2024 (Direito, questão 64) e CNU 2024 (bloco 4, questão 7; bloco 6, questões 17 e 20). A amostra é pequena; o padrão coincide com o das questões de legislação dos mesmos cadernos. No simulado, use \"Somente Cesgranrio\".",
    "bullets": [
        ["1. Caso Curto e \"Nos Termos da Lei nº...\"",
         "O enunciado traz uma situação breve (o BNDES contratou manutenção de informática; o secretário municipal pesquisa normas) e pergunta o que diz a lei, citada pelo número e às vezes pelo capítulo. A resposta é a literalidade do dispositivo, sem divergência doutrinária: o art. 121 da Lei 14.133 (encargos do contratado), o art. 35 da Lei 8.987 (extinção da concessão), o art. 8º da Lei 11.107 (contrato de rateio)."],
        ["2. Distratores que Parecem do Mesmo Rol",
         "As alternativas erradas trazem institutos vizinhos que não estão na lista legal: intervenção no lugar de encampação, concordata ou fusão no lugar de falência. Saber as listas de cor (extinção da concessão, formas de provimento, penalidades, modalidades de licitação) resolve a questão."],
        ["3. Rol Fatiado e Alternativa que Reúne Tudo",
         "Na questão do art. 121, quatro alternativas atribuíam à Administração um encargo cada (fiscal, trabalhista, comercial, previdenciário), e a correta dizia que \"somente o contratado\" responde por todos. Quando quatro alternativas dividem uma lista e a quinta a reúne, confira se a regra da lei é a do conjunto."],
        ["4. Itens I a IV com \"SOMENTE\"",
         "Formato \"são passíveis de acesso público SOMENTE os itens\", com combinações nas alternativas (CNU 2024, bloco 4, questão 7, sobre a LAI). Elimine pelo item de que você tem certeza: um único item errado derruba todas as combinações que o contêm."],
        ["5. Ressalvas Absolutas nas Erradas",
         "Alternativas com \"tão somente\", \"dispensa a necessidade\" ou com limitação de escopo inventada (\"limitado às áreas de saúde, educação, segurança e infraestrutura\") costumam estar erradas (CNU 2024, bloco 6, questão 20)."],
    ],
    "tip": ["Estratégia de Prova",
            "Para o Estatuto da Bahia e a Lei 14.133, decore números: prazos de prescrição, limites de 25% e 50%, 5, 10, 15 e 35 anos de vigência, faixa de 0,5% a 30% da multa. A Cesgranrio cobra a lei pela letra, e um prazo vizinho basta para tornar a alternativa errada. No Estatuto da Bahia, desconfie de regras que você lembra da Lei 8.112/1990."],
})

ap["subtitle"] = ("Organização do Estado, Atos e Poderes, Lei 14.133/2021, Concessões e PPPs, Responsabilidade Civil, Nova LIA, "
                  "Estatuto da Bahia, LAI, Processo Administrativo e como a Cesgranrio cobra")

json.dump(dados, open(ARQ, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"Apostila de Direito Administrativo atualizada: {len(S)} seções.")
