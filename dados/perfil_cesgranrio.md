# Perfil da banca Cesgranrio (Fase A do PLANO_MODO_CESGRANRIO.md)

Elaborado em 01/12/2026, com base apenas em material oficial: cadernos, gabaritos finais pós-recurso e padrões de resposta. Nada aqui vem de opinião de cursinho. Os arquivos e os scripts que geram cada número estão em `dados/cesgranrio_provas/`.

## 1. Material analisado

| Prova | O que foi usado | Fonte |
|---|---|---|
| CNU 2024 (Concurso Nacional Unificado, Cesgranrio) | Gabaritos finais de todos os blocos (manhã e tarde), cadernos da tarde dos blocos 1 a 7 (versão 1) e padrões de resposta das discursivas dos blocos 2, 6 e 7 | gov.br/gestao/pt-br/concursonacional/gabaritos-finais e /caderno-de-provas/tarde |
| BNDES 2024 (Analista, Cesgranrio) | Gabarito final pós-recurso (básicas e 13 provas específicas), cadernos objetivos de Cibersegurança, Desenvolvimento, Ciências Contábeis, Ciência de Dados, Direito e Economia, e cadernos e padrões de resposta das discursivas de Contábeis, Direito, Economia, Cibersegurança e Ciência de Dados | bndes.gov.br, Seleção Pública 2024 |

Cuidado de método: no CNU, os gabaritos 2 a 5 de um mesmo bloco são **o mesmo gabarito com as letras rodadas** (mesmas contagens, letras trocadas). Contá-los como provas diferentes inflaria a amostra; por isso a estatística usa só a versão 1. Amostra independente final: **24 seções, 906 respostas válidas** (14 anuladas fora) para os gabaritos, e **534 questões** lidas nos cadernos para o estilo de redação. O leitor automático dos cadernos não leu cerca de 15% das questões (as que têm figura, tabela ou quebra de coluna); a conferência manual de 5 questões resolvidas à mão (CNU bloco 7, q. 1, 6 e 7; BNDES Contábeis, q. 37 e 38) bateu 5 de 5 com o gabarito, o que confirma o casamento entre número da questão e resposta.

## 2. Como a Cesgranrio escreve a questão objetiva

| Traço | Medida | Leitura prática |
|---|---|---|
| Cinco alternativas, A a E | 100% | Simulado da SEFAZ-BA só com cinco alternativas. |
| Enunciado que termina em **frase incompleta**, completada pela alternativa | 80,1% | "Assim sendo, as secretárias optaram pela abordagem da transigência na negociação, que" (CNU, bloco 7, q. 1). |
| Enunciado que termina em dois-pontos | 10,5% | |
| Enunciado em forma de pergunta | 9,4% | Pergunta direta é exceção. |
| Comando negativo (EXCETO, INCORRETA, NÃO) | 0,7% | Quase nunca. Diferente da FCC e da FGV. Treinar com "assinale a incorreta" não reproduz esta banca. |
| Itens I, II, III ("está correto o que se afirma em") | 2,2% | Raro. |
| Alternativas em ordem alfabética | 15,7% | Típico quando a alternativa é um termo curto ("missão organizacional", "visão de futuro"). |
| Alternativas numéricas em ordem crescente | 3,0% (decrescente 0,7%) | Típico em cálculo ("1.870.000; 1.962.000; 1.970.000; ..."). |
| Alternativas em "escadinha" (da mais curta para a mais longa) | 18,0% completas, contra 0,8% esperado ao acaso; correlação posição x tamanho 0,23 | Quando não há ordem alfabética ou numérica, a banca tende a dispor as alternativas por tamanho. Por isso a E costuma ser a mais longa. |

Traços qualitativos já registrados no BNDES 2024 e confirmados nos cadernos do CNU (seção 4-A do `PLANO_ATUALIZACAO_APOSTILAS.md`):
1. Enunciado em forma de situação ("Uma empresa S.A.", "Um gerente de projetos", "Uma autarquia federal") com dados concretos.
2. Muitas alternativas de uma a quatro palavras: a questão descreve o conceito e pede o nome dele.
3. Os distratores costumam ser definições corretas de conceitos vizinhos (na negociação: competição, acomodação, evitação, colaboração e transigência lado a lado).
4. Cobrança literal de norma em versão recente (CPC 22, CPC 36, NBC TA 705, ISO/IEC 27001:2022).
5. Cálculo com dado de distração e distrator igual a um erro previsível (no arrendamento de petróleo, a alternativa errada sai de esquecer a exaustão ou o custo de recondicionamento).

## 3. Discursiva: o formato real

**BNDES 2024 (Analista).** 5 questões, 10 pontos cada, 4 horas, no caderno de folhas de discursiva (conferido na capa do caderno de Ciências Contábeis).
- **Questão 1, transversal e igual para todas as áreas:** texto-base longo com gráficos (ODS da ONU, emissões per capita, política PRSAC do CMN) e comando para "elaborar um texto dissertativo contínuo de 20 a 25 linhas" que contraste dados e relacione os níveis global, nacional e organizacional.
- **Questões 2 a 5, específicas:** caso concreto curto e itens a), b), c) com **valor explícito por item** (por exemplo, 5,0 + 5,0 ou 4,0 + 1,5 + 4,5). Verbos de comando: "apresente", "explique", "determine", "apresente fundamentadamente". Mistura de conceito com cálculo (mais-valia e goodwill no CPC 15) e base normativa nomeada no enunciado (CPC 36, CPC 15, NBC TA 705, Resolução CMN nº 4.747/2019).
- **TI (Cibersegurança):** descrever passo a passo um processo (verificação de integridade, autenticidade e revogação de certificado digital pela LCR) e analisar código Python vulnerável a injeção de SQL, propondo duas correções (consulta parametrizada ou escape).
- **Padrão de resposta:** "Espera-se que o candidato..." seguido da lista de elementos que pontuam. Quando há várias respostas válidas, a banca lista mais opções do que o candidato precisa ("mencione quatro dos indicadores a seguir": seis listados).

**CNU 2024.** O padrão de resposta publicado traz um único tema dissertativo por bloco, apoiado em textos ou dados (bloco 2: gráfico de matrículas, base do eixo em zero, modelagem relacional e gatilho para total calculado; bloco 7: discricionariedade do agente de nível de rua na implementação de política pública).

**O que isso significa para a SEFAZ-BA:** se o edital trouxer discursiva, o mais provável, pelo que a banca fez em 2024, é uma de duas formas: um texto dissertativo único sobre caso ou dados (modelo CNU) ou questões curtas com itens pontuados (modelo BNDES). O módulo do app vai treinar as duas, marcadas como "formato provável, confirmar no edital".

## 4. A pergunta do chute: a letra que saiu menos

**Resposta curta:** a Cesgranrio não tem letra preferida, mas tende a equilibrar as letras dentro de cada prova. Chutar a letra que menos apareceu nas questões que você sabe dá uma vantagem **pequena** quando aplicado dentro da mesma parte da prova. Aplicado na prova inteira, pode **atrapalhar**.

| Pergunta | Resultado | Teste |
|---|---|---|
| Alguma letra sai mais? | Não. A 19,3%, B 19,8%, C 21,2%, D 20,1%, E 19,7% | qui-quadrado, p = 0,92 |
| "A E sai menos"? | Não. Mito para esta banca. | idem |
| As letras são equilibradas dentro de cada seção? | Sim, mais do que o acaso produziria: dispersão média 2,48, contra 4,02 em gabaritos aleatórios do mesmo tamanho | simulação, p = 0,001 |
| Isso vale para todas as provas? | Não. Forte no CNU (p = 0,004), fraco no BNDES (p = 0,04). Nas 35 básicas do BNDES, a letra A saiu só 2 vezes, e nenhuma vez nas 20 de Conhecimentos Transversais. | por concurso |
| A banca evita repetir a letra da questão anterior? | Um pouco: 16,7% de repetição, contra 20% ao acaso | binomial, p = 0,014 |

**Simulação da estratégia** (esconde k questões; o candidato acerta as demais; chuta nas k a letra menos marcada; milhares de repetições; controle com gabarito aleatório dá 20%):

| Questões em dúvida na seção | Acerto do chute (geral) | Só CNU | Só BNDES | Se o candidato erra 20% das que "sabe" |
|---|---|---|---|---|
| 1 | 24,4% | 29,8% | 20,4% | 23,5% |
| 3 | 23,9% | 26,8% | 21,0% | 21,9% |
| 5 | 22,8% | 25,4% | 20,5% | 22,2% |
| 10 | 22,2% | 24,8% | 20,7% | 21,9% |
| Aplicado ao caderno inteiro do BNDES (70 questões) | **15,2% a 16,2%** (pior que o acaso) | | | |

**Outros chutes testados nos cadernos:**
- "A alternativa mais longa é a certa": 23,2% (p = 0,04), mas sem efeito no CNU (20,3%) e só aparece no BNDES (26,9%). Não é confiável, porque a escadinha já torna a E a mais longa na maior parte das vezes.
- "A mais curta é a errada": a mais curta foi a correta em 16,7% das vezes. Eliminar a mais curta e chutar entre as outras quatro dá cerca de 20,8%, ganho desprezível.
- "Não repetir a letra da questão anterior": cerca de 20,8%, ganho desprezível.

**Recomendação para a prova:**
1. O ganho real está em **eliminar alternativas**: tirar uma alternativa leva o chute a 25%; tirar duas, a 33%. Como os distratores da banca são definições de conceitos vizinhos, quem estuda por quadro comparativo elimina mais.
2. A regra da letra menos frequente só serve de **desempate final**, entre alternativas que você não conseguiu eliminar, e **contando só a mesma parte da prova** (o bloco de disciplinas daquela seção do caderno). Nunca contar o caderno inteiro.
3. Ela só funciona se as respostas que você "sabe" estiverem certas. Com muitas incertezas, o ganho some.
4. Se houver penalidade por erro, a conta muda. Conferir no edital se há desconto por resposta errada antes de decidir chutar ou deixar em branco.

## 5. Consequências para o app e para as apostilas

- **Simulado (Fase C):** só cinco alternativas; enunciado em frase incompleta como formato dominante; praticamente sem "EXCETO" ou "INCORRETA"; relatório final com a distribuição de letras do próprio simulado.
- **Inéditas no estilo Cesgranrio (Fase B):** enunciado-situação terminando em frase incompleta; alternativas curtas em ordem alfabética, numéricas em ordem crescente, as demais em escadinha por tamanho; letras da correta equilibradas dentro de cada lote; nunca usar comando negativo como padrão.
- **Treino de chute (página nova):** uma seção curta com os números deste perfil e um exercício de eliminação de alternativas.
- **Discursiva (Fase D):** dois formatos (texto dissertativo de 20 a 25 linhas sobre dados; questão com itens pontuados), correção por lista de elementos esperados, no padrão "Espera-se que o candidato".
- **Apostilas (Fase E):** a seção "Como a Cesgranrio cobra" usa os traços das seções 2 e 3, cita IDs de questões reais e inclui quadro comparativo de conceitos vizinhos.

## 6. Limites desta análise

- Duas provas da banca (CNU e BNDES 2024). Próximas a incluir: Transpetro 2023 (nível superior) e Caixa 2024 (conferir nível e área), para ver se o equilíbrio de letras do CNU é a regra ou a exceção.
- O leitor automático perdeu cerca de 15% das questões dos cadernos, concentradas em questões com figura ou tabela. Isso pode subestimar um pouco a frequência de alternativas numéricas.
- O edital da SEFAZ-BA pode ter estrutura diferente (número de questões, pesos, discursiva, penalidade). Tudo aqui é sobre como a banca costuma fazer, não sobre como esta prova será.
