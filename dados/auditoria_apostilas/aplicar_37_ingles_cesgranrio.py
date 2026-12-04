"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Inglês Técnico para Tecnologia da Informação.

1. Correções da releitura de 03/12/2026: "deploy" dado como exemplo do prefixo de- (não é); referência pronominal
   descrita por "número e gênero" (substantivos ingleses não têm gênero gramatical); regra de although e despite
   imprecisa; -ing descrito só como "quem causa"; notice e compromise sem o falso cognato correspondente;
   "A conferir" ainda tratava a banca da SEFAZ-BA como desconhecida e citava FCC e CEBRASPE.
2. Acréscimos: sufixo -er com duplo papel (agente e comparativo) e palavras terminadas em -er sem sufixo
   (BNDES 2024, básicos, 32); RFC 8174; formato Cesgranrio nas seções 1 e 10. Seções novas 12 (Treino 3, texto
   original com cinco questões de múltipla escolha no formato da banca) e 13 ("Como a Cesgranrio cobra", com as
   5 questões reais do BNDES 2024, básicos, 31 a 35); referências passam a 14.
Idempotente. Relatório: dados/auditoria_apostilas/37_ingles_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_37_ingles_cesgranrio.py
"""
import json
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261203_antes_ingles.json")
with open(ARQ, encoding="utf-8") as f:
    dados = json.load(f)
ap = next(a for a in dados if a["title"] == "Manual: Inglês Técnico para Tecnologia da Informação")
S = ap["sections"]

if any(s["title"].startswith("13. Como a Cesgranrio") for s in S):
    print("Apostila de Inglês já atualizada para a Cesgranrio; nada a fazer.")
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


# ------------------------------------------------------------ 1. Formato da banca
s1 = sec("1. Estratégias")
s1["content"] = s1["content"] + (" Na Cesgranrio, banca escolhida para a SEFAZ-BA, são questões de múltipla escolha com cinco alternativas, "
                                 "com enunciado e alternativas em inglês (seção 13).")
b = bul(s1, "Tipos de itens mais comuns")
b[1] = b[1] + " Na Cesgranrio aparecem também formação de palavras (prefixo ou sufixo igual ao de outra palavra) e função de um conectivo."

# ------------------------------------------------------------ 2. although/despite e referência
s2 = sec("2. Conectivos")
b = bul(s2, "Contraste e concessão")
b[1] = trocar(b[1], 'Depois de "although" e "despite", a ideia seguinte costuma contrastar com a anterior.',
              'Em "Although X, Y" e "Despite X, Y", a oração principal (Y) contraria o que X levaria a esperar. "Although" e "even though" '
              'introduzem oração com verbo; "despite" e "in spite of" vêm seguidos de substantivo ou de forma em -ing.')
b = bul(s2, "Palavras de referência")
b[1] = trocar(b[1], "procure o substantivo compatível em número e gênero na frase anterior.",
              "procure, antes do pronome, o substantivo compatível em número (it e its para singular; they, them e their para plural) e "
              "no tipo (who para pessoas, which para coisas). Substantivos ingleses não têm gênero gramatical; he e she só retomam pessoas "
              "(ou animais tratados como tal). Na questão 34 do BNDES 2024, 'its wood' retoma 'this palm tree', e não 'indigenous peoples', que é plural.")

# ------------------------------------------------------------ 3. -ing
s3 = sec("3. Tempos Verbais")
b = bul(s3, "Formas em -ing e -ed como adjetivos")
b[1] = trocar(b[1], "-ing: quem causa (", "-ing: sentido ativo, de quem causa ou de algo em andamento (")

# ------------------------------------------------------------ 4. RFC 8174
s4 = sec("4. Verbos Modais")
b = bul(s4, "Palavras-chave da RFC 2119")
b[1] = b[1] + (" A RFC 8174 (2017) esclareceu que esses termos só têm o sentido normativo quando escritos em maiúsculas; as duas RFCs formam "
               "o BCP 14.")

# ------------------------------------------------------------ 6. de- e -er
s6 = sec("6. Formação de Palavras")
b = bul(s6, "Prefixos")
b[1] = trocar(b[1], "de- (inverso: decrypt, deploy/undeploy)",
              "de- (inverso ou retirada: decrypt, decompress, deprovision; 'deploy' não tem esse prefixo, e seu inverso, 'undeploy', usa un-)")
b = bul(s6, "Sufixos")
b[1] = b[1] + (" O sufixo -er tem dois papéis: agente (server, scanner) e comparativo de adjetivos curtos (deeper, wider, stronger, faster). "
               "Há palavras que só terminam em -er, sem sufixo (water, together, never). Na questão 32 do BNDES 2024, 'deeper' e 'wider' "
               "levam o -er comparativo, o mesmo de 'stronger'; 'water' e 'together' são distratores, e 'wired' tem -ed.")

# ------------------------------------------------------------ 7. notice e compromise
s7 = sec("7. Falsos Cognatos")
b = bul(s7, "Falsos cognatos gerais")
b[1] = trocar(b[1], "notice (notar ou aviso)", "notice (notar ou aviso; notícia é news)")
b = bul(s7, "Falsos cognatos em textos técnicos")
b[1] = trocar(b[1], "compromise (concessão, e também comprometer)",
              "compromise (concessão, e também comprometer, como em 'a compromised server'; compromisso é commitment ou appointment)")

# ------------------------------------------------------------ 10. formato
s10 = sec("10. Treino 1")
s10["content"] = s10["content"] + (" O formato certo ou errado é o do CEBRASPE; a Cesgranrio usa cinco alternativas, treinadas na seção 12. "
                                   "Os dois formatos exercitam a mesma habilidade de achar o trecho de apoio.")

# ------------------------------------------------------------ novas seções antes das referências
ref = S.pop()
assert ref["title"].startswith("12. Referências")

TEXTO = ("Legacy tax systems: modernize or replace? Many tax administrations still run core systems written decades ago. These platforms "
         "process millions of returns every year, yet few of the people who built them are still around. Replacing them all at once is "
         "tempting, but large 'big bang' migrations have a poor track record: budgets grow, deadlines slip and the old system must keep "
         "running anyway. For this reason, a growing number of agencies prefer an incremental approach. They wrap the legacy core with "
         "modern APIs, move one service at a time to the new platform and switch traffic gradually. Nevertheless, this strategy is not free "
         "of risk. Running two systems in parallel increases operating costs, and teams must keep data consistent between them. Experts "
         "therefore recommend clear milestones and an exit date for the old platform; otherwise, the 'temporary' coexistence may last indefinitely.")

S.append({
    "title": "12. Treino 3: Texto no Formato da Cesgranrio",
    "content": "Texto original, escrito para esta apostila, seguido de cinco questões de múltipla escolha nos tipos que a Cesgranrio usou no "
               "BNDES 2024: propósito do texto, sentido de palavra, referência pronominal, função de conectivo e formação de palavras. "
               "Responda antes de ler o gabarito.",
    "bullets": [
        ["Texto F", TEXTO],
        ["Questão 1",
         "The main purpose of the text is to (A) argue that legacy tax systems should be kept unchanged because they are reliable. (B) discuss "
         "an incremental alternative to replacing legacy tax systems all at once, including its risks. (C) report the failure of a specific tax "
         "administration that migrated its system. (D) explain how APIs are written in modern programming languages. (E) recommend big bang "
         "migrations as the safest option for tax agencies."],
        ["Questão 2",
         "In \"few of the people who built them are still around\", the word \"few\" means (A) a large number of (B) all of (C) none of "
         "(D) not many (E) several of"],
        ["Questão 3",
         "In \"They wrap the legacy core with modern APIs\", the pronoun \"They\" refers to (A) budgets (B) deadlines (C) agencies "
         "(D) migrations (E) people"],
        ["Questão 4",
         "In \"Nevertheless, this strategy is not free of risk\", the connective \"Nevertheless\" introduces a/an (A) addition (B) example "
         "(C) contrast (D) cause (E) conclusion"],
        ["Questão 5",
         "The word \"indefinitely\" is formed with a prefix that has the same meaning as the prefix in (A) interface (B) overload "
         "(C) preprocess (D) rebuild (E) unavailable"],
        ["Gabarito e justificativa",
         "1) B: o texto compara a troca de uma vez ('big bang') com a abordagem gradual e aponta os riscos desta ('not free of risk'); "
         "não fala de uma administração específica (C) nem defende o 'big bang' (E). 2) D: 'few', sem artigo, é 'poucos, quase nenhum'; "
         "'a few' seria 'alguns'. 3) C: 'They' retoma o sujeito plural da frase anterior, 'a growing number of agencies'. 4) C: "
         "'Nevertheless' contrapõe a vantagem descrita antes ao risco que vem depois. 5) E: in- e un- são prefixos de negação "
         "(indefinite, unavailable); inter- é 'entre', over- é excesso, pre- é anterioridade e re- é repetição."],
    ],
    "tip": ["Volte ao Texto em Cada Questão",
            "As alternativas erradas da Cesgranrio costumam trazer informação que o texto não dá (uma empresa, um país, uma opinião). Se a "
            "alternativa acrescenta algo que você não acha no texto, descarte."],
})

S.append({
    "title": "13. Como a Cesgranrio Cobra Inglês",
    "content": "Base real: as 5 questões de Língua Inglesa do BNDES 2024 (Conhecimentos Básicos, questões 31 a 35, 1 ponto cada), as mesmas "
               "em todos os cadernos do concurso e todas no banco do simulado. O CNU 2024 não teve inglês. Com uma única prova como fonte, "
               "os padrões abaixo devem ser lidos com cautela.",
    "bullets": [
        ["1. Texto Jornalístico, Não Manual Técnico",
         "O texto do BNDES 2024 foi um artigo do Fórum Econômico Mundial sobre negócios regenerativos, adaptado, com cerca de 700 palavras em oito "
         "parágrafos numerados. Enunciados e alternativas estavam em inglês. Mesmo com o rótulo 'inglês técnico' em outros editais, treine "
         "também textos de economia, gestão e sustentabilidade."],
        ["2. Uma Questão de Propósito do Texto",
         "Questão 31 (gabarito C): 'The main purpose of the text is to'. As erradas exageram (repudiate, disavow), inventam fatos (teoria nunca "
         "aplicada) ou invertem a tese (regeneração como oposta à sustentabilidade, quando o texto diz que vai além dela)."],
        ["3. Formação de Palavras",
         "Questão 32 (gabarito D): o sufixo -er de 'deeper' e 'wider' é o mesmo de 'stronger'. Distratores terminados em -er sem sufixo "
         "(water, together) e com outra terminação (delay, wired). Ver seção 6."],
        ["4. Sentido no Contexto",
         "Questão 33 (gabarito A): 'simultaneously' significa 'at the same time'. As erradas são expressões de tempo ou modo plausíveis, mas "
         "diferentes (on a daily basis, during asymmetric periods)."],
        ["5. Referência Pronominal",
         "Questão 34 (gabarito D): 'its' retoma 'palm tree'. O distrator mais forte é 'indigenous peoples', o sujeito da frase, que é plural "
         "e por isso pediria 'their'. Ver seção 2."],
        ["6. Função do Conectivo",
         "Questão 35 (gabarito B): 'for instance' indica exemplo. As alternativas são as relações clássicas (result, example, opposition, "
         "condition, purpose); a lista de conectivos da seção 2 resolve."],
    ],
    "tip": ["Estratégia de Prova",
            "Leia primeiro as cinco perguntas: quatro delas citam o parágrafo e o trecho, e podem ser respondidas lendo só aquele ponto. Deixe "
            "a de propósito do texto por último, depois de ter passado pelo texto inteiro."],
})

ref["title"] = "14. Referências e Conferência"
ref["content"] = ("Conferência realizada em 21/09/2026, com aprofundamento em 22/09/2026 (seção 11) e revisão para o padrão Cesgranrio em "
                  "03/12/2026 (seções 12 e 13 e ajustes nas anteriores). Apostila criada a partir do programa SEFAZ-CE 2026 (FCC), que cita "
                  "\"Inglês Técnico\" na área de Tecnologia da Informação.")
b = bul(ref, "Referências")
b[1] = b[1] + " Revisão de 03/12/2026: RFC 8174; caderno e gabarito oficiais do BNDES 2024 (Conhecimentos Básicos, Língua Inglesa)."
b = bul(ref, "Sobre os textos de treino")
b[1] = b[1] + " O Texto F (seção 12) também é original; só a seção 13 trata de questões reais, citadas pelo número."
b = bul(ref, "A conferir")
b[1] = ("A Cesgranrio foi escolhida como banca da SEFAZ-BA em 22/09/2026, mas o edital ainda não saiu. Conferir no edital se haverá "
        "Língua Inglesa, quantas questões, com que peso e se o texto será técnico ou geral.")
ref["bullets"].append(
    ["Corrigido na revisão de 03/12/2026",
     "'deploy' dado como exemplo do prefixo de-; referência pronominal por 'número e gênero'; regra de although e despite; sentido das formas "
     "em -ing; falsos cognatos de notice e compromise; banca da SEFAZ-BA tratada como desconhecida."])
S.append(ref)

ap["subtitle"] = ap["subtitle"] + ", Treino no Formato da Banca e como a Cesgranrio cobra"

with open(ARQ, "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)
print(f"Apostila de Inglês atualizada: {len(S)} seções.")
