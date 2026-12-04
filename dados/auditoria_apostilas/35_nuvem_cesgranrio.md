# Auditoria 35: Computação em Nuvem (AWS, Azure e Google Cloud) no padrão Cesgranrio

Data: 03/12/2026. Fase E do `PLANO_MODO_CESGRANRIO.md` (E12). Script: `dados/auditoria_apostilas/aplicar_35_nuvem_cesgranrio.py` (idempotente). Backup: `apostilas_conteudo.backup_20261203_antes_nuvem.json`.

## Base de questões reais

Só 2 questões reais da Cesgranrio sobre nuvem no banco: BNDES 2024, Desenvolvimento, 41 (conteinerização e orquestração) e 53 (DRaaS). A busca nos cadernos oficiais já baixados (CNU 2024, bloco 2, tarde; BNDES 2024, Desenvolvimento, Cibersegurança e Ciência de Dados) não achou outra questão de nuvem; no CNU, "computação na nuvem" aparece apenas como exemplo dentro de uma questão de gerenciamento de projetos. A seção "Como a Cesgranrio cobra" traz o aviso de base pequena, conforme o critério de aceite do plano. Nenhum lote novo foi importado.

## Correções

1. Seções 6 e 14: Google Cloud Functions passou a se chamar Cloud Run functions em 2024 (anúncio do Google Cloud e notas de versão).
2. Seção 15: spot não é vetado para qualquer produção; serve a cargas que toleram interrupção, inclusive frotas sem estado em produção combinadas com sob demanda. Dica reescrita.
3. Seção 15: criptografia de envelope descrita com precisão (a chave de dados cifrada fica com os dados; a chave mestra não sai do KMS; trocar a chave mestra exige no máximo recifrar as chaves de dados).
4. Seções 12 e 15: "significativo" usado sem estatística; trocado por descrição concreta (na reserva, "até cerca de 72%" divulgado pela AWS, a conferir na tabela vigente).
5. Seção 15: ponto de exclamação retirado de dica.

## Acréscimos

- Siglas "as a Service" de mercado, com o duplo sentido de BaaS (seção 1).
- Resolução CD/ANPD nº 19/2024, conferida na web (seção 2).
- Sub-redes da Azure regionais (seção 3).
- Ligação com a divisão entre conteinerização e orquestração (seção 5).
- DRaaS x BaaS (seção 13).
- Seção nova 16: cinco casos resolvidos (modelo de serviço, estratégia de recuperação, reserva x sob demanda com ponto de equilíbrio de 60%, disponibilidade em duas zonas, escolha do "R" de migração). Números conferidos à mão; preços são valores de exemplo.
- Seção nova 17: como a Cesgranrio cobra, com aviso de base pequena.
- Referências passam a 18.

## Resultado

18 seções (eram 16). Texto de 4.200 para 5.200 palavras; PDF regenerado com 21 páginas (`Concurso SEFAZ/Apostila_Computacao_Nuvem_AWS_Azure_GCP.pdf`). Demais apostilas idênticas ao backup; nenhuma palavra desacentuada nem ponto de exclamação no PDF.

## A conferir

- Percentuais de desconto de reserva e spot na tabela vigente de cada provedor.
- Atos da ANPD posteriores à Resolução nº 19/2024.
- Para fortalecer a seção 17: questões reais de nuvem da Cesgranrio em cadernos oficiais abertos que ainda não foram consultados, se surgirem (ou na prova da SEFAZ-BA, na Fase F).

## Fontes consultadas em 03/12/2026

- https://www.mayerbrown.com/pt/insights/publications/2024/08/new-anpd-regulation-international-data-transfers
- https://www.gov.br/anpd/pt-br/assuntos/assuntos-internacionais/international-affairs
- https://cloud.google.com/blog/products/serverless/google-cloud-functions-is-now-cloud-run-functions
- https://docs.cloud.google.com/functions/docs/release-notes
