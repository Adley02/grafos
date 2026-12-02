# Versao de arquivo unico para submeter ao Kattis.

# Baseada na API algs4-py de carubbi/RPG; ver README.md para adaptacoes.

from collections import deque
import math
import sys


# ===== algs4/utils/linklist.py =====
"""Nós e iterador da lista encadeada, com compatibilidade com Python 3."""

class Node:
    def __init__(self, item, next_node):
        self.item = item
        self.next = next_node

class LinkIterator:
    def __init__(self, current):
        self.current = current

    # Ajuste Python 3: o iterador deve retornar a si proprio.
    def __iter__(self):
        return self

    def __next__(self):
        if self.current is None:
            raise StopIteration
        item = self.current.item
        self.current = self.current.next
        return item


# ===== algs4/bag.py =====
"""Coleção Bag por lista encadeada, compatível com a API algs4-py."""



class Bag:
    def __init__(self):
        self.first = None
        self.n = 0

    def add(self, item):
        self.first = Node(item, self.first)
        self.n += 1

    def __iter__(self):
        return LinkIterator(self.first)

    def is_empty(self):
        return self.first is None

    def size(self):
        return self.n


# ===== algs4/edge.py =====
"""Aresta ponderada não direcionada. API compatível com algs4-py do professor."""


class Edge:
    def __init__(self, v, w, weight):
        self.v = v
        self.w = w
        self.weight = weight

    def either(self):
        return self.v

    def other(self, v):
        if v == self.v:
            return self.w
        if v == self.w:
            return self.v
        raise ValueError('vertice nao pertence a aresta')

    def __lt__(self, other):
        return self.weight < other.weight

    def __gt__(self, other):
        return self.weight > other.weight

    def __str__(self):
        return f'{self.v}-{self.w} {self.weight:.5f}'


# ===== algs4/edge_weighted_graph.py =====
"""Grafo ponderado não direcionado; API de algs4-py do professor."""



class EdgeWeightedGraph:
    def __init__(self, v=0, **kwargs):
        self.V = v
        self.E = 0
        self.adj = [Bag() for _ in range(v)]
        if 'file' in kwargs:
            source = kwargs['file']
            self.V = int(source.readline())
            self.adj = [Bag() for _ in range(self.V)]
            edge_count = int(source.readline())
            for _ in range(edge_count):
                a, b, peso = source.readline().split()
                self.add_edge(Edge(int(a), int(b), float(peso)))

    def add_edge(self, e):
        v = e.either()
        w = e.other(v)
        self.adj[v].add(e)
        self.adj[w].add(e)
        self.E += 1

    def edges(self):
        result = []
        for v in range(self.V):
            for edge in self.adj[v]:
                if edge.other(v) > v:
                    result.append(edge)
        return result

    def __str__(self):
        lines = [f'{self.V} vertices, {self.E} edges']
        for v in range(self.V):
            lines.append(f'{v}: ' + ' '.join(map(str, self.adj[v])))
        return '\n'.join(lines)


# ===== algs4/uf.py =====
"""Union-Find ponderado, com compressão de caminho, no estilo algs4-py."""


class UF:
    def __init__(self, n):
        self.count = n
        self.id = list(range(n))
        self.sz = [1] * n

    def find(self, p):
        while p != self.id[p]:
            self.id[p] = self.id[self.id[p]]
            p = self.id[p]
        return p

    def connected(self, p, q):
        return self.find(p) == self.find(q)

    def union(self, p, q):
        root_p = self.find(p)
        root_q = self.find(q)
        if root_p == root_q:
            return
        if self.sz[root_p] < self.sz[root_q]:
            self.id[root_p] = root_q
            self.sz[root_q] += self.sz[root_p]
        else:
            self.id[root_q] = root_p
            self.sz[root_p] += self.sz[root_q]
        self.count -= 1


# ===== algs4/min_pq.py =====
"""Fila mínima por heap binário, preservando a API algs4-py."""


class MinPQ:
    def __init__(self):
        self.pq = []

    def insert(self, v):
        self.pq.append(v)
        self.swim(len(self.pq) - 1)

    def is_empty(self):
        return not self.pq

    def size(self):
        return len(self.pq)

    def min(self):
        return self.pq[0]

    def del_min(self):
        result = self.pq[0]
        self.pq[0], self.pq[-1] = self.pq[-1], self.pq[0]
        # AJUSTE: pop() evita copiar a lista inteira (slice [: -1]).
        self.pq.pop()
        if self.pq:
            self.sink(0)
        return result

    def swim(self, k):
        while k > 0:
            parent = (k - 1) // 2
            if not self.pq[k] < self.pq[parent]:
                break
            self.pq[k], self.pq[parent] = self.pq[parent], self.pq[k]
            k = parent

    def sink(self, k):
        n = len(self.pq)
        while 2 * k + 1 < n:
            child = 2 * k + 1
            if child + 1 < n and self.pq[child + 1] < self.pq[child]:
                child += 1
            if not self.pq[child] < self.pq[k]:
                break
            self.pq[k], self.pq[child] = self.pq[child], self.pq[k]
            k = child


# ===== algs4/kruskal_mst.py =====
"""KruskalMST: mesma lógica/contrato de algs4-py do professor, documentada."""



class KruskalMST:
    def __init__(self, g):
        self.weight = 0.0
        self.mst = deque()
        self.pq = MinPQ()

        for edge in g.edges():
            self.pq.insert(edge)

        uf = UF(g.V)
        while not self.pq.is_empty() and len(self.mst) < g.V - 1:
            edge = self.pq.del_min()
            v = edge.either()
            w = edge.other(v)
            if uf.connected(v, w):
                continue
            uf.union(v, w)
            self.mst.append(edge)
            self.weight += edge.weight

    def edges(self):
        return self.mst


# ===== main.py =====
"""Treehouses (Kattis) com Kruskal da arquitetura algs4-py do professor."""




def solve(data):
    tokens = iter(data.split())

    n = int(next(tokens))       # numero total de casas
    e = int(next(tokens))       # primeiras e casas acessiveis por terra
    p = int(next(tokens))       # cabos que ja existem

    casas = []
    for _ in range(n):
        x = float(next(tokens))
        y = float(next(tokens))
        casas.append((x, y))

    # Arestas gratuitas: nao precisamos instalar cabos novos nelas.
    gratis = set()

    # Os vertices 0, 1, ..., e-1 ja estao conectados via solo.
    # Uma cadeia de e-1 arestas de peso zero e suficiente para representacao.
    for i in range(1, e):
        gratis.add((i - 1, i))

    # O Kattis numera casas comecando em 1; Python comeca em 0.
    for _ in range(p):
        a = int(next(tokens)) - 1
        b = int(next(tokens)) - 1
        if a > b:
            a, b = b, a
        gratis.add((a, b))

    grafo = EdgeWeightedGraph(n)

    # Cada par de casas tem uma possivel ligacao.
    # Ligações existentes nao geram novo custo; as demais recebem a distancia.
    for i in range(n):
        for j in range(i + 1, n):
            if (i, j) in gratis:
                peso = 0.0
            else:
                x1, y1 = casas[i]
                x2, y2 = casas[j]
                peso = math.hypot(x2 - x1, y2 - y1)
            grafo.add_edge(Edge(i, j, peso))

    arvore = KruskalMST(grafo)
    return f'{arvore.weight:.6f}'




if __name__ == "__main__":
    # Abrir e ler o arquivo de entrada
    with open("entrada.txt", "r", encoding="utf-8") as arquivo:
        entrada = arquivo.read()

    # Executar o Kruskal com os dados do arquivo
    resultado = solve(entrada)

    # Mostrar resultado no terminal
    print("Resultado:", resultado)

    # Salvar resultado em um arquivo de saída
    with open("saida.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write(resultado + "\n")

    print("Resultado salvo em saida.txt")


