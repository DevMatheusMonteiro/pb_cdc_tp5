from utils import Graph, Heap

def dijkstra(graph: Graph, start: object) -> tuple[dict[object, float], dict[object, float | None]]:
    dist: dict[object, float] = {node: float("inf") for node in graph}
    predecessors:dict[object, float | None] = {node: None for node in graph}
    hops: dict[object, int] = {node: float("inf") for node in graph}
    dist[start] = 0
    hops[start] = 0
    heap: Heap = Heap()
    heap.push((0, 0, start)) # (dist, hops, node)

    while heap:
        current_dist, _, current_node = heap.pop()
        if current_dist > dist[current_node]:
            continue

        for neighbor, weight in graph.adj(current_node):
            new_dist = dist[current_node] + weight
            new_hops = hops[current_node] + 1
            if (
                new_dist < dist[neighbor]
                or
                (new_dist == dist[neighbor] and new_hops < hops[neighbor])
            ):
                dist[neighbor] = new_dist
                hops[neighbor] = new_hops
                predecessors[neighbor] = current_node
                heap.push((new_dist, new_hops, neighbor))

    return dist, predecessors

def reconstruct_path(predecessors: dict[object, float | None], start: object, end: object) -> list[object]:
    path = []
    current = end
    while current is not None:
        path.append(current)
        current = predecessors[current]
    path.reverse()
    return path if (path and path[0] == start) else []

def exec_excercise_01():
    """
        Implementação do algoritmo de Dijkstra usando uma min-heap de prioridade.

        Adicionei critérios de desempate por número de saltos e valor do nó, para isso,
        cada entrada na heap armazena uma tupla (distância, saltos, nó). Assim, quando
        dois caminhos têm o mesmo custo, o heap ordena automaticamente pelo menor
        número de saltos.

        A condição de relaxamento aceita uma nova entrada quando:
            (a) new_dist < dist[v] — caminho estritamente mais curto, ou
            (b) new_dist == dist[v] AND new_hops < hops[v] — mesmo custo, mas menos saltos

        Após o término, reconstruct_path percorre o dicionário de predecessores
        do destino até a origem e inverte a lista para obter a ordem correta.

        Análise de Desempenho:
            Seja V = número de vértices e E = número de arestas.

            Tempo: O((V + E) log E)
            - Para cada aresta relaxada, fazemos um push na heap → O(log E).
            - No pior caso relaxamos todas as E arestas e visitamos todos os V vértices.

            Espaço: O(V + E)
            - Os dicionários dist, hops e predecessors ocupam O(V) cada.
            - A heap pode ter até O(E) entradas.
    """
    print("="*40)
    print("Exercício 1")
    print("="*40)

    graph = Graph()
    for u, v, p in [
        ('A','B',4), ('A','C',2), ('C','B',1),
        ('B','D',5), ('C','D',8), ('C','E',10),
        ('D','E',2), ('A','G',3),  ('A','H',3)
    ]:
        graph.add_edge(u, v, p)
    graph.add_node('F')

    start = 'A'
    print(f"Grafo: {graph} | Início: {start}")
    dist, predecessors = dijkstra(graph, start)
    for node in sorted(graph.nodes):
        if node == start:
            continue
        if dist[node] == float("inf"):
            print(f"Nó {node} é inacessível a partir de {start}")
        else:
            path = reconstruct_path(predecessors, start, node)
            print(
                f"Caminho mais curto de {start} "
                f"para {node}: {' -> '.join(path)} (distância: {dist[node]})"
            )

exec_excercise_01()
