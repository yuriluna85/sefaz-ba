"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Banco de Dados e BI.

1. Correções da releitura de 02/12/2026: definição da 5FN (estava truncada); família de colunas largas
   (Cassandra, HBase) confundida com banco colunar analítico; título de dica que citava outras bancas;
   definições gerais de 2FN e 3FN (todas as chaves candidatas, atributo primo).
2. Acréscimos guiados pelas 10 questões reais da Cesgranrio (BNDES 2024, Desenvolvimento): superchave e
   chave candidata, notação do DER, especialização total e sobreposta, restrições de integridade no
   CREATE TABLE (CHECK), SERIALIZABLE, projeto dimensional de Kimball, tipos de tabela fato, medidas não
   aditivas, metadados do data lake, monitoramento da qualidade por indicadores e a seção
   "Como a Cesgranrio cobra".
Idempotente. Relatório: dados/auditoria_apostilas/30_banco_dados_bi_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_30_banco_dados_bi_cesgranrio.py
"""
import json
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261202_antes_banco_dados.json")
dados = json.load(open(ARQ, encoding="utf-8"))
ap = next(a for a in dados if a["title"] == "Manual: Banco de Dados e BI")
S = ap["sections"]

if any(s["title"].startswith("21. Como a Cesgranrio") for s in S):
    print("Apostila de Banco de Dados e BI já atualizada para a Cesgranrio; nada a fazer.")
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


# ------------------------------------------------------------ 1. Conceitos
s1 = sec("1. Conceitos")
s1["tip"][0] = "Alerta de Prova - Projeção versus SELECT"

# ------------------------------------------------------------ 2. Modelagem ER
s2 = sec("2. Modelagem Entidade")
s2["bullets"].insert(0, [
    "Notação de Chen",
    "Retângulo: entidade (duplo, entidade fraca). Losango: relacionamento, que indica que duas ou mais entidades estão relacionadas entre si (losango duplo: relacionamento identificador da entidade fraca). "
    "Elipse: atributo (sublinhado, identificador; dupla, multivalorado; tracejada, derivado). Grau do relacionamento: unário ou autorrelacionamento (a mesma entidade em dois papéis), binário e ternário (BNDES 2024, Desenvolvimento, questão 63)."])
b = bul(s2, "Especialização e Generalização")
b[1] = b[1] + (" Na notação EER de Elmasri e Navathe, o círculo com 'd' indica disjunção e com 'o' (overlap) indica sobreposição, e a linha dupla ligando a superclasse indica especialização total. "
               "Exemplo da questão 68: um prédio é só residencial, só comercial ou misto, 'e apenas isso'; a especialização em RESIDENCIAL e COMERCIAL é total (todo prédio está em ao menos uma) e sobreposta (o misto está nas duas).")
b = bul(s2, "Mapeamento Relacional e Chaves")
b[1] = ("Superchave: conjunto de atributos que identifica univocamente cada tupla, mesmo que tenha atributos sobrando. Chave Candidata: superchave mínima (nenhum atributo pode ser retirado). "
        "Chave Primária: a chave candidata escolhida para identificação, uma só por tabela, ainda que composta. Chave Alternativa: as candidatas não escolhidas, em geral declaradas com UNIQUE. "
        "Chave Estrangeira: atributo que referencia a chave primária (ou uma chave candidata) de outra ou da mesma relação, assegurando a Integridade Referencial. "
        "Acrescentar um atributo não muda a chave primária: se PESSOA tem CPF como primária e ganha RG, CPF continua primária e RG pode ser chave candidata (questão 61).")

# ------------------------------------------------------------ 3. Normalização
s3 = sec("3. Normalização")
b = bul(s3, "Segunda Forma Normal")
b[1] = b[1] + (" Na definição geral (Elmasri e Navathe), a exigência vale para todas as chaves candidatas, e não só para a primária.")
b = bul(s3, "Terceira Forma Normal")
b[1] = b[1] + (" Definição geral: para toda dependência funcional não trivial X -> A, ou X é superchave, ou A é atributo primo (faz parte de alguma chave candidata). A FNBC retira essa segunda saída.")
b = bul(s3, "Quarta (4FN) e Quinta (5FN)")
b[1] = ("A 4FN exige que, para toda dependência multivalorada não trivial X ->> Y, X seja superchave, eliminando fatos multivalorados independentes na mesma tabela. "
        "A 5FN (forma normal de projeção-junção) exige que toda dependência de junção não trivial seja implicada pelas chaves candidatas; na prática, a tabela não pode ser decomposta sem perda em três ou mais projeções menores, a não ser por suas chaves.")

# ------------------------------------------------------------ 4. SQL
s4 = sec("4. Linguagem SQL")
s4["bullets"].insert(1, [
    "Restrições de Integridade no CREATE TABLE",
    "NOT NULL (valor obrigatório); UNIQUE (valor único por linha, aceita nulo conforme o SGBD); PRIMARY KEY (UNIQUE mais NOT NULL); FOREIGN KEY ... REFERENCES (o valor deve existir na tabela referenciada, com ações ON DELETE e ON UPDATE como CASCADE, SET NULL, SET DEFAULT, RESTRICT e NO ACTION); "
    "CHECK (condição sobre os valores da própria linha, como CHECK (A >= 0)); DEFAULT (valor padrão). "
    "Na questão 70 do BNDES 2024 (Desenvolvimento), o CHECK verificava se A é maior ou igual a zero; as demais alternativas descreviam UNIQUE, FOREIGN KEY e NOT NULL. O padrão SQL admite subconsulta no CHECK, mas os SGBDs comuns não; para regra entre tabelas, usa-se chave estrangeira ou gatilho."])

# ------------------------------------------------------------ 6. Transações
s6 = sec("6. Transações")
b = bul(s6, "Níveis de Isolamento ANSI SQL")
b[1] = b[1] + (" O nível é escolhido com SET TRANSACTION ISOLATION LEVEL. Serializable é o mais alto nível de isolamento: o resultado da execução concorrente deve equivaler ao de alguma execução em série, "
               "mas o SGBD continua executando transações em paralelo; não significa 'uma transação por vez' (BNDES 2024, Desenvolvimento, questão 69).")

# ------------------------------------------------------------ 7. NoSQL
s7 = sec("7. Bancos de Dados Não")
b = bul(s7, "Família NoSQL de Colunas Largas")
b[1] = ("Armazenam linhas identificadas por chave de partição, com famílias de colunas que podem variar de linha para linha. São otimizadas para escrita intensa e leitura por chave em grande escala, com distribuição horizontal. Exemplos: Apache Cassandra e Apache HBase. "
        "Não confunda com bancos colunares analíticos (seção 14), que guardam cada coluna separadamente para consultas OLAP.")

# ------------------------------------------------------------ 9. Dimensional
s9 = sec("9. Modelagem Dimensional")
s9["bullets"].insert(0, [
    "Projeto Dimensional em Quatro Passos (Kimball)",
    "1. Escolher o processo de negócio; 2. declarar a granularidade (o que uma linha da fato representa); 3. identificar as dimensões; 4. identificar os fatos (medidas). "
    "Para reconhecer a fato num esquema dado: é a tabela que tem as medidas numéricas e as chaves estrangeiras para as demais. Na questão 64 do BNDES 2024 (Desenvolvimento), OBRA (com @município, @trecho, @mês, valor orçado e executado) era a fato de um esquema estrela; "
    "as dependências funcionais e os domínios do enunciado eram ruído."])
b = bul(s9, "Estrutura das Tabelas Fato")
b[1] = b[1] + (" Taxas, percentuais e médias são não aditivos: a taxa de mortalidade infantil de um estado não é a soma nem a média simples das taxas dos municípios, porque cada município tem um número diferente de nascidos vivos; "
               "guarde numerador e denominador como medidas aditivas e calcule a razão no fim. Na questão 65, só a soma da quantidade de leitos era válida. "
               "Tipos de tabela fato: transacional (uma linha por evento), snapshot periódico (situação ao fim de cada período, como saldo mensal), snapshot acumulado (uma linha por processo, atualizada a cada marco, como as etapas de um pedido) e fato sem fato (factless, registra a ocorrência sem medida numérica, como presença em aula).")

# ------------------------------------------------------------ 15. Data lake
s15 = sec("15. Arquiteturas de Dados")
b = bul(s15, "Data Lake em camadas")
b[1] = b[1] + (" Metadados do data lake: como os dados entram brutos, sem esquema prévio, parte dos metadados (formato, esquema, estatísticas de perfil) pode ser descoberta automaticamente por catálogos e rastreadores, e o restante (significado, dono, classificação) é completado por curadoria. "
               "Não existe padrão ANSI de metadados para data lake, nem a garantia de que os metadados descrevam tudo corretamente (questão 66). Sem catálogo e governança, o lago vira pântano de dados (data swamp).")

# ------------------------------------------------------------ 18. Qualidade
s18 = sec("18. Governança e Qualidade")
b = bul(s18, "Dimensões da qualidade de dados")
b[1] = b[1] + (" O monitoramento da qualidade é contínuo e exige indicadores (por exemplo, percentual de registros completos ou válidos), com metas e limites, que orientam a definição e a implementação de ações corretivas (questão 67). "
               "Ciclo do DAMA-DMBOK para qualidade: planejar, implantar, verificar (monitorar) e agir.")

# ------------------------------------------------------------ novas seções antes das referências
ref = S.pop()
assert ref["title"].startswith("21. Referências")

S.append({
    "title": "21. Como a Cesgranrio Cobra Banco de Dados e BI",
    "content": "O banco do simulado tem 10 questões reais da Cesgranrio ligadas a esta apostila, todas da prova de Desenvolvimento do BNDES 2024: modelagem conceitual (63 e 68), modelo relacional e chaves (61), SQL e integridade (70), transações e isolamento (62 e 69), modelagem dimensional (64 e 65), data lake (66) e governança de dados (67). O CRISP-DM, cobrado na prova básica do mesmo certame (questão 19), está na apostila de Ciência de Dados.",
    "bullets": [
        ["1. Conceito em Frase Curta",
         "Quatro perguntam a definição em si: para que serve uma transação, o que o losango indica, o que o CHECK verifica, o que caracteriza o SERIALIZABLE. A alternativa certa é a definição de livro (Elmasri e Navathe, Silberschatz); as erradas descrevem outro objeto (UNIQUE, FOREIGN KEY) ou são absurdas."],
        ["2. Caso com Esquema de Tabelas",
         "As questões de modelagem trazem tabelas com chaves (@ para estrangeira), domínios e dependências funcionais. Nem tudo é pista: na questão 64, as dependências funcionais não mudavam a resposta. Identifique primeiro o papel de cada tabela (fato ou dimensão) e só depois leia as alternativas."],
        ["3. Absolutos e Prazos Inventados Indicam Erro",
         "Nas questões 66 e 67, as alternativas erradas diziam que os metadados descrevem 'completa e corretamente todos os dados', que precisam ser definidos 'antes da ingestão', que o monitoramento se faz 'apenas' quando há erro ou 'a cada dez anos'. Em governança e qualidade, a resposta descreve processo contínuo e parcial."],
        ["4. Raciocínio sobre Agregação",
         "Na questão 65, a banca testou se o candidato sabe que taxa não se soma nem se tira média simples. Antes de agregar, pergunte se a medida é aditiva, semiaditiva ou não aditiva."],
    ],
    "tip": ["Estratégia de Prova",
            "Revise a notação do DER e do EER, as restrições do CREATE TABLE, os níveis de isolamento com as anomalias, os tipos de medida e de tabela fato, e as definições de chave (superchave, candidata, primária, alternativa, estrangeira)."],
})

ref["title"] = "22. Referências e Conferência"
ref["content"] = "Conferência realizada em 21/09/2026, com aprofundamento em 22/09/2026 (seção 20) e revisão para o padrão Cesgranrio em 02/12/2026 (seção 21 e ajustes nas anteriores)."
b = bul(ref, "Referências")
b[1] = b[1] + " Revisão de 02/12/2026: Elmasri e Navathe (notação EER, definições gerais de 2FN, 3FN, 4FN e 5FN); Kimball e Ross (quatro passos e tipos de tabela fato); padrão SQL (restrições de integridade e níveis de isolamento)."
ref["bullets"].append(
    ["Corrigido na revisão de 02/12/2026",
     "Definição da 5FN; colunas largas não são banco colunar analítico; título de dica sem citar bancas; definições gerais de 2FN e 3FN."])
S.append(ref)

ap["subtitle"] = ("Modelagem ER e EER, Álgebra, SQL e Integridade, Normalização, ACID e Concorrência, Índices, PL/SQL, NoSQL e CAP, Colunar, "
                  "DW, Modelagem Dimensional e OLAP, Lakehouse e Data Mesh, Pipelines, Qualidade de Dados, Streaming, DAMA-DMBOK e como a Cesgranrio cobra")

json.dump(dados, open(ARQ, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"Apostila de Banco de Dados e BI atualizada: {len(S)} seções.")
