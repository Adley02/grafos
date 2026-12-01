# Marco 3 — Rastreamento manual do algoritmo de Kruskal

**Problema:** [Treehouses — Kattis](https://open.kattis.com/problems/treehouses)  
**Implementação rastreada:** `src/algs4/kruskal_mst.py`, com `src/main.py` para construir o grafo.  
**Arquivos de reprodução:** `dados/rastreio-manual.in` e `rastreamento.py`.

## 1. Objetivo e interpretação

No Treehouses, cada casa é um **vértice**. Toda ligação possível entre duas casas é uma **aresta não direcionada**. O custo de instalar uma ligação nova é a distância euclidiana entre os pontos. As primeiras `e` casas já são alcançáveis umas pelas outras por terra; `p` pares de casas têm cabos preexistentes. Estas conexões têm **custo adicional zero**.

Queremos uma **árvore geradora mínima (MST)** do grafo com os custos ajustados: o peso somado da MST é o comprimento total dos **cabos novos**. Kruskal sempre considera uma aresta de menor peso disponível e a incorpora somente se ela ligar componentes distintos.

> **Convenção de índices:** o Kattis numera as casas de **1 a 5**; a implementação guarda os vértices no vetor Python por **0 a 4**. As arestas das tabelas usam 1–5 para facilitar a leitura; os vetores `UF.id` e `UF.sz` usam posições 0–4.

## 2. Instância escolhida para o rastreamento

Arquivo `dados/rastreio-manual.in`:

```text
5 2 1
0 0
1 0
2 0
10 0
11 0
4 5
```

- `n = 5` casas, `e = 2` acessíveis por terra, `p = 1` cabo existente.
- Casas: 1 = (0,0), 2 = (1,0), 3 = (2,0), 4 = (10,0), 5 = (11,0).
- Casas **1–2** estão conectadas por acesso terrestre; peso 0.
- Casas **4–5** já estão ligadas por cabo; peso 0.
- **Objetivo:** selecionar `V − 1 = 4` arestas, sem ciclos.

```mermaid
flowchart LR
    A((Casa 1)) ---|"0 · terra"| B((Casa 2))
    B ---|"1 · novo"| C((Casa 3))
    C ---|"8 · novo"| D((Casa 4))
    D ---|"0 · cabo existente"| E((Casa 5))
    A -.-|"2 · descartar: ciclo"| C
```

O desenho exibe apenas as arestas relevantes à execução. O **grafo construído pelo código é completo**, com `5·4/2 = 10` arestas.

### Arestas do grafo completo

| Aresta | Peso | Origem do peso |
|---|---:|---|
| 1–2 | 0 | Acesso por terra |
| 4–5 | 0 | Cabo já instalado |
| 2–3 | 1 | Distância euclidiana |
| 1–3 | 2 | Distância euclidiana |
| 3–4 | 8 | Distância euclidiana |
| 2–4 | 9 | Distância euclidiana |
| 3–5 | 9 | Distância euclidiana |
| 1–4 | 10 | Distância euclidiana |
| 2–5 | 10 | Distância euclidiana |
| 1–5 | 11 | Distância euclidiana |

As arestas estão **ordenadas apenas para esta tabela**. No programa, `MinPQ` é um **heap binário mínimo**, e sua lista interna **não fica totalmente ordenada**; apenas o menor peso fica na raiz.

## 3. Estruturas algs4 e seus estados iniciais

| Estrutura | Arquivo | Função | Estado inicial |
|---|---|---|---|
| `EdgeWeightedGraph` | `edge_weighted_graph.py` | Grafo ponderado, listas de adjacência `adj` | `V=5`, `E=10` |
| `Bag` + `Node` | `bag.py`, `utils/linklist.py` | Armazenar arestas incidentes a cada vértice | Cada aresta aparece nas duas adjacências |
| `Edge` | `edge.py` | Guardar `v`, `w` e `weight` | Dez objetos de aresta |
| `MinPQ` | `min_pq.py` | Retirar a aresta de menor custo | Dez arestas; mínimo = 0 |
| `UF` | `uf.py` | Controlar componentes disjuntos e detectar ciclos | `id=[0,1,2,3,4]`, `sz=[1,1,1,1,1]`, `count=5` |
| `mst` (`deque`) | `kruskal_mst.py` | Guardar arestas aceitas | `[]` |
| `weight` (`float`) | `kruskal_mst.py` | Somar pesos aceitos | `0.0` |

**Estado inicial exato da fila** após executar `for edge in g.edges(): pq.insert(edge)`:

```text
[1-2:0, 4-5:0, 2-3:1, 3-4:8, 1-3:2,
 1-4:10, 2-4:9, 1-5:11, 3-5:9, 2-5:10]
```

Essa lista representa **os índices internos do heap** neste programa, não a ordem de retirada. Com arestas de mesmo peso, outra implementação correta pode escolher uma ordem diferente.

## 4. Rastreamento passo a passo

Em cada passagem do `while`, `MinPQ.del_min()` remove uma aresta. `UF.connected(v,w)` verifica se já existe caminho entre suas extremidades. Se não existir, `UF.union(v,w)` une os componentes, a aresta entra em `mst` e seu peso é somado.

| Passo | Aresta retirada | Decisão | `UF.id` após passo | Componentes (`count`) | `mst` após passo | Peso total |
|---:|---|---|---|---:|---|---:|
| 0 | — | Inicialização | `[0,1,2,3,4]` | 5 | `[]` | 0 |
| 1 | 1–2 (0) | **Aceita**: acesso por terra | `[0,0,2,3,4]` | 4 | `[1–2]` | 0 |
| 2 | 4–5 (0) | **Aceita**: cabo preexistente | `[0,0,2,3,3]` | 3 | `[1–2,4–5]` | 0 |
| 3 | 2–3 (1) | **Aceita**: liga a casa 3 | `[0,0,0,3,3]` | 2 | `[1–2,4–5,2–3]` | 1 |
| 4 | 1–3 (2) | **Descartada**: criaria ciclo | `[0,0,0,3,3]` | 2 | `[1–2,4–5,2–3]` | 1 |
| 5 | 3–4 (8) | **Aceita**: une os dois grupos | `[0,0,0,0,3]` | 1 | `[1–2,4–5,2–3,3–4]` | **9** |

### Evolução do `UF.sz` (tamanho armazenado nas raízes)

```text
Inicial  [1,1,1,1,1]
Passo 1  [2,1,1,1,1]
Passo 2  [2,1,1,2,1]
Passo 3  [3,1,1,2,1]
Passo 4  [3,1,1,2,1]   # descarte, sem união
Passo 5  [5,1,1,2,1]
```

`UF.id` guarda **ponteiros de pai**, não necessariamente a raiz direta. Por isso, no último passo, `id[4]=3` ainda é válido: `4 → 3 → 0` (índices Python), e `find(4)` encontra a raiz `0`. Apenas o tamanho armazenado na posição de raiz em `UF.sz` deve ser interpretado como o tamanho atual do componente.

### Fila mínima após cada operação

Esta é a representação interna **real** retornada pelo script de rastreamento. `del_min()` retira o primeiro elemento, coloca o último na raiz e executa `sink()` para restaurar a propriedade do heap.

```text
Antes   [1-2:0, 4-5:0, 2-3:1, 3-4:8, 1-3:2, 1-4:10, 2-4:9, 1-5:11, 3-5:9, 2-5:10]
Passo 1 [4-5:0, 1-3:2, 2-3:1, 3-4:8, 2-5:10, 1-4:10, 2-4:9, 1-5:11, 3-5:9]
Passo 2 [2-3:1, 1-3:2, 3-5:9, 3-4:8, 2-5:10, 1-4:10, 2-4:9, 1-5:11]
Passo 3 [1-3:2, 3-4:8, 3-5:9, 1-5:11, 2-5:10, 1-4:10, 2-4:9]
Passo 4 [3-4:8, 2-4:9, 3-5:9, 1-5:11, 2-5:10, 1-4:10]
Passo 5 [2-4:9, 1-4:10, 3-5:9, 1-5:11, 2-5:10]
```

**Justificativa das decisões:** nos passos 1, 2, 3 e 5, as extremidades estavam em componentes diferentes, por isso as arestas podiam ser acrescentadas sem ciclo. No passo 4, as casas 1 e 3 já tinham caminho `1 → 2 → 3`; incluir 1–3 fecharia um ciclo. Após o passo 5, há quatro arestas aceitas para cinco vértices, então a MST está completa.

## 5. Explicação individual de uma etapa no código algs4

**Passo 4 — por que `1–3` é rejeitada?**

Trecho de `src/algs4/kruskal_mst.py`:

```python
edge = self.pq.del_min()
v = edge.either()
w = edge.other(v)
if uf.connected(v, w):
    continue
uf.union(v, w)
self.mst.append(edge)
self.weight += edge.weight
```

1. `del_min()` retira a aresta **1–3**, de peso **2**.
2. `either()` e `other()` devolvem seus dois vértices. Em índices Python, são `0` e `2`.
3. `UF.find(0) == UF.find(2) == 0`, porque a MST já contém 1–2 e 2–3.
4. `UF.connected(0,2)` devolve `True`. O `continue` encerra essa iteração.
5. Portanto **não** ocorrem `union`, `mst.append` nem soma do peso. O custo permanece **1**.

No **passo 5**, a aresta 3–4 (índices `2` e `3`) conecta raízes distintas. O algoritmo faz `union`, acrescenta a aresta em `mst`, soma `8` ao custo e chega a `9`.

## 6. Resultado e parada

```text
Arestas aceitas na MST: 1–2 (0), 4–5 (0), 2–3 (1), 3–4 (8)
Cabos NOVOS instalados: 2–3 (1), 3–4 (8)
Custo adicional mínimo: 1 + 8 = 9
Saída: 9.000000
```

A condição do `while` é:

```python
while not self.pq.is_empty() and len(self.mst) < g.V - 1:
```

Como `len(mst) = 4 = V − 1`, o algoritmo termina. Ele **não precisa retirar** as cinco arestas que ainda restam na fila.

Uma justificativa da **otimalidade** é a propriedade do corte: Kruskal escolhe a menor aresta que liga componentes distintos; adicionar essa aresta é seguro para construir uma MST. A detecção de ciclos mantém a solução acíclica e, ao final de `V−1` inclusões, todos os vértices estão conectados.

## 7. Como reproduzir e apresentar individualmente

Na raiz do repositório:

```bash
python rastreamento.py dados/rastreio-manual.in
python src/main.py < dados/rastreio-manual.in
```

No PowerShell do Windows, para a segunda linha:

```powershell
Get-Content dados/rastreio-manual.in | python src/main.py
```

O primeiro comando mostra a fila, `UF.id`, `UF.sz`, `UF.count`, `mst`, decisões e custo a cada passo. O segundo produz apenas `9.000000`.

**Roteiro curto para explicar ao professor:** "O grafo é completo, mas acessos terrestres e cabos preexistentes têm custo zero. A fila mínima devolve a aresta de menor peso. O Union-Find informa se ela criaria ciclo. Se não cria, Kruskal adiciona à MST e soma o custo. No passo 4 descartei 1–3 porque 1 e 3 já estavam unidos; no passo 5 escolhi 3–4 para reunir os dois componentes. O custo adicional final é 9."

**Nota de escopo:** o exemplo foi elaborado especificamente para o Marco 3, de forma a exibir arestas gratuitas **e** rejeição por ciclo. O arquivo `dados/exemplo1.in` reproduz o primeiro exemplo conhecido do enunciado, que também está disponível para testes.
