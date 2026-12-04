# Auditoria 43: Igualdade Racial e de Gênero no padrão Cesgranrio

Data: 03/12/2026. Fase E do `PLANO_MODO_CESGRANRIO.md` (E20). Script: `dados/auditoria_apostilas/aplicar_43_igualdade_cesgranrio.py` (idempotente). Backup: `apostilas_conteudo.backup_20261203_antes_igualdade.json`.

## Base de questões reais e lote B12

O banco não tinha nenhuma questão real da Cesgranrio sobre o tema. O lote B12 (`importar_cesgranrio_lote_b12_igualdade.py`) trouxe 11 questões do CNU 2024, gabarito 1:

- Manhã, Conhecimentos Gerais (blocos 1 a 7): 6 (povos indígenas e desenvolvimento, C), 9 (etarismo, B), 15 (PNDH-3, C).
- Tarde, bloco 4: 17 (cotas e concorrência concomitante, C), 26 (mito da democracia racial, D).
- Tarde, bloco 5: 32 (formas de violência da Lei Maria da Penha, A), 33 (diálogo interétnico e intercultural, E), 34 (autodefinição quilombola, C), 36 (terras indígenas, E), 38 (Convenção 169 da OIT, E), 44 (interseccionalidade, D).

Backup `questions.backup_20261203_antes_lote_b12.json`. Banco: 605 para 616 questões (214 reais da Cesgranrio). Os testes `testar_modo_cesgranrio.py`, `testar_simulado.py` e `testar_modo_prova.py` passaram; o segundo verificou 1.018 respostas, com 0 alternativas embaralhadas.

Ficou de fora a questão 35 do bloco 5 (educação escolar indígena): duas alternativas são próximas, e a justificativa exigiria a fonte usada pela banca.

## Correções (conferidas na web em 03/12/2026)

1. Cota federal: a apostila dizia 20% (Lei nº 12.990/2014). A Lei nº 15.142/2025 revogou essa lei, reservou 30% para pretos, pardos, indígenas e quilombolas e aplica a reserva a partir de 2 vagas; concursos com edital anterior seguem a lei antiga. Dica e pegadinha 2 refeitas.
2. Feminicídio: a apostila o tratava como qualificadora. Desde a Lei nº 14.994/2024 é crime autônomo (CP, art. 121-A), com pena de 20 a 40 anos, hediondo (Lei nº 8.072/1990, art. 1º, I-B). As causas de aumento foram reescritas pelo § 2º, e a tese da qualificadora objetiva passou a ser apresentada como regra anterior.
3. Dica de hediondez: retirado o "regime inicialmente fechado" obrigatório, declarado inconstitucional pelo STF (HC 111.840).
4. Lei nº 14.532/2023: corrigidos os aumentos de pena.
   - Concurso de pessoas na injúria racial: metade (art. 2º-A, parágrafo único).
   - Contexto esportivo, religioso, artístico ou cultural: pena própria de 2 a 5 anos e proibição de frequência (art. 20, § 2º-A), e não aumento de 1/3.
   - Racismo recreativo: aumento de 1/3 até a metade (art. 20-A).
   - Funcionário público: aumento de 1/3 até a metade (art. 20-B).
5. Súmula 588 do STJ: trata da vedação de substituir a pena por restritiva de direitos. A proibição de cesta básica é do art. 17 da Lei Maria da Penha. Foram acrescentadas a Súmula 536 e a Lei nº 14.550/2023 (art. 40-A).
6. Estatuto da Igualdade Racial, art. 1º: conceitos reescritos pelo texto legal. O inciso V não fala em "ações universais e setoriais"; o IV inclui "autodefinição análoga".
7. Estatuto baiano: o sistema é o SISEPIR, e não "SISEPROIR". O financiamento é o SEFPIR (Decreto nº 15.670/2014). O fundo estadual citado sem fonte foi retirado, e a cota de 30% ficou ligada ao Decreto nº 15.353/2014.
8. Art. 68 do ADCT: retirado o rótulo "direito originário, imprescritível", que é próprio das terras indígenas. Art. 216, § 5º: retirada a extensão aos terreiros, que são protegidos por atos próprios do IPHAN e do IPAC.
9. Fazcultura: descrito como incentivo geral à cultura, e não como programa específico da cultura afro-brasileira.
10. Ajustes pontuais.
    - Tratado contra o racismo: dica sem "hierarquia constitucional máxima".
    - Formas de violência: "gaslighting" trocado pelo texto do art. 7º.
    - Protocolo de julgamento com perspectiva de gênero: ligado à Resolução CNJ nº 492/2023.
    - Cotas eleitorais: acrescentada a EC nº 117/2022.
    - Seção 10: título sem "FGV/CEBRASPE".
    - Travessões, caixa alta e exclamações retirados das dicas.

## Acréscimos

- Seção 1: mito da democracia racial (CNU b4 26) e interseccionalidade (CNU b5 44).
- Seção 5: concorrência concomitante e vaga não preenchida (CNU b4 17).
- Seção 9: autodefinição quilombola (CNU b5 34).
- Seção nova 11: terras indígenas (art. 231), acesso à justiça (art. 232 e Resolução CNJ nº 454/2022), Convenção 169 da OIT, PNDH-3, etarismo e capacitismo.
- Seção nova 12: como a Cesgranrio cobra (11 questões).
- Seção nova 13: referências, que a apostila não tinha.

## Resultado

13 seções (eram 10). Texto de 2.390 para 4.170 palavras. PDF regenerado com 16 páginas (`Concurso SEFAZ/Apostila_Igualdade_Racial_Gênero.pdf`). As demais apostilas estão idênticas ao backup. Não há palavra desacentuada nem ponto de exclamação.

## A conferir

- Na Lei nº 15.142/2025 e na norma infralegal em vigor: a regra de concorrência concomitante e a de verificação da autodeclaração.
- No Decreto nº 15.353/2014: o número mínimo de vagas para a reserva.
- O papel do CDCN no SISEPIR.
- No CP, art. 121-A, § 2º: a redação exata dos incisos. Na LEP: a fração de progressão do feminicídio.
- O estado do debate no TSE sobre a Súmula 73.

## Fontes consultadas

- https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15142.htm
- https://www12.senado.leg.br/radio/1/noticia/2025/06/06/sancionada-lei-que-retoma-e-amplia-cotas-raciais-em-concursos-publicos-federais
- https://planalto.gov.br/ccivil_03/_ato2023-2026/2024/lei/l14994.htm
- https://www.tjdft.jus.br/institucional/imprensa/campanhas-e-produtos/direito-facil/edicao-semanal/feminicidio-1
- https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14532.htm
- https://www.mpba.mp.br/sites/default/files/biblioteca/direitos-humanos/enfrentamento-ao-racismo/marco_legal/decreto_n_15.353_de_07_08_2014_bahia.pdf
- https://www.ba.gov.br/sepromi/sites/site-sepromi/files/migracao_2024/arquivos/File/ESTATUTODAIGUALDADERACIALEDCOMBATEINTOLERaNCIARELIGIOSA3.pdf
- https://stj.jus.br/internet_docs/biblioteca/clippinglegislacao/Res_454_2022_CNJ.pdf
