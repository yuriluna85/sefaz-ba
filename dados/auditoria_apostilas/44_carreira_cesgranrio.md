# Auditoria 44: Carreira e Auditoria Fiscal na Especialidade TI no padrão Cesgranrio

Data: 03/12/2026. Fase E do `PLANO_MODO_CESGRANRIO.md` (E21, última da fase). Script: `dados/auditoria_apostilas/aplicar_44_carreira_cesgranrio.py` (idempotente; reaplicado uma vez a partir do backup para corrigir a referência aos concursos anteriores). Backup: `apostilas_conteudo.backup_20261203_antes_carreira.json`.

## Base

Apostila de orientação, sem disciplina de prova correspondente e sem questão real própria; nenhum lote novo. A seção "Como a Cesgranrio cobra" usa o perfil da banca (`dados/perfil_cesgranrio.md`, Fase A) e a contagem das 214 questões reais do banco (145 do BNDES 2024, 69 do CNU 2024).

## Correções

1. Poder de fiscalização: ligado ao CTN (arts. 195, 197 e 198) e à LC nº 105/2001, no lugar de uma "prerrogativa para requisitar bases sigilosas" sem fonte.
2. "Estabilidade e blindagem institucional" trocada pelo art. 37, XXII, da CF (administração tributária como atividade essencial), pelo art. 41 e pelo caráter vinculado do lançamento.
3. "Competência legal indelegável para lançar tributos" reescrita: o lançamento é privativo da autoridade administrativa (CTN, art. 142), e a lei de cada Estado define os cargos; na Bahia, conferir as atribuições do Auditor e do Agente de Tributos.
4. Dica sobre nomenclatura: o Auditor de Finanças e Controle é cargo de controle, não de administração tributária.
5. Tecnólogos, peso de Português e faixa de mínimos: retiradas as generalizações sem fonte.
6. PMBOK 7ª edição atualizado para a 8ª.
7. Dicas que mandavam estudar por FCC, CEBRASPE e FGV ou citavam o espelho delas: trocadas pela Cesgranrio.
8. Situação da SEFAZ-BA atualizada: banca Cesgranrio, 187 vagas autorizadas, edital não publicado até 03/12/2026 (conferido na web).

## Acréscimos

- Seção 7: formatos reais de discursiva da Cesgranrio (BNDES 2024 e CNU 2024).
- Seções 9 e 10: questões reais da banca e simulado no modo Cesgranrio.
- Seção nova 11: o que está definido e o que depende do edital; concursos anteriores (FCC 2019 para Auditor Fiscal, com área de TI; FGV 2022 para Agente de Tributos) como referência histórica.
- Seção nova 12: como a Cesgranrio cobra, com o formato da questão, a ordem das alternativas, os distratores, as letras do gabarito e o chute, e as disciplinas com mais questões reais.
- Seção nova 13: referências.

## Resultado

13 seções (eram 10). O texto passou de 1.680 para 2.720 palavras. O PDF foi regenerado com 16 páginas (`Concurso SEFAZ/Apostila_Auditoria_Fiscal_TI.pdf`). As demais apostilas estão idênticas ao backup.

**Fase E concluída:** as 21 apostilas têm a seção "Como a Cesgranrio cobra".

O item 4 da fase, o vínculo das questões por tópico do edital (campo `topico_edital`), foi adiado para a Fase F por decisão de Yuri, para seguir o programa do edital novo.

## A conferir

Tudo o que depende do edital da SEFAZ-BA, e as atribuições do Auditor Fiscal e do Agente de Tributos na lei da carreira baiana.

## Fontes consultadas

- https://folha.qconcursos.com/n/concurso-sefaz-ba-2026-banca-contratada
- https://jcconcursos.com.br/noticia/concursos/concurso-sefaz-ba-contratada-banca-para-187-vagas-de-nivel-superior-146835
- https://www.direcaoconcursos.com.br/noticias/concurso-sefaz-ba-cesgranrio-banca
- https://www.estrategiaconcursos.com.br/blog/sefaz-ba-auditor-fiscal-auditoria-prova-comentada-fcc-2019/
- https://www.direcaoconcursos.com.br/wp-content/uploads/2021/03/SEFAZ-BA-Edital-2019.pdf
