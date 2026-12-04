"""Fase B, lote B6: Redes de Computadores (Cesgranrio), aberto para a Fase E (apostila de Redes).

Fonte: CNU 2024, prova da tarde, gabarito 1, bloco 2 (Tecnologia, Dados e Informação), Eixo 3, questões
21 (IPv4 x IPv6), 25 (UDP), 26 (HDLC) e 29 (handshake do TCP). Caderno em
dados/cesgranrio_provas/cnu2024/caderno_tarde_b2.pdf; gabarito final (alterado em 11/09/2024) conferido em
cnu2024_cadernos_unicos.json; o documento de recursos registra que o bloco 2 da tarde não teve questão anulada.
As demais questões do Eixo 3 (sistemas operacionais, segurança e COBIT) ficam para outro lote.

Uso: python importar_cesgranrio_lote_b6_redes.py   (idempotente)
"""
import json
import os
import shutil
import sys
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(BASE, "questions.json")
PREFIXO = "cesg_b6_"
URL_CNU = "https://www.gov.br/gestao/pt-br/concursonacional/caderno-de-provas-e-gabaritos"
REDES = dict(subject="Redes de Computadores", category="ti", cargos=["auditor_ti"], escopo="edital_ba_2022")


def cnu(numero, topic, question, options, correct, explanation, option_explanations, fundamento):
    item = {"topic": topic, "question": question, "options": options, "correct": correct,
            "explanation": explanation, "option_explanations": option_explanations, "fundamento": fundamento,
            "banca": "CESGRANRIO", "nivel": "superior", "gabarito_oficial_conferido": True,
            "gabarito_status": "definitivo", "lote": "B6"}
    item.update(REDES)
    item.update(id=f"{PREFIXO}cnu2024_b2_{numero}", certame="CNU 2024", origem=URL_CNU,
                source=f"Cesgranrio - CNU (2024) - Bloco 2 - Tecnologia, Dados e Informação, prova da tarde, gabarito 1, questão {numero}")
    return item


QUESTOES = [
    cnu(21, "IPv4 x IPv6: endereçamento",
        "Ao enfrentar o desafio da escolha entre os protocolos IPv4 e IPv6, os projetistas de redes de computadores se deparam com uma decisão crucial que moldará a infraestrutura e o funcionamento das redes modernas. Essa escolha envolve uma análise detalhada das características, vantagens e desvantagens de cada protocolo, considerando não apenas as necessidades presentes, mas também as demandas futuras de uma paisagem digital em constante evolução. Há que se considerar questões referentes a compatibilidade, capacidade e custo, a fim de garantir uma transição suave e eficiente para o protocolo que melhor atenda às exigências presentes e futuras da infraestrutura de rede.\n\nEm um comparativo entre essas duas opções, o endereçamento IPv6",
        {"A": "amplia a margem de endereçamento de hosts, com um endereço estruturado em 128 bits.",
         "B": "demanda a configuração de definição de endereços manualmente por meio dos servidores DHCP.",
         "C": "elimina a necessidade do uso da pilha dupla de protocolos, por conta do campo “Limite de saltos” de seu cabeçalho.",
         "D": "oferece o método de endereçamento broadcast, no qual um pacote é entregue ao membro mais próximo de um grupo.",
         "E": "revela a necessidade premente do uso de Network Address Translation, opcional no protocolo IPv4."},
        "A",
        "O endereço IPv6 tem 128 bits, contra 32 bits do IPv4, o que amplia o espaço de endereçamento. O IPv6 não tem broadcast, permite autoconfiguração sem estado (SLAAC) e reduz a necessidade de NAT; a pilha dupla é um dos mecanismos de transição.",
        {"A": "Correta. O endereço IPv6 tem 128 bits (RFC 4291), o que amplia o número de endereços disponíveis.",
         "B": "O IPv6 permite autoconfiguração sem estado (SLAAC) e DHCPv6; configuração por servidor DHCP não é configuração manual.",
         "C": "A pilha dupla é mecanismo de transição entre IPv4 e IPv6; o campo Limite de Saltos apenas substitui o TTL do IPv4.",
         "D": "O IPv6 não tem broadcast. Entregar ao membro mais próximo de um grupo é o anycast.",
         "E": "O IPv6 reduz a necessidade de NAT, criado justamente para economizar endereços IPv4."},
        "RFC 8200 (especificação do IPv6) e RFC 4291 (arquitetura de endereçamento IPv6)"),

    cnu(25, "UDP: serviço sem conexão",
        "Um dos desafios enfrentados por projetistas de redes de computadores é decidir entre os protocolos Transmission Control Protocol (TCP) e User Datagram Protocol (UDP) para diferentes aplicações e cenários de rede. A escolha envolve considerar cuidadosamente a natureza das transmissões de dados necessárias para cada aplicação. A seleção entre TCP e UDP exige uma análise minuciosa das exigências específicas da aplicação e das características da rede, garantindo uma escolha alinhada com os requisitos de desempenho e confiabilidade da infraestrutura de rede.\n\nNo processo decisório, o projetista deve considerar que o protocolo UDP",
        {"A": "encapsula, no modelo Internet, o dado na camada de transporte em um cabeçalho chamado segmento.",
         "B": "garante, na transmissão, a entrega e a sequência de dados, com o suporte da camada de sessão.",
         "C": "implementa a conexão lógica ligando as aplicações no modo full-duplex, com reconhecimento ACK e NAK.",
         "D": "localiza-se, por ser mais simples, na camada de rede, enquanto o TCP, na camada de transporte.",
         "E": "revela-se um serviço não orientado a conexão, sem que haja uma vinculação lógica entre origem e destino."},
        "E",
        "O UDP é protocolo da camada de transporte, sem conexão: não estabelece vínculo prévio entre origem e destino, não confirma entrega nem garante ordem. Sua unidade é o datagrama; segmento é a unidade do TCP.",
        {"A": "A unidade do UDP é o datagrama; segmento é a unidade do TCP.",
         "B": "O UDP não garante entrega nem ordem, e o modelo Internet não tem camada de sessão.",
         "C": "Conexão lógica full-duplex com confirmações descreve o TCP, não o UDP.",
         "D": "UDP e TCP ficam ambos na camada de transporte.",
         "E": "Correta. O UDP não estabelece conexão nem mantém estado entre origem e destino (RFC 768)."},
        "RFC 768 (UDP) e RFC 9293 (TCP)"),

    cnu(26, "HDLC: tipos de estação",
        "Um programador de softwares de rede está trabalhando num aplicativo que manipula um protocolo que opera na camada de enlace, o High-Level Data Link Control (HDLC). No HDLC, existe um tipo de estação que opera sob o controle de outra estação, respondendo a requisições, e que não tem capacidade ou responsabilidade direta para controlar o link de dados.\n\nEsse tipo de estação é a",
        {"A": "Stuffing", "B": "Primária", "C": "Secundária", "D": "Desbalanceada", "E": "Check Sequence"},
        "C",
        "O HDLC define três tipos de estação: primária (controla o enlace e envia comandos), secundária (opera sob controle da primária e envia respostas) e combinada (faz os dois papéis). A estação descrita é a secundária.",
        {"A": "Stuffing (inserção de bits) é a técnica que impede que os dados imitem a flag 01111110; não é tipo de estação.",
         "B": "A estação primária é a que controla o enlace e emite comandos.",
         "C": "Correta. A secundária opera sob controle da primária e apenas responde.",
         "D": "Desbalanceada é uma configuração do enlace (uma primária e uma ou mais secundárias), não um tipo de estação.",
         "E": "Frame Check Sequence é o campo de verificação de erros do quadro."},
        "ISO/IEC 13239 (HDLC); Stallings, Comunicação de Dados e Redes de Computadores"),

    cnu(29, "TCP: handshake de três vias",
        "Para estabelecer uma conexão, o Transmission Control Protocol (TCP) usa um handshake de três vias. Esse handshake é necessário e suficiente para o sincronismo correto entre as duas extremidades da conexão. Em cada um dos segmentos transmitidos durante o handshake, o campo de bits de código do cabeçalho TCP é devidamente preenchido.\n\nNo primeiro segmento, o(s)",
        {"A": "bit SYN é marcado; no segundo, o bit ACK é marcado; e, no terceiro, o bit FIN é marcado.",
         "B": "bit SYN é marcado; no segundo, os bits SYN e ACK são marcados; e, no terceiro, o bit ACK é marcado.",
         "C": "bit SYN é marcado; no segundo, os bits SYN e ACK são marcados; e, no terceiro, os bits ACK e FIN são marcados.",
         "D": "bits SYN e ACK são marcados; no segundo, os bits SYN e ACK também são marcados; e, no terceiro, o bit FIN é marcado.",
         "E": "bits SYN e ACK são marcados; no segundo, os bits SYN e ACK também são marcados; e, no terceiro, os bits SYN, ACK e FIN são marcados."},
        "B",
        "O cliente envia SYN com seu número de sequência inicial; o servidor responde com SYN e ACK; o cliente confirma com ACK. O FIN só aparece no encerramento da conexão.",
        {"A": "O segundo segmento também leva SYN, para sincronizar o número de sequência do servidor; FIN encerra conexão.",
         "B": "Correta. SYN, depois SYN e ACK, depois ACK (RFC 9293, seção 3.5).",
         "C": "O terceiro segmento não leva FIN; FIN é usado só no encerramento.",
         "D": "O primeiro segmento não leva ACK, porque ainda não há nada a confirmar.",
         "E": "O primeiro segmento não leva ACK, e o terceiro não leva SYN nem FIN."},
        "RFC 9293 (TCP), seção 3.5"),
]


def validar(item: dict) -> None:
    letras = sorted(item["options"])
    assert letras == ["A", "B", "C", "D", "E"], f"{item['id']}: alternativas {letras}"
    assert item["correct"] in item["options"]
    assert sorted(item["option_explanations"]) == letras, f"{item['id']}: justificativas incompletas"
    assert item["option_explanations"][item["correct"]].startswith("Correta"), f"{item['id']}: justificativa do gabarito"
    for letra, texto in item["option_explanations"].items():
        if letra != item["correct"]:
            assert not texto.startswith("Correta"), f"{item['id']}: alternativa {letra} marcada como correta"


def conferir_gabarito_oficial() -> None:
    pasta = os.path.join(BASE, "dados", "cesgranrio_provas")
    with open(os.path.join(pasta, "cnu2024_cadernos_unicos.json"), encoding="utf-8") as f:
        unicos = json.load(f)
    g = [c for c in unicos if c["turno"] == "tarde" and "BLOCO 2 " in c["titulo"] + " " and "GABARITO 1" in c["titulo"]]
    assert len(g) == 1, len(g)
    oficial = {int(k): v for k, v in g[0]["respostas"].items()}
    for item in QUESTOES:
        n = int(item["id"].rsplit("_", 1)[1])
        assert oficial[n] == item["correct"], f"{item['id']}: {item['correct']} x oficial {oficial[n]}"


def main() -> None:
    with open(ARQ, encoding="utf-8") as f:
        banco = json.load(f)
    backup = os.path.join(BASE, f"questions.backup_{date.today():%Y%m%d}_antes_lote_b6.json")
    if not os.path.exists(backup):
        shutil.copyfile(ARQ, backup)
    for item in QUESTOES:
        validar(item)
    conferir_gabarito_oficial()
    ids = [i["id"] for i in QUESTOES]
    assert len(ids) == len(set(ids))
    restantes = [x for x in banco if not str(x.get("id", "")).startswith(PREFIXO)]
    banco_novo = restantes + QUESTOES
    with open(ARQ, "w", encoding="utf-8") as f:
        json.dump(banco_novo, f, ensure_ascii=False, indent=2)
    print(f"Lote B6 (Redes, CNU 2024 bloco 2): {len(QUESTOES)} questões (banco: {len(restantes)} -> {len(banco_novo)})")
    print(f"Backup: {os.path.basename(backup)}")


if __name__ == "__main__":
    main()
