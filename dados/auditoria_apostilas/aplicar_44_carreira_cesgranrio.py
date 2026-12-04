"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Carreira e Auditoria Fiscal na Especialidade TI (última da fase).

Apostila de orientação, sem questão real própria. Correções: afirmações sem fonte reescritas (competência para lançar,
blindagem constitucional, tecnólogos, peso de Português, faixa de mínimos), cargo de controle interno confundido com
administração tributária, PMBOK 8ª edição, dicas atribuídas a FCC, CEBRASPE e FGV, situação do concurso da SEFAZ-BA
(banca Cesgranrio, edital não publicado, conferido na web em 03/12/2026). Seções novas 11 (o concurso SEFAZ-BA com a
Cesgranrio), 12 (Como a Cesgranrio cobra, a partir de dados/perfil_cesgranrio.md e das 214 questões reais do banco) e
13 (referências).
Idempotente. Relatório: dados/auditoria_apostilas/44_carreira_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_44_carreira_cesgranrio.py
"""
import json
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261203_antes_carreira.json")
with open(ARQ, encoding="utf-8") as f:
    dados = json.load(f)
ap = next(a for a in dados if a["title"] == "Manual: Carreira e Auditoria Fiscal na Especialidade TI")
S = ap["sections"]

if any(s["title"].startswith("12. Como a Cesgranrio") for s in S):
    print("Apostila de Carreira já atualizada para a Cesgranrio; nada a fazer.")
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


# ------------------------------------------------------------ 1. perfil
s1 = sec("1. Perfil Institucional")
bul(s1, "Poder de Fiscalização")[1] = (
    "A autoridade fiscal pode examinar livros, arquivos, documentos e mercadorias (CTN, art. 195), requisitar informações a "
    "terceiros (art. 197) e, com procedimento fiscal instaurado, examinar dados bancários (LC nº 105/2001, art. 6º). Na "
    "especialidade de TI, isso se traduz em cruzar documentos fiscais eletrônicos (NF-e, NFC-e, EFD) e montar malhas de "
    "fiscalização, sempre sob o sigilo do art. 198 do CTN.")
bul(s1, "Estabilidade e Blindagem")[:] = [
    "Administração Tributária na Constituição",
    "A CF trata as administrações tributárias como atividades essenciais ao funcionamento do Estado, exercidas por servidores de "
    "carreiras específicas, com recursos prioritários (art. 37, XXII). A estabilidade segue o art. 41 (três anos de efetivo "
    "exercício e avaliação especial de desempenho). Autonomia técnica não significa ausência de controle: o lançamento é "
    "atividade vinculada (CTN, art. 142)."]

# ------------------------------------------------------------ 3. analista x auditor
s3 = sec("3. Distorções Comuns")
bul(s3, "Competência Tributária Exclusiva")[:] = [
    "Competência para Constituir o Crédito",
    "O lançamento é privativo da autoridade administrativa (CTN, art. 142), e a lei de cada Estado define quais cargos o exercem. "
    "Na Bahia, as atribuições do Auditor Fiscal e do Agente de Tributos Estaduais estão na lei da carreira; conferir no edital o "
    "que cabe a cada cargo, inclusive a lavratura de autos de infração. O Analista de TI de outros órgãos não tem essa competência."]
s3["tip"] = ["Cuidado com Nomenclaturas",
             "Cargos como Auditor Federal de Finanças e Controle (CGU) ou auditor de controle externo (tribunais de contas) são "
             "de controle, e não de administração tributária. Examine o rol de atribuições no edital para confirmar se o cargo "
             "pertence à carreira fiscal."]

# ------------------------------------------------------------ 4. requisitos
s4 = sec("4. Requisitos de Ingresso")
bul(s4, "Aceitabilidade de Cursos Tecnólogos")[1] = (
    "Aceitar ou não cursos superiores de tecnologia depende da lei da carreira e do edital de cada Estado; não há regra geral. "
    "Conferir no edital da SEFAZ-BA a formação exigida para cada cargo e especialidade.")

# ------------------------------------------------------------ 5. matriz de TI
s5 = sec("5. A Matriz Geral")
trocar(bul(s5, "Governança e Gerenciamento"), 1, "Guia PMBOK 7ª edição", "Guia PMBOK (8ª edição, de 2025)")
s5["tip"] = ["Estratégia de Domínio Transversal",
             "Não espere dominar cada subárea de TI para começar a resolver questões. Comece pelas questões reais da Cesgranrio "
             "(BNDES 2024 e CNU 2024, já no banco do app) para ver os recortes que a banca cobra, e use as de outras bancas como "
             "treino de conteúdo."]

# ------------------------------------------------------------ 6. disciplinas básicas
s6 = sec("6. Disciplinas Básicas")
bul(s6, "Língua Portuguesa")[1] = (
    "Interpretação de texto, gramática aplicada e redação oficial, no perfil da banca. O peso e o uso como critério de desempate "
    "dependem do edital. Na Cesgranrio, a maior parte das questões de Português do BNDES 2024 e do CNU 2024 parte de um texto-base.")
s6["tip"] = ["Regra dos Mínimos por Módulo",
             "Muitos editais exigem aproveitamento mínimo por disciplina ou por grupo, com percentual definido em cada edital. "
             "Distribua a carga semanal para não abandonar as matérias fiscais complementares."]

# ------------------------------------------------------------ 7. discursiva
s7 = sec("7. Preparação Estratégica")
s7["bullets"].append([
    "Formatos Reais da Cesgranrio",
    "No BNDES 2024 (Analista): 5 questões de 10 pontos, sendo a primeira um texto dissertativo de 20 a 25 linhas sobre dados e as "
    "demais casos curtos com itens a), b), c) e valor por item. No CNU 2024: um texto dissertativo por bloco, de 35 a 40 linhas, "
    "sobre caso ou dados. O padrão de resposta lista os elementos esperados ('Espera-se que o candidato...'). As 15 discursivas "
    "reais da banca estão no módulo de discursiva do app. Para a SEFAZ-BA, a existência e o formato da discursiva dependem do edital."])
s7["tip"] = ["Espelho de Correção da Cesgranrio",
             "A banca pontua por elemento esperado. Responda cada item em parágrafo próprio, com afirmação direta, cálculo ou "
             "norma explícitos e o termo técnico que o padrão de resposta procura."]

# ------------------------------------------------------------ 8. panorama
s8 = sec("8. Panorama")
bul(s8, "SEFAZ-BA")[1] = (
    "Banca: Fundação Cesgranrio, escolhida em 22/09/2026, segundo o Sindsefaz e portais de concursos. Vagas autorizadas no DOE de "
    "24/03/2026: 187 (100 de Auditor Fiscal e 87 de Agente de Tributos Estaduais). Edital não publicado até 03/12/2026, e sem data "
    "oficial; acompanhar o Diário Oficial do Estado, o site da SEFAZ-BA e o da Cesgranrio.")

# ------------------------------------------------------------ 9 e 10. método e plano
s9 = sec("9. Metodologia")
trocar(bul(s9, "Resolução Massiva"), 1, "com foco na banca examinadora contratada.",
       "com foco na banca contratada: para a SEFAZ-BA, as questões reais da Cesgranrio no modo 'Padrão Cesgranrio' do simulado.")
s10 = sec("10. Plano de Ação")
trocar(bul(s10, "Marco 1"), 1, "Realização de uma prova anterior completa da banca do edital-alvo (ou de banca equivalente)",
       "Realização de uma prova anterior completa da banca (para a Cesgranrio, os cadernos do BNDES 2024 e do CNU 2024)")
trocar(bul(s10, "Marco 2"), 1, "Segurança e Governança (COBIT/ITIL).",
       "Segurança e Governança (COBIT/ITIL). No banco de questões reais da Cesgranrio, Segurança da Informação é a disciplina "
       "de TI com mais questões (37).")

# ------------------------------------------------------------ 11, 12, 13
S.append({
    "title": "11. O Concurso da SEFAZ-BA com a Cesgranrio",
    "content": "O que se sabe e o que ainda depende do edital, na data desta revisão (03/12/2026).",
    "bullets": [
        ["O que Está Definido",
         "Banca Cesgranrio; 187 vagas autorizadas (100 de Auditor Fiscal e 87 de Agente de Tributos Estaduais); comissões do concurso "
         "formadas. Notícias de setembro mencionavam 200 vagas: vale o número do edital."],
        ["O que Depende do Edital",
         "Número de questões e pesos; mínimos por disciplina; existência, formato e peso de discursiva; penalidade por resposta errada; "
         "especialidades do Auditor Fiscal (inclusive a de TI); formação exigida; datas. O simulado do app usa os parâmetros do BNDES "
         "2024 como provisórios."],
        ["Último Concurso como Referência Histórica",
         "O último concurso de Auditor Fiscal da SEFAZ-BA foi organizado pela FCC, em 2019, com área de Tecnologia da Informação; o "
         "de Agente de Tributos Estaduais, pela FGV, em 2022. Até o novo edital, a matriz de conteúdo do app usa o programa da "
         "SEFAZ-BA de 2022 e o da SEFAZ-CE de 2026. O estilo das questões, porém, deve ser treinado na Cesgranrio."],
        ["Outros Certames Federais",
         "BACEN 2024 foi Cebraspe e a última Receita Federal foi FGV. Treinar esses concursos no padrão Cesgranrio seria treinar o "
         "estilo errado; por isso o app aplica o padrão Cesgranrio só à trilha SEFAZ-BA."],
    ],
    "tip": ["Programa Anterior, Estilo de 2024",
            "Até o edital sair, estude pelos programas da matriz do app e treine com questões da Cesgranrio de 2024. Quando o "
            "edital for publicado, o app compara os programas e ajusta pesos e tempo (Fase F)."],
})
S.append({
    "title": "12. Como a Cesgranrio Cobra",
    "content": "Base: perfil da banca construído com material oficial do CNU 2024 e do BNDES 2024 (906 respostas de gabarito e 534 "
               "questões lidas nos cadernos) e as 214 questões reais já no banco do app (145 do BNDES 2024, 69 do CNU 2024). Esta "
               "apostila não tem questão própria: carreira não é disciplina de prova.",
    "bullets": [
        ["1. Formato da Questão",
         "Cinco alternativas, A a E. Cerca de 80% dos enunciados terminam em frase incompleta, completada pela alternativa; pergunta "
         "direta é exceção (9%). Comando negativo (EXCETO, INCORRETA) quase não aparece (0,7%), e itens I, II, III são raros (2%)."],
        ["2. Ordem das Alternativas",
         "Termos curtos em ordem alfabética; valores numéricos em ordem crescente; nos demais casos, a banca tende a dispor as "
         "alternativas da mais curta para a mais longa, por isso a E costuma ser a mais longa. O app mantém essa ordem nas questões reais."],
        ["3. Distratores",
         "As alternativas erradas costumam ser definições corretas de conceitos vizinhos. Estudar por quadro comparativo (por exemplo, "
         "ressalva e adversa, física e psicológica, interseccional e intersetorial) é o que mais ajuda a eliminar alternativas."],
        ["4. Letras do Gabarito e Chute",
         "Nenhuma letra sai mais que as outras (A 19,3%, B 19,8%, C 21,2%, D 20,1%, E 19,7%, sem diferença estatística). A banca "
         "equilibra as letras dentro de cada seção, mas chutar a letra menos marcada dá ganho pequeno e só dentro da mesma parte da "
         "prova; no caderno inteiro, piora. O ganho real está em eliminar alternativas: eliminar uma leva o chute a 25%; duas, a 33%. "
         "Conferir no edital se há penalidade por erro."],
        ["5. Disciplinas com Mais Questões Reais no Banco",
         "Segurança da Informação (37), Língua Portuguesa (25), Finanças Públicas (13), Estatística (13), Igualdade Racial e de Gênero "
         "(11), Engenharia de Software (10), Direito Constitucional (9). Cada apostila tem a seção 'Como a Cesgranrio cobra' com os IDs."],
    ],
    "tip": ["Estratégia de Prova",
            "Leia o enunciado até o fim antes das alternativas, identifique o conceito pedido e elimine os vizinhos. Deixe o chute pela "
            "letra menos marcada só para o desempate final, dentro do mesmo bloco de disciplinas."],
})
S.append({
    "title": "13. Referências e Conferência",
    "content": "Revisão para o padrão Cesgranrio em 03/12/2026, com conferência na web da situação do concurso.",
    "bullets": [
        ["Referências",
         "CF, arts. 37, XXII, e 41; CTN, arts. 142, 195, 197 e 198; LC nº 105/2001, art. 6º; Lei nº 14.133/2021; Lei nº 3.956/1981 "
         "(COTEB) e Decreto nº 7.629/1999 (RPAF), Bahia; Guia PMBOK, 8ª edição; perfil da Cesgranrio do app (dados/perfil_cesgranrio.md), "
         "com cadernos, gabaritos e padrões de resposta oficiais do CNU 2024 e do BNDES 2024; notícias sobre a banca e as vagas da "
         "SEFAZ-BA (Direção Concursos, Folha Dirigida/Qconcursos, JC Concursos, Estratégia)."],
        ["Corrigido na revisão de 03/12/2026",
         "Competência para lançar descrita pela lei da carreira, sem 'competência indelegável' genérica; 'blindagem institucional' "
         "trocada pelo art. 37, XXII, da CF; poder de fiscalização ligado ao CTN e à LC nº 105/2001; tecnólogos e peso de Português "
         "sem generalização; faixa de mínimos sem número; Auditor de Finanças e Controle identificado como cargo de controle; PMBOK "
         "atualizado; dicas sem referência a FCC, CEBRASPE e FGV como modelo de estudo; situação do concurso atualizada."],
        ["A conferir",
         "Tudo o que depende do edital da SEFAZ-BA (estrutura da prova, discursiva, penalidade, especialidades, formação exigida); "
         "atribuições do Auditor Fiscal e do Agente de Tributos na lei da carreira baiana."],
    ],
    "tip": ["Regra de Conteúdo",
            "Este material não afirma nada sem fonte. Se houver divergência com o edital ou a lei vigente, eles prevalecem."],
})

ap["subtitle"] = ap["subtitle"] + ", o Concurso SEFAZ-BA e como a Cesgranrio cobra"

with open(ARQ, "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)
print(f"Apostila de Carreira atualizada: {len(S)} seções.")
