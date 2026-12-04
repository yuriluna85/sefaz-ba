# Auditoria 33: Redes de Computadores no padrão Cesgranrio

Data: 03/12/2026. Fase E do `PLANO_MODO_CESGRANRIO.md` (E10). Script: `dados/auditoria_apostilas/aplicar_33_redes_cesgranrio.py` (idempotente). Backup: `apostilas_conteudo.backup_20261203_antes_redes.json`.

## Base de questões reais

O banco tinha 5 questões reais da Cesgranrio que tocam redes, todas da prova de Cibersegurança do BNDES 2024 (48, 49, 50, 54 e 57). Para ter questões de redes propriamente ditas, foi aberto o lote B6 (`importar_cesgranrio_lote_b6_redes.py`), com 4 questões do CNU 2024, bloco 2, prova da tarde, gabarito 1, Eixo 3:

| ID | Tema | Gabarito oficial |
|---|---|---|
| cesg_b6_cnu2024_b2_21 | IPv6: 128 bits; anycast como distrator | A |
| cesg_b6_cnu2024_b2_25 | UDP sem conexão; datagrama x segmento | E |
| cesg_b6_cnu2024_b2_26 | HDLC: estação secundária | C |
| cesg_b6_cnu2024_b2_29 | Handshake do TCP: SYN, SYN e ACK, ACK | B |

Gabarito conferido automaticamente contra `cnu2024_cadernos_unicos.json` (gabarito final, alterado em 11/09/2024); o documento de recursos registra que o bloco 2 da tarde não teve anulação. Banco: de 570 para 574 questões; reais da Cesgranrio, de 168 para 172. Testes `testar_modo_cesgranrio.py`, `testar_simulado.py` e `testar_modo_prova.py` passaram depois da importação.

## Correções

1. Seção 9: o campo DS tem 8 bits (antigo byte de tipo de serviço); o DSCP ocupa 6 bits e o ECN, 2 (RFC 2474 e 3168). O texto dizia "campo DS de 6 bits".
2. Seção 12: IEEE 802.3bt com tipo 3 até 60 W e tipo 4 até 90 W na fonte; o texto falava em "90 a 100 W". Acrescida a diferença entre potência na fonte e no dispositivo.
3. Seção 19: no OpenFlow, o pacote sem regra segue a entrada de ausência (table-miss); sem ela, desde a versão 1.3, é descartado. O texto dizia que ia sempre ao controlador.
4. Seção 14: syslog sobre TLS na TCP 6514 (RFC 5425); o texto punha "TCP ou TLS" na mesma porta.
5. Seção 7: o OWE é certificado à parte (Wi-Fi Enhanced Open), fora do WPA3.
6. Seção 7, dica: CSMA/CD só atua em half-duplex; em full-duplex com switch fica inativo.
7. Referências: RFC 793 substituída pela RFC 9293 (2022).
8. Seção 23: ponto de exclamação retirado de dica.

## Acréscimos

- Anycast definido (seções 6 e 13), a partir da questão 21 do CNU.
- GetBulkRequest e diferença entre trap e inform (seção 10).
- ARP spoofing nos dois caches, ARP gratuito e o distrator do IP spoofing; proxy de encaminhamento e proxy reverso (seção 11).
- Servidor DHCP falso, DHCP snooping e inanição de DHCP (seção 14).
- Abertura e encerramento do TCP segmento a segmento; varreduras de portas, inclusive a ociosa (seção 15).
- EAPOL entre suplicante e autenticador, RADIUS entre autenticador e servidor (seção 17).
- HDLC: estações, configurações, modos, campos e tipos de quadro (seção 22).
- Seção nova 24: seis cálculos resolvidos (rede e broadcast de um /21, VLSM, sumarização, Nyquist e Shannon, atrasos, produto banda-atraso e janela do TCP), conferidos à mão.
- Seção nova 25: como a Cesgranrio cobra Redes, com os 9 IDs reais.
- Referências passam a 26.

## Resultado

26 seções (eram 24). Texto de 6.500 para 8.100 palavras; PDF regenerado com 29 páginas (`Concurso SEFAZ/Apostila_Redes_Computadores_Telecom.pdf`). Conferências: as demais 20 apostilas ficaram idênticas ao backup; seção de Referências presente; nenhuma palavra desacentuada encontrada no PDF.

## A conferir

- Edição vigente da ABNT NBR 14565 (já marcada antes).
- O restante do Eixo 3 do CNU 2024, bloco 2 (sistemas operacionais 24, 27 e 28; segurança 22 e 23; COBIT 30), pode entrar em lote futuro para as apostilas de Infraestrutura, Segurança e Governança.
