"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Língua Portuguesa.

1. Ajustes factuais da releitura de 01/12/2026: regra de acentuação das paroxítonas (faltava -em/-ens), "alerta"
   (divergência entre gramáticas), vírgula com adjunto adverbial deslocado (recomendação, não regra fixa).
2. Tópicos cobrados nas 25 questões reais de Português da Cesgranrio do banco (BNDES 2024, básicas 21 a 30;
   CNU 2024, bloco 8, 1 a 15) que a apostila não tratava: valor do futuro do pretérito, adjetivo avaliativo,
   hífen com prefixos, prefixos de negação e emprego de "onde".
3. Retira as menções de estilo a outras bancas e cria a seção "Como a Cesgranrio cobra Português".
Idempotente. Relatório: dados/auditoria_apostilas/25_portugues_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_25_portugues_cesgranrio.py
"""
import json
import os
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
dados = json.load(open(ARQ, encoding="utf-8"))
ap = next(a for a in dados if "Portuguesa" in a["title"])
S = ap["sections"]

if any(s["title"].startswith("14. Como a Cesgranrio") for s in S):
    print("Apostila de Português já atualizada para a Cesgranrio; nada a fazer.")
    sys.exit(0)


def bul(sec, inicio):
    return next(b for b in sec["bullets"] if b[0].strip().startswith(inicio))


def trocar(txt, velho, novo):
    assert velho in txt, "trecho não encontrado: " + velho[:80]
    return txt.replace(velho, novo)


# ---------------------------------------------------------------- ajustes
S[0]["tip"] = ["Alerta de Prova - Inferência",
               "Quando o enunciado disser 'Depreende-se do texto', a resposta NÃO estará necessariamente escrita com as mesmas palavras, mas decorre de uma dedução lógica permitida pelas premissas do texto. Na Cesgranrio, a alternativa certa costuma ser uma paráfrase fiel de um trecho; as erradas extrapolam, invertem a relação ou atribuem ao texto o que ele não diz."]

b = bul(S[4], "Palavras Especiais de Concordância")
b[1] = trocar(b[1], "3. 'Menos' e 'Alerta': São palavras SEMPRE INVARIÁVEIS ('Havia menos pessoas', 'Os policiais estavam alerta').",
              "3. 'Menos' é sempre invariável ('Havia menos pessoas'; 'menas' não existe). 'Alerta' é tradicionalmente tratado como advérbio invariável ('Os policiais estavam alerta'), mas gramáticas recentes aceitam a flexão como adjetivo ('estavam alertas'); em prova, a forma invariável é a mais segura.")

b = bul(S[8], "Casos Obrigatórios de Emprego da Vírgula")
b[1] = trocar(b[1], "3. Isolar Adjuntos Adverbiais deslocados de grande extensão (três ou mais palavras);",
              "3. Isolar Adjuntos Adverbiais deslocados, sobretudo os longos (nos curtos, a vírgula é facultativa; o critério de três palavras é recomendação didática, não regra da gramática);")

b = bul(S[9], "Acentuação Gráfica")
b[1] = trocar(b[1], "Paroxítonas recebem acento quando terminadas em qualquer som EXCETO 'a(s)', 'e(s)' e 'o(s)' ('túnel', 'fácil', 'órgão', 'álbum');",
              "Paroxítonas recebem acento quando NÃO terminadas em 'a(s)', 'e(s)', 'o(s)' e 'em/ens' ('túnel', 'fácil', 'órgão', 'álbum', 'história'); por isso 'item', 'jovem', 'imagem' e 'itens' não têm acento;")

S[11]["title"] = "12. As 10 Armadilhas Mais Comuns de Língua Portuguesa"
S[11]["content"] = "Quadro com as armadilhas gramaticais e estilísticas mais frequentes em provas de Língua Portuguesa."
b = bul(S[11], "Pegadinha 9")
b[0] = "Pegadinha 9: 'Menos' Nunca Vai para o Feminino ou Plural"
b[1] = "'Menas' não existe na norma culta: 'Havia menos pessoas'. (Sobre 'alerta', ver a seção 5: há divergência entre gramáticas.)"

# ---------------------------------------------------------------- novas seções
S.append({
    "title": "13. Tópicos Cobrados pela Cesgranrio: Valores Verbais, Hífen, Prefixos e 'Onde'",
    "content": "Assuntos que apareceram nas questões reais de Português da Cesgranrio (BNDES 2024 e CNU 2024) e que completam as seções anteriores.",
    "bullets": [
        ["Valores dos Tempos Verbais: Futuro do Pretérito",
         "O futuro do pretérito ('seria', 'faria') exprime fato hipotético, possível sob condição expressa ou implícita, e também atenua ou torna polida a afirmação. Em 'Rocha diz que, como antropólogo, seria inconsequente tentar predizer o que veremos', o valor é de possibilidade ou hipótese (se ele tentasse predizer). Não exprime permissão, obrigatoriedade, necessidade nem compromisso, que dependem de verbos ou locuções como 'poder', 'dever', 'ter de', 'ser necessário' (BNDES 2024, questão 23)."],
        ["Adjetivo Classificatório versus Avaliativo (Modalização)",
         "O adjetivo classificatório delimita ou descreve sem juízo de valor ('produção científica', 'indústria moderna', 'aquecimento global'). O avaliativo revela a opinião do autor ('pergunta simplória', 'feitos extraordinários'). Questões pedem qual adjetivo expressa a opinião do autor (CNU 2024, bloco 8, questão 7)."],
        ["Hífen com Prefixos (Acordo de 1990)",
         "Usa-se hífen quando o prefixo termina na mesma vogal que inicia o segundo elemento (anti-inflamatório, micro-ondas, contra-ataque) e quando o segundo elemento começa por h (auto-hipnose, pré-história). Não se usa quando as vogais são diferentes (autoestima, extraoficial, semiaberto, antiaéreo). Se o prefixo termina em vogal e o segundo elemento começa por r ou s, dobra-se a consoante, sem hífen (antissocial, contrarregra). Os prefixos tônicos pré-, pós- e pró- levam hífen (pré-escolar, pós-graduação). Prefixo terminado na mesma consoante que inicia o segundo elemento leva hífen (inter-racial, sub-base). Exemplo real: CNU 2024, bloco 8, questão 9 (anti-inflamatório, auto-hipnose e micro-ondas)."],
        ["Prefixos de Negação",
         "Expressam negação ou privação os prefixos des- (descrença, desigualdade), in-/im-/i- (inconveniência, impaciência, ilegal) e a-/an- (amoral, anarquia). Atenção: nem todo 'des' ou 'in' inicial é prefixo de negação; em 'desenvolvimento', 'descrição', 'invasão' e 'infecção' não há ideia de negar a base (CNU 2024, bloco 8, questão 14)."],
        ["Pronome Relativo 'Onde'",
         "Na norma-padrão, 'onde' retoma lugar físico ('os biomas onde há mais ameaças'). Para tempo, usa-se 'em que' ('época em que'); para outros antecedentes, 'no qual', 'pelo qual', 'para o qual' ('estudos pelos quais', 'serviços entre os quais'). Exemplo real: CNU 2024, bloco 8, questão 15."],
        ["Conectivos Conclusivos e Causais em Substituição",
         "'Portanto', 'logo', 'por conseguinte' e 'pois' (posposto ao verbo) são conclusivos e se substituem entre si. 'Porquanto' e 'uma vez que' são causais; 'à medida que' é proporcional; 'no entanto' é adversativo. Exemplo real: CNU 2024, bloco 8, questão 10 ('portanto' = 'por conseguinte')."],
    ],
    "tip": ["Teste rápido do 'onde'",
            "Troque 'onde' por 'no lugar em que'. Se a frase continuar fazendo sentido, o uso está correto; se não, use 'em que' ou 'no qual'."],
})

S.append({
    "title": "14. Como a Cesgranrio Cobra Português",
    "content": "Padrão observado nas 25 questões reais de Português da Cesgranrio presentes no simulado: BNDES 2024 (nível superior, questões 21 a 30) e CNU 2024 (bloco 8, nível intermediário, questões 1 a 15). No simulado, use \"Somente Cesgranrio\".",
    "bullets": [
        ["1. Um Texto-Base Longo e Várias Questões sobre Ele",
         "As provas trazem um texto único, de divulgação científica ou jornalística (consumo e pertencimento no BNDES; ciência e tecnologia no CNU), seguido de 10 a 15 questões. Parte é de interpretação e parte usa frases autorais sobre o mesmo tema para cobrar a norma-padrão."],
        ["2. Interpretação por Paráfrase e Relação entre Partes",
         "As questões pedem a relação entre ideias ('Essa relação se baseia na ideia de que...'), a relação entre passado, presente e futuro no texto, o recurso argumentativo principal e informações explícitas. A alternativa certa parafraseia um trecho; as erradas invertem a relação, extrapolam ou trocam o tema de um parágrafo pelo de outro (BNDES 2024, questões 21, 22 e 27; CNU 2024, questões 1, 2 e 4)."],
        ["3. Progressão Temática",
         "\"Depois de explicar X, desenvolve-se a ideia de que...\": localize o parágrafo de X e leia o seguinte. As alternativas erradas são ideias verdadeiras do texto, mas de outros parágrafos, anteriores (BNDES 2024, questão 24; CNU 2024, questão 3)."],
        ["4. Termo Destacado em Negrito",
         "A banca destaca um termo e pergunta o referente de um pronome (com o referente proposto entre colchetes), o valor de um tempo verbal, de um adjetivo ou de um conectivo, ou a função do 'que'. Nas questões de referente, quatro alternativas indicam um termo próximo, mas errado (BNDES 2024, questões 23 e 30; CNU 2024, questões 5, 6, 7 e 10)."],
        ["5. Norma-Padrão em Cinco Frases, Só uma Correta",
         "\"Respeita-se a norma-padrão em:\" com cinco frases autorais. Na pontuação, a maior parte das alternativas erradas separa o sujeito do verbo por vírgula, às vezes por uma vírgula esquecida no fim de um termo intercalado (BNDES 2024, questão 25; CNU 2024, questão 12). Na concordância, os erros plantados são 'haverão' no sentido de existir, verbo no plural com núcleo singular, sujeito composto anteposto com verbo no singular e voz passiva sintética sem concordância ('criou-se inúmeros programas') (BNDES 2024, questão 26; CNU 2024, questões 8 e 13)."],
    ],
    "tip": ["Estratégia de Prova",
            "Nas questões de vírgula, procure primeiro o sujeito e o verbo de cada frase: se houver vírgula sozinha entre eles, a alternativa está errada. Nas de interpretação, volte ao parágrafo citado antes de ler as alternativas."],
})

ap["subtitle"] = ("Interpretação e Tipologia, Coesão e Conectivos, Concordância, Regência, Crase, Pontuação, Redação Oficial, "
                  "Ortografia e Hífen, Valores Verbais e como a Cesgranrio cobra")

json.dump(dados, open(ARQ, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"Apostila de Português atualizada: {len(S)} seções.")
