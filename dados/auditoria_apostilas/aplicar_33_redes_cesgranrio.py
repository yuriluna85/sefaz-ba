"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Redes de Computadores, Arquitetura TCP/IP e Telecomunicações.

1. Correções da releitura de 03/12/2026: campo DS do IPv4 (8 bits, dos quais 6 são o DSCP); potências do
   IEEE 802.3bt (tipo 3 até 60 W, tipo 4 até 90 W na fonte); OpenFlow (o destino do pacote sem regra depende da
   entrada de ausência, table-miss); porta do syslog sobre TLS (TCP 6514, RFC 5425); OWE como certificação
   própria (Wi-Fi Enhanced Open); RFC 793 substituída pela RFC 9293 (2022); CSMA/CD inativo em full-duplex.
2. Acréscimos guiados pelas 9 questões reais da Cesgranrio no banco: CNU 2024, bloco 2, questões 21 (IPv6),
   25 (UDP), 26 (HDLC) e 29 (handshake do TCP), importadas no lote B6; BNDES 2024, Cibersegurança, questões
   48 (idle scan), 49 (DHCP falso), 50 (ARP spoofing), 54 (proxy) e 57 (EAPOL no 802.1X). Seções novas
   24 (cálculos resolvidos) e 25 ("Como a Cesgranrio cobra"); referências passam a 26.
Idempotente. Relatório: dados/auditoria_apostilas/33_redes_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_33_redes_cesgranrio.py
"""
import json
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261203_antes_redes.json")
with open(ARQ, encoding="utf-8") as f:
    dados = json.load(f)
ap = next(a for a in dados if a["title"] == "Manual: Redes de Computadores, Arquitetura TCP/IP e Telecomunicações")
S = ap["sections"]

if any(s["title"].startswith("25. Como a Cesgranrio") for s in S):
    print("Apostila de Redes já atualizada para a Cesgranrio; nada a fazer.")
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


# ------------------------------------------------------------ 6 e 13. IPv6: anycast (CNU 2024, b2, q. 21)
s6 = sec("6. Endereçamento IP")
b = bul(s6, "Endereçamento IPv6")
b[1] = b[1] + (" Unicast entrega a uma interface; multicast, a todas as interfaces de um grupo; anycast, à interface mais próxima "
               "(segundo o roteamento) entre as que compartilham o endereço. Na questão 21 do CNU 2024 (bloco 2), a alternativa errada "
               "chamava de broadcast a entrega ao membro mais próximo do grupo, que é o anycast.")

s13 = sec("13. Endereçamento e Sub-redes")
b = bul(s13, "Tipos de endereços IPv6")
b[1] = b[1] + (" O anycast não tem faixa própria: é um endereço unicast atribuído a várias interfaces, como nos servidores raiz do DNS "
               "(RFC 4291).")

# ------------------------------------------------------------ 7. Wi-Fi: OWE e CSMA/CD em full-duplex
s7 = sec("7. Redes Sem Fio")
b = bul(s7, "Padrão WPA3")
b[1] = trocar(b[1], "O OWE cifra redes abertas.",
              "O OWE (Opportunistic Wireless Encryption) cifra redes abertas sem senha; é certificado à parte, como Wi-Fi Enhanced Open, e não faz parte do WPA3.")
s7["tip"][1] = s7["tip"][1] + (" Em enlaces full-duplex ligados a switch, a regra nas redes atuais, não há colisão e o CSMA/CD fica inativo; "
                               "ele só atua em half-duplex.")

# ------------------------------------------------------------ 9. DiffServ: campo DS
s9 = sec("9. Telefonia IP")
b = bul(s9, "Arquitetura de Serviços Diferenciados")
b[1] = trocar(b[1], "Utiliza o campo DS de 6 bits (Differentiated Services Code Point / DSCP) no cabeçalho IP para aplicar",
              "Utiliza o campo DS do cabeçalho IP (o antigo byte de tipo de serviço, com 8 bits): os 6 primeiros bits formam o DSCP "
              "(Differentiated Services Code Point, RFC 2474) e os 2 restantes são do ECN (RFC 3168). O DSCP indica o tratamento para aplicar")

# ------------------------------------------------------------ 10. SNMP: GetBulk e Inform
s10 = sec("10. Gerenciamento e Monitoramento")
b = bul(s10, "Operações Básicas do SNMP")
b[1] = b[1] + (" O SNMPv2c acrescentou o GetBulkRequest, que lê grandes blocos da MIB de uma vez. A diferença entre trap e inform é a "
               "confirmação: o trap não é confirmado; o inform exige resposta do receptor e é reenviado se ela não chegar.")

# ------------------------------------------------------------ 11. ARP spoofing e proxy (BNDES 2024, ciber 50 e 54)
s11 = sec("11. Modelo OSI em Detalhe")
b = bul(s11, "ARP")
b[1] = b[1] + (" Para ficar no meio (man-in-the-middle) entre a vítima e o gateway, o atacante envia respostas ARP forjadas aos dois: "
               "a vítima passa a associar o IP do gateway ao MAC do atacante, e o gateway associa o IP da vítima ao mesmo MAC (BNDES 2024, "
               "Cibersegurança, questão 50). O ARP gratuito, resposta não solicitada que anuncia o próprio endereço, é o veículo comum do ataque. "
               "IP spoofing falsifica o IP de origem e não mexe nas tabelas ARP; é o distrator típico.")
b = bul(s11, "Equipamentos por camada")
b[1] = b[1] + (" O proxy de aplicação (proxy de encaminhamento) fica entre as estações internas e os servidores externos, intermedeia a "
               "comunicação na camada de aplicação, aplica políticas de acesso a sítios e preserva a privacidade dos clientes (BNDES 2024, "
               "Cibersegurança, questão 54). O proxy reverso faz o inverso: fica na frente dos servidores e recebe as conexões dos clientes externos.")

# ------------------------------------------------------------ 12. PoE
s12 = sec("12. Ethernet e Comutação")
b = bul(s12, "PoE")
b[1] = trocar(b[1], "e 802.3bt (até 60 W e 90 a 100 W).",
              "e 802.3bt (tipo 3, até 60 W, e tipo 4, até 90 W). As potências são as da fonte (PSE); o dispositivo alimentado recebe menos, "
              "por causa da perda no cabo (no 802.3af, cerca de 12,95 W).")

# ------------------------------------------------------------ 14. DHCP falso e syslog
s14 = sec("14. Serviços de Rede")
b = bul(s14, "DHCP")
b[1] = b[1] + (" Ataque do servidor DHCP falso (rogue DHCP): um equipamento não autorizado responde ao Discover antes do servidor legítimo "
               "e entrega gateway e DNS controlados pelo atacante; o cliente aceita a primeira oferta (BNDES 2024, Cibersegurança, questão 49). "
               "A defesa é o DHCP snooping no switch, que só aceita ofertas vindas de portas confiáveis. A inanição de DHCP (DHCP starvation) "
               "esgota os endereços do servidor com pedidos de MACs falsos.")
b = bul(s14, "NTP, syslog e SNMP")
b[1] = trocar(b[1], "Syslog (UDP 514; TCP ou TLS na 6514) centraliza logs.",
              "Syslog (UDP 514; sobre TLS, TCP 6514, conforme a RFC 5425) centraliza logs.")

# ------------------------------------------------------------ 15. Handshake (CNU 2024, b2, q. 29) e varredura (ciber 48)
s15 = sec("15. TCP e UDP em Profundidade")
s15["bullets"].append([
    "Abertura e Encerramento, Segmento a Segmento",
    "Abertura (RFC 9293, seção 3.5): o cliente envia SYN com seu número de sequência inicial (ISN); o servidor responde com SYN e ACK, "
    "trazendo o próprio ISN e confirmando o do cliente mais 1; o cliente envia ACK. O primeiro segmento não tem ACK, porque ainda não há o que "
    "confirmar; o FIN não aparece na abertura (CNU 2024, bloco 2, questão 29). Encerramento: cada lado envia FIN e recebe ACK, em quatro segmentos, "
    "ou três quando FIN e ACK vão juntos. RST aborta a conexão."])
s15["bullets"].append([
    "Varreduras de Portas TCP",
    "Varredura por conexão completa (connect) e semiaberta (SYN, sem enviar o ACK final). Varreduras FIN, NULL (sem flags) e Xmas (FIN, PSH e URG): "
    "pela RFC, porta fechada responde com RST e porta aberta não responde. Varredura ACK: mapeia regras de firewall, e não portas abertas. "
    "Varredura ociosa (idle scan): usa um zumbi com IP ID previsível e esconde o IP do atacante (BNDES 2024, Cibersegurança, questão 48). "
    "UDP: porta fechada costuma devolver ICMP de porta inalcançável."])

# ------------------------------------------------------------ 17. 802.1X: EAPOL (ciber 57)
s17 = sec("17. Redes Sem Fio em Profundidade")
b = bul(s17, "Autenticação 802.1X")
b[1] = b[1] + (" Protocolos por trecho: entre suplicante e autenticador, EAP encapsulado em quadros de rede local (EAPOL, EAP over LAN); "
               "entre autenticador e servidor, EAP dentro do RADIUS. Na questão 57 do BNDES 2024 (Cibersegurança), o RADIUS era o distrator para "
               "o trecho do suplicante.")

# ------------------------------------------------------------ 19. OpenFlow
s19 = sec("19. SDN, NFV")
b = bul(s19, "OpenFlow")
b[1] = trocar(b[1], "Pacotes sem regra são enviados ao controlador.",
              "O pacote que não casa com nenhuma regra segue a entrada de ausência (table-miss), que pode enviá-lo ao controlador "
              "(mensagem packet-in), passá-lo a outra tabela ou descartá-lo; sem essa entrada, desde a versão 1.3, o padrão é descartar.")

# ------------------------------------------------------------ 22. HDLC (CNU 2024, b2, q. 26)
s22 = sec("22. Comunicação de Dados")
s22["bullets"].append([
    "HDLC: Estações, Configurações e Modos",
    "Tipos de estação: primária (controla o enlace e envia comandos), secundária (opera sob controle da primária e só responde) e combinada "
    "(faz os dois papéis). Configurações do enlace: desbalanceada (uma primária e uma ou mais secundárias) e balanceada (duas combinadas). "
    "Modos de transferência: NRM (resposta normal, a secundária só transmite quando autorizada), ABM (assíncrono balanceado, o mais usado) e ARM "
    "(resposta assíncrona). Quadro: flag 01111110, endereço, controle, informação e FCS (sequência de verificação, por CRC). Tipos de quadro: I "
    "(informação), S (supervisão) e U (não numerado). Na questão 26 do CNU 2024 (bloco 2), a resposta era a estação secundária; 'stuffing', "
    "'desbalanceada' e 'check sequence' eram termos do mesmo protocolo usados como distratores."])

# ------------------------------------------------------------ 23. Ponto de exclamação na dica
s23 = sec("23. Aprofundamento")
s23["tip"][1] = trocar(s23["tip"][1], "entre dois pontos!", "entre dois pontos.")

# ------------------------------------------------------------ novas seções antes das referências
ref = S.pop()
assert ref["title"].startswith("24. Referências")

S.append({
    "title": "24. Cálculos Resolvidos: Sub-redes, Capacidade e Desempenho",
    "content": "Exercícios com números conferidos, no formato de caso curto que a Cesgranrio usa. Refaça cada um à mão antes de ler a solução.",
    "bullets": [
        ["1. Rede e Broadcast de um Host",
         "Host 10.1.37.200/21. A máscara é 255.255.248.0; no terceiro octeto o bloco é 256 menos 248 = 8, e 37 cai no bloco de 32 a 39. "
         "Rede 10.1.32.0, broadcast 10.1.39.255, hosts de 10.1.32.1 a 10.1.39.254, com 2 elevado a 11 menos 2 = 2.046 hosts úteis."],
        ["2. VLSM: do Maior para o Menor",
         "Dividir 172.16.10.0/24 para 100, 50 e 20 hosts e dois enlaces ponto a ponto. 100 hosts pedem /25 (126 úteis): 172.16.10.0/25 (0 a 127). "
         "50 hosts, /26 (62): 172.16.10.128/26 (128 a 191). 20 hosts, /27 (30): 172.16.10.192/27 (192 a 223). Enlaces, /30 (2 úteis): "
         "172.16.10.224/30 e 172.16.10.228/30. Sobra de 172.16.10.232 a 172.16.10.255. Alocar do maior para o menor evita sobreposição."],
        ["3. Sumarização",
         "10.0.4.0/24, 10.0.5.0/24, 10.0.6.0/24 e 10.0.7.0/24. No terceiro octeto, 4 = 00000100 e 7 = 00000111: os 6 primeiros bits são comuns. "
         "Prefixo = 16 + 6 = 22, rota resumida 10.0.4.0/22. Se faltasse uma das quatro redes, o resumo anunciaria endereços que não existem."],
        ["4. Nyquist e Shannon",
         "Canal de 3 kHz com 4 níveis de sinal, sem ruído: 2 x 3.000 x log2(4) = 12.000 bit/s. O mesmo canal com relação sinal-ruído de 30 dB "
         "(S/N = 1.000): C = 3.000 x log2(1.001), cerca de 29,9 kbit/s. Decibéis viram razão por 10 elevado a (dB dividido por 10)."],
        ["5. Atrasos de Transmissão e Propagação",
         "Transmissão = tamanho dividido pela taxa: 1.500 bytes (12.000 bits) a 10 Mbit/s levam 1,2 ms. Propagação = distância dividida pela "
         "velocidade do sinal: 2.000 km a 2 x 10 elevado a 8 m/s levam 10 ms. A transmissão depende do enlace; a propagação, só da distância e do meio."],
        ["6. Produto Banda-Atraso e Janela do TCP",
         "Enlace de 100 Mbit/s com RTT de 50 ms: 100.000.000 x 0,05 = 5.000.000 bits, ou 625.000 bytes em trânsito. Sem a opção de escala, a "
         "janela máxima é de 65.535 bytes, e a vazão fica limitada a 65.535 x 8 dividido por 0,05, cerca de 10,5 Mbit/s. A escala de janela "
         "(RFC 7323) resolve."],
    ],
    "tip": ["Bloco = 256 Menos o Octeto da Máscara",
            "No octeto em que a máscara não é 255 nem 0, o tamanho do bloco é 256 menos o valor dele. A rede é o maior múltiplo do bloco que não "
            "passa do valor do endereço nesse octeto; o broadcast é o múltiplo seguinte menos 1."],
})

S.append({
    "title": "25. Como a Cesgranrio Cobra Redes de Computadores",
    "content": "Base: 9 questões reais do banco do simulado. CNU 2024, bloco 2, prova da tarde: 21 (IPv6), 25 (UDP), 26 (HDLC) e 29 "
               "(handshake do TCP), 4 das 10 questões do Eixo 3. BNDES 2024, Cibersegurança: 48 (varredura ociosa), 49 (DHCP falso), "
               "50 (ARP spoofing), 54 (proxy) e 57 (EAPOL). Todas são de múltipla escolha com cinco alternativas.",
    "bullets": [
        ["1. Contexto Longo, Comando na Última Linha",
         "Nas questões 21 e 25 do CNU, dois parágrafos genéricos sobre 'o desafio do projetista' antecedem um comando curto: 'o endereçamento "
         "IPv6' ou 'o protocolo UDP'. O contexto não traz dado útil. Leia o comando primeiro e julgue cada alternativa como certa ou errada."],
        ["2. Distrator que Troca o Conceito Vizinho",
         "Anycast descrito com o nome de broadcast (q. 21), segmento no lugar de datagrama e UDP na camada de rede (q. 25), RADIUS no lugar de "
         "EAPOL (q. 57), DHCP snooping, que é a defesa, no lugar do servidor falso, que é o ataque (q. 49), IP spoofing no lugar de ARP spoofing (q. 50). "
         "Monte quadros de pares: unicast, multicast e anycast; segmento e datagrama; ataque e defesa."],
        ["3. Termos do Mesmo Protocolo como Alternativas",
         "Na questão do HDLC, todas as alternativas eram termos do próprio HDLC (stuffing, primária, secundária, desbalanceada, check sequence). "
         "Na de varredura, todas eram tipos de varredura TCP (FIN, ACK, idle, NULL, Xmas). Saber o vocabulário não basta; é preciso saber o "
         "papel de cada termo."],
        ["4. Sequências que Diferem em um Detalhe",
         "Na questão 29, as cinco alternativas descrevem os três segmentos do handshake e mudam só as flags (FIN no terceiro, ACK no primeiro). "
         "Escreva a sequência correta antes de ler as alternativas."],
        ["5. Redes Também pela Ótica da Segurança",
         "Cinco das nove questões vieram da prova de Cibersegurança e cobram protocolos de rede como superfície de ataque (ARP, DHCP, TCP) ou "
         "como controle (802.1X, proxy). Estude cada protocolo junto com o ataque típico e a defesa correspondente. Nenhuma das nove pediu "
         "cálculo de sub-rede; isso não descarta o cálculo na prova, por isso a seção 24."],
    ],
    "tip": ["Estratégia de Prova",
            "Decore a camada, a PDU e a porta de cada protocolo; treine o handshake e o encerramento do TCP; associe cada ataque de camada 2 "
            "à sua defesa (ARP spoofing e Dynamic ARP Inspection, DHCP falso e DHCP snooping, MAC flooding e segurança de porta)."],
})

ref["title"] = "26. Referências e Conferência"
ref["content"] = ("Conferência realizada em 21/09/2026, com aprofundamento em 22/09/2026 (seção 23) e revisão para o padrão Cesgranrio em "
                  "03/12/2026 (seções 24 e 25 e ajustes nas anteriores).")
b = bul(ref, "Referências")
b[1] = trocar(b[1], "RFCs (791, 792, 793, 768,", "RFCs (791, 792, 9293, que substituiu a 793 em 2022, 768,")
b[1] = b[1] + (" Revisão de 03/12/2026: RFCs 2474 e 3168 (campo DS e ECN), 4291 (endereçamento IPv6), 5425 (syslog sobre TLS) e 7323 "
               "(escala de janela do TCP); IEEE 802.3bt; ISO/IEC 13239 (HDLC); especificação OpenFlow 1.3; Wi-Fi Alliance (WPA3 e Wi-Fi "
               "Enhanced Open); cadernos e gabaritos oficiais do CNU 2024 (bloco 2, tarde) e do BNDES 2024 (Cibersegurança).")
ref["bullets"].append(
    ["Corrigido na revisão de 03/12/2026",
     "Campo DS de 8 bits (6 do DSCP e 2 do ECN); potências do 802.3bt; destino do pacote sem regra no OpenFlow; porta do syslog sobre TLS; "
     "OWE fora do WPA3; RFC 9293 no lugar da 793; CSMA/CD inativo em full-duplex; ponto de exclamação em dica."])
S.append(ref)

ap["subtitle"] = ap["subtitle"] + ", HDLC, Cálculos Resolvidos e como a Cesgranrio cobra"

with open(ARQ, "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)
print(f"Apostila de Redes atualizada: {len(S)} seções.")
