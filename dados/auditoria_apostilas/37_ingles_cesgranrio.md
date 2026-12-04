# Auditoria 37: Inglês Técnico para TI no padrão Cesgranrio

Data: 03/12/2026. Fase E do `PLANO_MODO_CESGRANRIO.md` (E14). Script: `dados/auditoria_apostilas/aplicar_37_ingles_cesgranrio.py` (idempotente). Backup: `apostilas_conteudo.backup_20261203_antes_ingles.json`.

## Base de questões reais

5 questões reais: BNDES 2024, Conhecimentos Básicos, Língua Inglesa, 31 a 35 (gabaritos C, D, A, D, B, conferidos no banco). O bloco de inglês é o mesmo em todos os cadernos do BNDES 2024, e todas as 5 já estavam no banco (lote B2). O CNU 2024 não teve inglês. Nenhum lote novo.

Padrão observado: texto jornalístico do Fórum Econômico Mundial (cerca de 700 palavras, oito parágrafos numerados), enunciados e alternativas em inglês, uma questão de cada tipo: propósito do texto, formação de palavras (sufixo), sentido no contexto, referência pronominal e função de conectivo.

## Correções

1. Seção 6: "deploy" era exemplo do prefixo de-; não é, e o inverso "undeploy" usa un-.
2. Seção 2: a referência pronominal mandava procurar substantivo compatível "em número e gênero"; substantivos ingleses não têm gênero gramatical. Regra refeita por número e tipo (pessoa ou coisa), com o exemplo da questão 34.
3. Seção 2: regra de although e despite imprecisa; refeita (a oração principal contraria a expectativa; although com oração, despite com substantivo ou -ing).
4. Seção 3: -ing descrito só como "quem causa"; acrescentado o sentido de algo em andamento ("the running process").
5. Seção 7: notice e compromise sem o falso cognato correspondente (notícia é news; compromisso é commitment ou appointment).
6. Referências: "A conferir" tratava a banca da SEFAZ-BA como desconhecida e orientava por FCC e CEBRASPE; agora registra a Cesgranrio (escolhida em 22/09/2026) e o edital pendente.

## Acréscimos

- Formato da Cesgranrio nas seções 1 e 10 (cinco alternativas; certo ou errado é formato do CEBRASPE).
- Sufixo -er com duplo papel e palavras terminadas em -er sem sufixo, ligado à questão 32 (seção 6).
- RFC 8174 e BCP 14 (seção 4).
- Seção nova 12: Treino 3, texto original sobre modernização de sistemas tributários legados com cinco questões nos tipos usados pela banca (gabarito B, D, C, C, E, com justificativa).
- Seção nova 13: como a Cesgranrio cobra, com as 5 questões reais citadas pelo número e o alerta de que há uma única prova como fonte.
- Referências passam a 14.

## Resultado

14 seções (eram 12). Texto de 3.500 para 4.640 palavras; PDF regenerado com 17 páginas (`Concurso SEFAZ/Apostila_Ingles_Tecnico_TI.pdf`). Demais apostilas idênticas ao backup; nenhuma palavra desacentuada nem ponto de exclamação no PDF.

Observação operacional: o filtro do gerador compara com o nome do arquivo PDF, sem acento. `python build_all_apostilas_ptbr.py "Inglês"` não gera nada; usar `"Ingles_Tecnico"`.

## A conferir

- No edital da SEFAZ-BA: se haverá Língua Inglesa, número de questões, peso e tipo de texto (técnico ou geral).
- Outras provas da Cesgranrio com inglês em cadernos oficiais abertos, para ampliar a base de uma prova só.
