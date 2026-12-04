# Auditoria 28 (02/12/2026): Segurança da Informação, padrão Cesgranrio

Fase E do `PLANO_MODO_CESGRANRIO.md`. Script: `dados/auditoria_apostilas/aplicar_28_seguranca_cesgranrio.py` (idempotente, faz a cópia do JSON antes de gravar). Cópia: `apostilas_conteudo.backup_20261202_antes_seguranca.json`. PDF regenerado: `Concurso SEFAZ/Apostila_Segurança_Informação.pdf` (24 páginas, cerca de 7.800 palavras; antes, 18 seções e cerca de 5.500 palavras; agora, 21 seções). Na primeira execução a seção de Referências se perdia; corrigido e reaplicado no mesmo dia (ver relatório 29).

Base da revisão: as 37 questões reais da Cesgranrio sobre segurança no banco (BNDES 2024: 35 da prova de Cibersegurança, lotes piloto e B5a; 2 da prova de Desenvolvimento). A apostila já tinha passado pela auditoria 01 (21/09/2026), por isso os erros desta rodada são poucos; o ganho maior está nos temas que a banca cobra e a apostila não tinha.

## Erros corrigidos

| Seção | Como estava | Correção | Fonte |
|---|---|---|---|
| 1. Dica | 27001 é "a única norma da família que permite certificação" | Norma certificável do SGSI; a 27701 (privacidade) também é certificável | ISO/IEC 27701 |
| 1. ISO 27001 | Sem estrutura de cláusulas; PDCA implícito como texto da norma | Cláusulas 4 a 10, itens 10.1 e 10.2, Anexo A, Emenda 1:2024; PDCA fora do texto desde 2013, com a ressalva de que a Cesgranrio o adota (q. 41) | ABNT NBR ISO/IEC 27001:2022 |
| 7. Malwares | Rootkit "nas camadas mais profundas (kernel)" | Esconde e assegura a presença do invasor, em modo usuário ou kernel | Cartilha de Segurança do CERT.br |
| 5. JWT | "Assinados digitalmente" | JWS com HMAC ou chave assimétrica; payload só codificado (legível); sigilo com JWE | RFC 7515, 7516 e 7519 |
| 3. Diffie-Hellman | "Protocolo seguro" | Sem autenticação, sofre ataque do intermediário | RFC 8446 (autenticação por certificado no TLS) |
| 6. TLS 1.3 | "Eliminou DES, RC4, MD5"; PFS mandatório sem ressalva | Só AEAD; sem RSA e DH estáticos, CBC, compressão e renegociação; certificado cifrado; PFS salvo no modo só PSK; 0-RTT sem sigilo futuro e sujeito a replay | RFC 8446 |
| 10. Pegadinha 9 | Reversão "com esforços próprios ou razoáveis" | Revertido com meios exclusivamente próprios, ou reversível com esforços razoáveis | LGPD, art. 12 |
| 11. Riscos | Quatro opções como "visão da 27005" sem edição | Quatro opções clássicas (27005:2011 e 2018) e as sete da ISO 31000:2018, 6.5.2 | ISO 31000:2018; ISO/IEC 27005 |

Conferido e mantido: 93 controles da 27002:2022 e a divisão 37, 8, 14 e 34; tríade CID; 3DES vedado para cifração após 2023 (NIST SP 800-131A); ECC de 256 bits equivalente a RSA de 3072; ICP-Brasil e prazos de A1 e A3; NF-e com RSA e SHA-1; bases legais e dados sensíveis da LGPD; OWASP Top 10 2021 e 2025; princípios da ISO 31000; RTO, RPO e MTPD; tenets e componentes da NIST SP 800-207; faixas do CVSS.

## Acréscimos

- Seção 1: cláusulas da 27001:2022; cinco atributos da 27002:2022 com os quatro domínios de segurança (q. 69) e os 11 controles novos.
- Seção 3: segunda pré-imagem e o papel do hash protegido (assinatura ou HMAC).
- Seção 6: proxy reverso (q. 47 de Desenvolvimento) e IEEE 802.1X com EAP e EAPOL (q. 57).
- Seção 7: trojan como vetor de spyware (q. 36), formjacking (q. 51), tailgating (q. 52), OSINT com theHarvester (q. 53), backdoor e bot.
- Seção 9: ISO/IEC 29100 com os onze princípios (q. 42).
- Seção 11: definição de vulnerabilidade da 27005 (q. 43) e as abordagens baseada em eventos e baseada em ativos.
- Seção 12: cláusula 8 da ISO 22301 (q. 44) e benefícios do SGCN por perspectiva (q. 46).
- Seção 13: fases da 27035-1 com o acionamento do PCN e do DRP na resposta (q. 45); FIRST CSIRT Services Framework (q. 65).
- Seção 15: SOAR (q. 59); CVE, CWE, NVD e CVSS 4.0 (q. 39, 67 e 68).
- Seção 18 (nova): NIST CSF 2.0 com funções e tiers (q. 40), CIS Controls v8 e grupos de implementação (q. 58 e 62), CIS Benchmarks (q. 61 e 63), MITRE ATT&CK (q. 66) e Cyber Kill Chain.
- Seção 19 (nova): ataques passivos e ativos e serviços da X.800 (q. 47, 56 e 64), combinação de mecanismos (q. 38), varredura e idle scan (q. 37 e 48), ARP spoofing e DHCP falso (q. 49 e 50).
- Seção 20 (nova): "Como a Cesgranrio cobra Segurança da Informação", com a distribuição das 37 questões (normas 8; frameworks 10; ataques 9; criptografia e protocolos 5; arquitetura e operação 5) e quatro padrões de cobrança.
- Seção 21: referências ampliadas e registro da revisão.

## A conferir

Redação das opções de tratamento de risco na ABNT NBR ISO/IEC 27005:2023 (texto pago). Edital da SEFAZ-BA, para saber se cobra NIST CSF, CIS e ATT&CK além das normas ISO. Versão vigente do Manual de Orientação do Contribuinte da NF-e quanto ao algoritmo de assinatura.
