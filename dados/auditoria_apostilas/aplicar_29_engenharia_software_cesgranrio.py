"""Fase E do PLANO_MODO_CESGRANRIO.md: apostila de Engenharia de Software.

1. Correções da releitura de 02/12/2026: FURPS+ classifica todos os requisitos (o F é funcional);
   complexidade ciclomática é o número de caminhos do conjunto base e limite superior de testes para
   cobrir instruções, não "mínimo para cobrir todos os ramos"; ISO/IEC 25010 revista em 2023 (nove
   características); GIL do CPython com compilação opcional sem GIL desde o Python 3.13.
2. Acréscimos guiados pelas 12 questões reais da Cesgranrio (BNDES 2024, Desenvolvimento): definições
   do IFPUG para EE, SE e CE e tabela de contribuição; Mediator versus Facade; acoplamento de conteúdo;
   seções novas de fundamentos de programação (numeração, parâmetros, estruturas de dados, hash,
   complexidade, grafos, concorrência, Java e Python), de agilidade em escala (Nexus, SAFe, LeSS) e
   "Como a Cesgranrio cobra".
Idempotente. Relatório: dados/auditoria_apostilas/29_engenharia_software_cesgranrio.md
Uso (na pasta do app): python dados/auditoria_apostilas/aplicar_29_engenharia_software_cesgranrio.py
"""
import json
import os
import shutil
import sys

APP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ARQ = os.path.join(APP, "apostilas_conteudo.json")
BACKUP = os.path.join(APP, "apostilas_conteudo.backup_20261202_antes_engenharia_software.json")
dados = json.load(open(ARQ, encoding="utf-8"))
ap = next(a for a in dados if a["title"] == "Manual: Engenharia de Software")
S = ap["sections"]

if any(s["title"].startswith("26. Como a Cesgranrio") for s in S):
    print("Apostila de Engenharia de Software já atualizada para a Cesgranrio; nada a fazer.")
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


# ------------------------------------------------------------ 2. Requisitos
s2 = sec("2. Engenharia de Requisitos")
b = bul(s2, "Classificação dos Requisitos")
b[1] = ("1. Requisitos Funcionais (RF): descrevem as funções, os serviços e o comportamento que o software DEVE oferecer (ex.: 'O sistema deve calcular o ICMS devido'). "
        "2. Requisitos Não Funcionais (RNF): restrições e atributos de qualidade (desempenho, segurança, usabilidade, disponibilidade, portabilidade). "
        "Sommerville divide os RNF em requisitos de produto, organizacionais e externos (por exemplo, legais). "
        "O modelo FURPS+ classifica todos os requisitos: o F (funcionalidade) corresponde aos funcionais, e URPS (usabilidade, confiabilidade, desempenho, suportabilidade) mais o '+' (restrições de projeto, implementação, interface e físicas) aos não funcionais.")
b = bul(s2, "Processo de Engenharia de Requisitos")
b[1] = b[1] + (" Pressman descreve sete tarefas: concepção, levantamento, elaboração, negociação, especificação, validação e gestão; Sommerville agrupa em elicitação e análise, especificação e validação, com o gerenciamento ao longo do processo.")

# ------------------------------------------------------------ 8. Testes
s8 = sec("8. Testes de Software")
b = bul(s8, "Complexidade Ciclomática")
b[1] = trocar(b[1], "É também o número mínimo de casos de teste para cobrir todos os ramos independentes.",
              "É o número de caminhos independentes do conjunto base (teste de caminho básico) e, segundo Pressman, o limite superior de casos de teste necessários para executar todas as instruções ao menos uma vez.")

# ------------------------------------------------------------ 12. Qualidade
s12 = sec("12. Requisitos em Profundidade")
b = bul(s12, "ISO/IEC 25010:2011")
b[0] = "ISO/IEC 25010 (2011 e revisão de 2023)"
b[1] = ("A edição de 2011 traz oito características de qualidade de produto: adequação funcional, eficiência de desempenho, compatibilidade, usabilidade, confiabilidade, segurança, manutenibilidade e portabilidade. "
        "A revisão de 2023 passou a nove: a usabilidade virou capacidade de interação, a portabilidade virou flexibilidade e entrou a segurança contra danos (safety), separada da segurança da informação (security). "
        "Como a maioria das provas e materiais ainda usa a de 2011, confira a versão que o enunciado cita.")

# ------------------------------------------------------------ 13. Acoplamento
s13 = sec("13. GRASP")
b = bul(s13, "Tipos de acoplamento")
b[1] = b[1] + (" O de conteúdo é o pior: um componente modifica diretamente os dados internos de outro (BNDES 2024, Desenvolvimento, questão 45, em que 'de comunicação' e 'funcional', nomes de tipos de coesão, eram distratores).")

# ------------------------------------------------------------ 14. GoF
s14 = sec("14. Padrões GoF Complementares")
b = bul(s14, "Comportamentais restantes")
b[1] = b[1] + (" Mediator versus Facade: o Facade simplifica, num só sentido, o acesso a um subsistema, e os objetos do subsistema não o conhecem; "
               "o Mediator coordena objetos que cooperam num protocolo multidirecional, e eles se comunicam por ele em vez de se referirem uns aos outros (questão 43).")

# ------------------------------------------------------------ 19. Python
s19 = sec("19. Linguagens")
b = bul(s19, "Python")
b[1] = ("Linguagem dinâmica e interpretada, com tipagem forte. Na implementação CPython, o GIL impede que threads executem bytecode Python em paralelo, o que limita código dependente de CPU; "
        "desde o Python 3.13 existe uma compilação opcional sem GIL (free-threaded), que ainda não é a padrão. Muito usada em automação, dados e IA.")
b = bul(s19, "Java")
b[1] = b[1] + (" Modificadores de acesso: public (qualquer pacote), protected (pacote e subclasses), sem modificador (só o pacote) e private (só a classe). "
               "Enumeração: public enum DiaDaSemana {SEGUNDA, TERCA, ...}; a palavra-chave é enum, e só o public a torna visível em todos os pacotes (questão 37).")

# ------------------------------------------------------------ 22. APF
s22 = sec("22. Métricas")
b = bul(s22, "Tipos de função (IFPUG)")
b[1] = ("Funções de dados: ALI (arquivo lógico interno, mantido pela aplicação) e AIE (arquivo de interface externa, só referenciado pela aplicação e mantido por outra). "
        "Funções transacionais, conforme a intenção primária do processo elementar: EE (entrada externa: processa dados vindos de fora da fronteira para manter ALI ou alterar o comportamento do sistema); "
        "SE (saída externa: envia dados para fora da fronteira com lógica além da simples recuperação, ou seja, com cálculo, dado derivado, manutenção de ALI ou alteração de comportamento); "
        "CE (consulta externa: apresenta dados apenas recuperados, sem cálculo nem dado derivado). "
        "Relatório com totais ou agrupamentos calculados é SE, mesmo que seja só para impressão (BNDES 2024, Desenvolvimento, questão 40; 'Impressão Externa' e 'Relatório Externo' não existem no IFPUG).")
b = bul(s22, "Complexidade")
b[1] = b[1] + (" Contribuição em pontos de função (baixa, média, alta): ALI 7, 10, 15; AIE 5, 7, 10; EE 3, 4, 6; SE 4, 5, 7; CE 3, 4, 6.")

# ------------------------------------------------------------ novas seções antes das referências
ref = S.pop()
assert ref["title"].startswith("24. Referências")

S.append({
    "title": "24. Fundamentos de Programação, Estruturas de Dados e Algoritmos",
    "content": "A prova de Desenvolvimento do BNDES 2024 cobrou fundamentos que costumam ficar fora das apostilas de Engenharia de Software: aritmética em outras bases, passagem de parâmetros, tabela hash, caminho mínimo em grafos, primitivas de sincronização e leitura de código em Java e Python.",
    "bullets": [
        ["Sistemas de Numeração",
         "Binário (base 2), octal (8), decimal (10) e hexadecimal (16, dígitos 0 a 9 e A a F). Cada dígito hexadecimal equivale a 4 bits, e cada octal a 3. "
         "Soma em hexadecimal, da direita para a esquerda, com 'vai um' a cada 16: (3B7E)16 + (C8A5)16: E + 5 = 19 = 3, vai 1; 7 + A + 1 = 18 = 2, vai 1; B + 8 + 1 = 20 = 4, vai 1; 3 + C + 1 = 16 = 0, vai 1; resultado (10423)16 (questão 49). Confira pelo decimal: 15.230 + 51.365 = 66.595."],
        ["Passagem de Parâmetros",
         "Por valor: a função recebe uma cópia, e alterá-la não muda a variável do chamador. Por referência: a função recebe o acesso à própria variável ou objeto, e as alterações aparecem no chamador. "
         "Java e Python passam a referência por valor: reatribuir o parâmetro não afeta o chamador, mas alterar um objeto mutável (lista.append) afeta. Na questão 59, a continua 5 e b vira [5, 10]."],
        ["Estruturas de Dados",
         "Pilha (LIFO: o último a entrar é o primeiro a sair), fila (FIFO), lista ligada, árvore binária de busca (busca O(log n) se balanceada, O(n) se degenerada), heap (fila de prioridade) e tabela hash. "
         "Na tabela hash, a função de hash mapeia a chave para um índice; chaves diferentes podem colidir no mesmo índice. O tratamento de colisões usa encadeamento (lista em cada posição) ou endereçamento aberto (sondagem linear, quadrática ou hash duplo). "
         "Sem tratamento, o segundo valor sobrescreve o primeiro: com hash(k) = k % 10, as chaves 15, 25 e 35 caem todas no índice 5 (questão 56)."],
        ["Complexidade de Algoritmos",
         "Busca sequencial O(n); busca binária O(log n), só em vetor ordenado. Ordenação: bolha, seleção e inserção O(n²); merge sort e heap sort O(n log n); quicksort O(n log n) no caso médio e O(n²) no pior caso."],
        ["Algoritmos em Grafos",
         "Busca em largura (BFS, usa fila; menor número de arestas em grafo sem peso) e em profundidade (DFS, usa pilha ou recursão). "
         "Caminho mínimo de uma origem: Dijkstra (pesos não negativos, questão 50) e Bellman-Ford (aceita pesos negativos e detecta ciclo negativo). Entre todos os pares: Floyd-Warshall. "
         "Árvore geradora mínima: Kruskal e Prim. Fluxo máximo: Ford-Fulkerson. Bubblesort e Quicksort são ordenação, não grafos."],
        ["Concorrência e Sincronização",
         "Condição de corrida: o resultado depende da ordem de execução das threads no acesso a dado compartilhado. "
         "Mutex: exclusão mútua, só uma thread por vez na seção crítica (questão 39). Semáforo contador: permite até N threads. Variável de condição: bloqueia até uma condição ser verdadeira. "
         "Monitor: combina exclusão mútua e variáveis de condição. Barreira: sincroniza threads num ponto do código. Na questão 39, cada uma dessas definições era um distrator. "
         "Impasse (deadlock) exige as quatro condições de Coffman: exclusão mútua, posse e espera, não preempção e espera circular."],
        ["Leitura de Código Python",
         "dict.values() devolve os valores; set() elimina repetidos e não garante ordem; sorted() devolve nova lista ordenada, enquanto lista.sort() ordena no lugar e devolve None. "
         "Na questão 46, {'f': 1, 'g': 2, 'h': 1, 'i': 2, 'j': 3} vira [1, 2, 1, 2, 3], depois {1, 2, 3} e, ordenado, [1, 2, 3]. Tuplas e strings são imutáveis; listas, dicionários e conjuntos são mutáveis."],
    ],
    "tip": ["Rode o Código no Papel",
            "Em questão de saída de código, escreva o valor de cada variável linha a linha. A banca coloca nas alternativas os resultados de quem pula uma etapa (esqueceu o set, trocou chaves por valores, ignorou a colisão)."],
})

S.append({
    "title": "25. Agilidade em Escala: Nexus, SAFe e LeSS",
    "content": "O Scrum (papéis, eventos e artefatos) está na apostila de Gestão e Governança de TI. Aqui ficam os frameworks para vários times trabalhando no mesmo produto, tema cobrado pela Cesgranrio (BNDES 2024, Desenvolvimento, questão 48).",
    "bullets": [
        ["Nexus (Scrum.org)",
         "Framework para 3 a 9 Scrum Teams sobre um único Product Backlog, com foco nas dependências e na integração. "
         "Acrescenta ao Scrum uma responsabilidade (accountability): o Time de Integração Nexus (Nexus Integration Team), formado pelo Product Owner, por um Scrum Master e por membros do time de integração, que responde pelo Incremento Integrado e coordena, treina e supervisiona a aplicação do Nexus e do Scrum. "
         "Eventos: Refinamento, Nexus Sprint Planning, Nexus Daily Scrum, Nexus Sprint Review e Nexus Sprint Retrospective. Artefatos: Product Backlog, Nexus Sprint Backlog e Incremento Integrado. "
         "Na questão 48, 'Nexus Boss', 'Dono da Integração Nexus' e 'Planejador Integrado Nexus' eram nomes inventados."],
        ["SAFe (Scaled Agile Framework)",
         "Organiza vários times em Agile Release Trains (ART), que planejam juntos no PI Planning (incremento de programa, em geral de 8 a 12 semanas). Papéis próprios: Release Train Engineer (facilitador do trem), Product Management e System Architect."],
        ["LeSS (Large-Scale Scrum)",
         "Mantém o Scrum de um time e o aplica a vários: um Product Owner e um Product Backlog para até cerca de oito times; acima disso, LeSS Huge, com áreas de requisitos."],
    ],
    "tip": ["Nexus Acrescenta um Time, não um Chefe",
            "O Nexus não cria gerente: a novidade é o Time de Integração Nexus. Os três papéis do Scrum (Product Owner, Scrum Master e Developers) continuam iguais em cada time."],
})

S.append({
    "title": "26. Como a Cesgranrio Cobra Engenharia de Software",
    "content": "O banco do simulado tem 12 questões reais da Cesgranrio ligadas a esta apostila, todas da prova de Desenvolvimento do BNDES 2024: Pontos de Função (40), Java (37), concorrência (39), padrões de projeto (43), testes (44), acoplamento (45), Python (46), Nexus (48), numeração (49), grafos (50), tabela hash (56) e passagem de parâmetros (59). Sete das doze cobram fundamentos de programação.",
    "bullets": [
        ["1. Caso Concreto, Pergunta Técnica",
         "O enunciado descreve uma equipe e um problema (funções falham antes da integração; seis times precisam trabalhar juntos; um relatório agrupa vendas) e pede a técnica, o teste ou o tipo de função. Identifique a palavra decisiva: 'antes da integração' leva a teste de unidade; 'agrupadas' leva a dado derivado e, portanto, a SE."],
        ["2. Código para Executar de Cabeça",
         "Quatro das doze trazem código (Python, Java, pseudocódigo de hash e de passagem de parâmetros) ou conta (soma hexadecimal). As alternativas erradas são os resultados de erros típicos de execução."],
        ["3. Nomes Inventados e Termos Vizinhos",
         "A banca mistura nomes que não existem ('Impressão Externa', 'Relatório Externo', 'Nexus Boss', 'enumeration') com termos reais de outra lista (tipos de coesão numa questão de acoplamento; Facade numa questão que pede Mediator; algoritmos de ordenação numa questão de grafos). Saber a lista oficial elimina metade das alternativas."],
        ["4. Definição que Caracteriza 'Unicamente'",
         "Na questão do mutex, as cinco alternativas descreviam primitivas reais (variável de condição, monitor, mutex, semáforo, barreira). A banca pede o traço que distingue o conceito, não uma frase genericamente verdadeira."],
    ],
    "tip": ["Estratégia de Prova",
            "Revise as listas fechadas (23 padrões GoF, tipos de coesão e de acoplamento, EE, SE e CE com a tabela de pontos, 14 diagramas UML, papéis do Nexus) e treine leitura de código curto em Python e Java. Em conta de base numérica, confira pelo decimal."],
})

ref["title"] = "27. Referências e Conferência"
ref["content"] = "Conferência realizada em 21/09/2026, com aprofundamento em 22/09/2026 (seção 23) e revisão para o padrão Cesgranrio em 02/12/2026 (seções 24 a 26 e ajustes nas anteriores)."
b = bul(ref, "Referências")
b[1] = b[1] + (" Revisão de 02/12/2026: ISO/IEC 25010:2023; IFPUG Counting Practices Manual 4.3.1; Nexus Guide (Scrum.org); Scrum Guide 2020; Cormen et al., Algoritmos; Silberschatz, Fundamentos de Sistemas Operacionais (sincronização e impasse); "
               "documentação oficial do Python 3.13 (compilação sem GIL) e do Java (modificadores de acesso e enum).")
ref["bullets"].append(
    ["Corrigido na revisão de 02/12/2026",
     "FURPS+ classifica todos os requisitos, não só os não funcionais; complexidade ciclomática como caminhos do conjunto base e limite superior de testes; ISO/IEC 25010 revista em 2023; GIL do CPython com compilação opcional sem GIL."])
S.append(ref)

ap["subtitle"] = ("Processos e Ágil em escala, Requisitos, UML 2.5, SOLID e GRASP, Padrões GoF, Arquiteturas e Microsserviços, REST, Testes, "
                  "Java, Python e fundamentos de programação, Persistência, Git, CI/CD, Pontos de Função e como a Cesgranrio cobra")

json.dump(dados, open(ARQ, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"Apostila de Engenharia de Software atualizada: {len(S)} seções.")
