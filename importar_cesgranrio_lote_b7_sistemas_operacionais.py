"""Fase B, lote B7: Sistemas Operacionais (Cesgranrio), aberto para a Fase E (apostila de Infraestrutura).

Fonte: CNU 2024, prova da tarde, gabarito 1, bloco 2 (Tecnologia, Dados e Informação), Eixo 3, questões
24 (threads), 27 (escalonamento não preemptivo) e 28 (alocação encadeada sem FAT). Caderno em
dados/cesgranrio_provas/cnu2024/caderno_tarde_b2.pdf; gabarito final (alterado em 11/09/2024) conferido em
cnu2024_cadernos_unicos.json; o bloco 2 da tarde não teve questão anulada.

Uso: python importar_cesgranrio_lote_b7_sistemas_operacionais.py   (idempotente)
"""
import json
import os
import shutil
from datetime import date

BASE = os.path.dirname(os.path.abspath(__file__))
ARQ = os.path.join(BASE, "questions.json")
PREFIXO = "cesg_b7_"
URL_CNU = "https://www.gov.br/gestao/pt-br/concursonacional/caderno-de-provas-e-gabaritos"
SO = dict(subject="Sistemas Operacionais", category="ti", cargos=["auditor_ti"], escopo="edital_ba_2022")


def cnu(numero, topic, question, options, correct, explanation, option_explanations, fundamento):
    item = {"topic": topic, "question": question, "options": options, "correct": correct,
            "explanation": explanation, "option_explanations": option_explanations, "fundamento": fundamento,
            "banca": "CESGRANRIO", "nivel": "superior", "gabarito_oficial_conferido": True,
            "gabarito_status": "definitivo", "lote": "B7"}
    item.update(SO)
    item.update(id=f"{PREFIXO}cnu2024_b2_{numero}", certame="CNU 2024", origem=URL_CNU,
                source=f"Cesgranrio - CNU (2024) - Bloco 2 - Tecnologia, Dados e Informação, prova da tarde, gabarito 1, questão {numero}")
    return item


QUESTOES = [
    cnu(24, "Processos e threads",
        "Um projetista de sistema operacional pretende desenvolver um sistema multitarefa, no que concerne à criação de processos. Para isso, ele pretende que os seguintes requisitos sejam atendidos:\n\nI - a comunicação interprocessos deve ser eficiente;\nII - o processo de criação e destruição deve ser eficiente;\nIII - deve ser permitido que os processos compartilhem um mesmo espaço de endereçamento e dados.\n\nQual unidade de execução em sistemas operacionais atende aos requisitos apresentados?",
        {"A": "build()", "B": "fork()", "C": "ioctl()", "D": "malloc()", "E": "thread()"},
        "E",
        "Threads do mesmo processo compartilham o espaço de endereçamento, os dados e os arquivos abertos; por isso se comunicam pela memória comum e são criadas e destruídas com custo menor que processos. O fork() cria um processo filho com espaço de endereçamento próprio (cópia do pai).",
        {"A": "build() não é chamada de sistema nem unidade de execução.",
         "B": "fork() cria um processo novo com espaço de endereçamento separado; não atende ao requisito III e é mais custoso.",
         "C": "ioctl() é chamada de sistema para controlar dispositivos.",
         "D": "malloc() aloca memória dinâmica; não cria unidade de execução.",
         "E": "Correta. Threads compartilham espaço de endereçamento e dados, com criação e comunicação baratas."},
        "Silberschatz, Galvin e Gagne, Fundamentos de Sistemas Operacionais, capítulo de threads; Tanenbaum, Sistemas Operacionais Modernos"),

    cnu(27, "Escalonamento não preemptivo",
        "O objetivo da multiprogramação é ter processos em execução o tempo todo para maximizar a utilização de CPU. O escalonamento de CPU lida com o problema de decidir a quais processos na fila de processos prontos a CPU deverá ser alocada.\n\nNo escalonamento não preemptivo, depois que a CPU é alocada a um processo, o processo só é removido da CPU quando ele passa para o estado de espera ou quando",
        {"A": "outro processo mais prioritário fica pronto.", "B": "ele entra em loop infinito.",
         "C": "ele diminui a sua prioridade no sistema.", "D": "a sua fatia de tempo termina.", "E": "ele termina."},
        "E",
        "No escalonamento não preemptivo (cooperativo), o processo mantém a CPU até liberá-la por conta própria: ao passar para o estado de espera (por exemplo, por E/S) ou ao terminar. Retirar a CPU por chegada de processo mais prioritário ou por fim da fatia de tempo é preempção.",
        {"A": "Retirar a CPU porque um processo mais prioritário ficou pronto é preempção por prioridade.",
         "B": "Em escalonamento não preemptivo, um laço infinito prende a CPU; o sistema não o remove.",
         "C": "Mudança de prioridade não retira a CPU no esquema não preemptivo.",
         "D": "Fim da fatia de tempo (quantum) é preempção, típica do round-robin.",
         "E": "Correta. Sem preempção, a CPU só é liberada na espera ou no término."},
        "Silberschatz, Galvin e Gagne, Fundamentos de Sistemas Operacionais, capítulo de escalonamento da CPU"),

    cnu(28, "Alocação encadeada de arquivos",
        "A natureza de acesso direto dos discos permite flexibilidade na implementação de arquivos, mas é importante determinar a melhor forma para alocar espaço a esses arquivos de modo que o espaço em disco seja utilizado com eficácia e os arquivos sejam acessados rapidamente. A alocação encadeada resolve os problemas da alocação contígua.\n\nNo entanto, quando a alocação encadeada não adota a File Allocation Table (FAT), ocorre",
        {"A": "fragmentação externa", "B": "fragmentação de arquivos", "C": "falha de acesso aos blocos dos arquivos",
         "D": "ineficiência no acesso aos blocos dos arquivos", "E": "impedimento de acesso aos blocos dos arquivos"},
        "D",
        "Na alocação encadeada, cada bloco guarda o ponteiro para o próximo. Não há fragmentação externa, mas o acesso direto ao bloco i exige percorrer os i blocos anteriores, o que torna o acesso ineficiente. A FAT reúne os ponteiros numa tabela que pode ficar em memória e acelera o acesso.",
        {"A": "A alocação encadeada elimina a fragmentação externa; esse é o problema da alocação contígua.",
         "B": "Os blocos espalhados são próprios do método e não constituem o problema apontado.",
         "C": "O acesso não falha; apenas exige percorrer a cadeia de ponteiros.",
         "D": "Correta. O acesso direto é ineficiente porque exige seguir a cadeia de ponteiros bloco a bloco.",
         "E": "O acesso não é impedido; só fica lento."},
        "Silberschatz, Galvin e Gagne, Fundamentos de Sistemas Operacionais, capítulo de implementação de sistemas de arquivos"),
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
    backup = os.path.join(BASE, f"questions.backup_{date.today():%Y%m%d}_antes_lote_b7.json")
    if not os.path.exists(backup):
        shutil.copyfile(ARQ, backup)
    for item in QUESTOES:
        validar(item)
    conferir_gabarito_oficial()
    restantes = [x for x in banco if not str(x.get("id", "")).startswith(PREFIXO)]
    banco_novo = restantes + QUESTOES
    with open(ARQ, "w", encoding="utf-8") as f:
        json.dump(banco_novo, f, ensure_ascii=False, indent=2)
    print(f"Lote B7 (Sistemas Operacionais, CNU 2024 bloco 2): {len(QUESTOES)} questões (banco: {len(restantes)} -> {len(banco_novo)})")
    print(f"Backup: {os.path.basename(backup)}")


if __name__ == "__main__":
    main()
