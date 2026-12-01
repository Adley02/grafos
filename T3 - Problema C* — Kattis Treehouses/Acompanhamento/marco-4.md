# Marco 4 — Adaptação e integração da referência algs4 em Python

**Problema:** [Treehouses — Kattis](https://open.kattis.com/problems/treehouses)  
**Referência indicada no projeto recebido:** [carubbi/RPG — algs4-py](https://github.com/carubbi/RPG/tree/main/algs4-py/algs4)  
**Escolha:** Kruskal + `MinPQ` + `UF`.

## 1. Integração: o que foi aproveitado

O ZIP recebido já trazia os seguintes módulos **locais** com as interfaces da arquitetura algs4:

| Módulo | Papel na execução |
|---|---|
| `src/algs4/edge.py` | Classe `Edge(v,w,weight)`; `either()`, `other()` |
| `src/algs4/edge_weighted_graph.py` | `EdgeWeightedGraph`, `add_edge()`, `edges()` |
| `src/algs4/bag.py` | Coleção das listas de adjacência |
| `src/algs4/utils/linklist.py` | Nós e iterador de lista encadeada |
| `src/algs4/min_pq.py` | Fila de prioridade mínima por heap binário |
| `src/algs4/uf.py` | Union-Find ponderado com compressão de caminho |
| `src/algs4/kruskal_mst.py` | Algoritmo `KruskalMST`, usando `MinPQ` e `UF` |

**Dependências diretas mantidas no repositório:** `KruskalMST` importa `MinPQ` e `UF`; `EdgeWeightedGraph` importa `Bag` e `Edge`; `Bag` importa `Node` e `LinkIterator`. `main.py` importa `Edge`, `EdgeWeightedGraph` e `KruskalMST`. A pasta `src/algs4` inclui **todas** as dependências de código requeridas por esses imports. A única dependência de execução externa a essa pasta é a **biblioteca padrão do Python**.

O ZIP original declarava ter reconstituído os módulos conforme a API de referência e incluía comentários sobre suas adaptações. **Esta entrega verifica o funcionamento dos módulos locais, mas não declara uma comparação linha a linha com uma versão ou commit específico do repositório externo.** Para uma comparação literal, é necessário identificar o commit da versão fornecida pelo professor.

## 2. Estratégia específica para Treehouses

O enunciado recebe:
- `n`: número de casas;
- `e`: quantidade inicial de casas acessíveis via terra;
- `p`: número de cabos preexistentes;
- `n` pares de coordenadas;
- `p` pares de casas previamente conectadas.

Criamos um grafo não direcionado completo, com

\[
E_g = \frac{n(n-1)}{2}.
\]

Para qualquer par de casas `(i,j)`, o peso é a distância

\[
w(i,j) = \sqrt{(x_i-x_j)^2+(y_i-y_j)^2}
\]

**exceto** quando a ligação já está disponível, caso em que o **custo adicional é 0**. No caso das primeiras `e` casas, conectadas via terra, uma cadeia de `e−1` arestas gratuitas é suficiente para garantir que todo esse grupo seja acessível. Os `p` cabos preexistentes também são representados como arestas de peso 0.

Assim, a MST gerada por Kruskal minimiza **somente o comprimento adicional de cabos**; os cabos antigos e os acessos terrestres não são cobrados outra vez.

```mermaid
flowchart TD
    A["Ler n, e, p, coordenadas e cabos"] --> B["Converter IDs para índices 0..n-1"]
    B --> C["Identificar conexões gratuitas"]
    C --> D["Criar EdgeWeightedGraph completo"]
    D --> E["Inserir arestas na MinPQ"]
    E --> F["Retirar a menor aresta"]
    F --> G{"UF.connected(v,w)?"}
    G -->|"Sim"| H["Descartar aresta: ciclo"]
    G -->|"Não"| I["UF.union(v,w); mst.append; somar peso"]
    H --> J{"mst tem V-1 arestas?"}
    I --> J
    J -->|"Não"| F
    J -->|"Sim"| K["Imprimir custo com 6 casas decimais"]
```

## 3. Alterações implementadas e justificativas

| Local | Alteração/adaptação | Justificativa |
|---|---|---|
| `src/main.py` | Função `construir_grafo(data)` separa a preparação do grafo de `solve(data)` | O rastreador e a solução usam **exatamente o mesmo** grafo; evita duplicação do parser |
| `src/main.py` | Conversão de IDs do Kattis (1..n) para índices Python (0..n−1) | Compatibilidade com `UF.id` e `EdgeWeightedGraph.adj` |
| `src/main.py` | Arestas de peso zero em cadeia entre as primeiras `e` casas | Representa acesso terrestre sem adicionar cabo |
| `src/main.py` | Arestas de peso zero para `p` ligações antigas | Cabos existentes não devem ser cobrados |
| `src/main.py` | Grafo completo e `math.hypot()` para pesos não gratuitos | Considera cada ligação nova possível e calcula corretamente seu comprimento |
| `src/main.py` | `solve()` usa `KruskalMST(grafo)` e devolve `weight:.6f` | Entrada e saída exigidas pelo Kattis; tolerância numérica menor que 0,001 |
| `src/algs4/utils/linklist.py` | `LinkIterator.__iter__()` retorna `self` | Atende ao protocolo de iterador do Python 3 |
| `src/algs4/min_pq.py` | `del_min()` remove o último elemento com `list.pop()` | Evita copiar a lista inteira com fatiamento e conserva custo do heap |
| `rastreamento.py` | Instrumentação externa ao `KruskalMST` que executa suas mesmas operações | Exibe fila, `UF`, MST e peso para **Marco 3**, sem alterar a regra algorítmica |
| `gerar_kattis.py` | Reúne os módulos locais em `src/main_kattis.py` | Entrega em arquivo único e reduz risco de divergência entre versão modular e submissão |
| `testes.py` | Casos fixos, rastreamento, comparação com Prim e equivalência do arquivo único | Valida o comportamento após a integração |

**O núcleo de `KruskalMST` foi mantido:**

```python
while not self.pq.is_empty() and len(self.mst) < g.V - 1:
    edge = self.pq.del_min()
    v = edge.either()
    w = edge.other(v)
    if uf.connected(v, w):
        continue
    uf.union(v, w)
    self.mst.append(edge)
    self.weight += edge.weight
```

O que mudou no `main.py` nesta entrega é **apenas a separação da função de construção do grafo**; o algoritmo da MST não foi modificado. As adaptações em `MinPQ` e `LinkIterator` já estavam presentes no ZIP recebido.

> **Observação importante sobre estruturas:** a implementação de **Kruskal** usa `MinPQ`, `UF` e `mst`. Ela **não tem** o vetor `edgeTo` típico de implementações de **Prim**. A lista `adj` do grafo guarda arestas incidentes, mas o Kruskal trabalha com a fila de **todas as arestas**, e não com uma fila de vértices vizinhos.

## 4. Estrutura final do projeto

```text
T3-Treehouses/
├── README.md
├── src/
│   ├── main.py                 # parser, construcao do grafo e solucao
│   ├── main_kattis.py          # pacote em arquivo unico, gerado
│   └── algs4/
│       ├── __init__.py
│       ├── edge.py
│       ├── edge_weighted_graph.py
│       ├── bag.py
│       ├── min_pq.py
│       ├── uf.py
│       ├── kruskal_mst.py
│       └── utils/
│           ├── __init__.py
│           └── linklist.py
├── dados/
│   ├── exemplo1.in
│   ├── rastreio-manual.in
│   └── casos-de-teste.txt
├── acompanhamento/
│   ├── marco-3.md
│   ├── marco-4.md
│   ├── rastreamento-executado.txt
│   └── execucao-local.txt
├── rastreamento.py
├── gerar_kattis.py
└── testes.py
```

## 5. Execução reproduzível

**Ambiente:** Python 3, sem necessidade de instalar pacotes adicionais.  
**Diretório de trabalho:** raiz `T3-Treehouses/`.

### Linux/macOS (ou terminal com redirecionamento `<`)

```bash
python src/main.py < dados/exemplo1.in
python src/main.py < dados/rastreio-manual.in
python rastreamento.py dados/rastreio-manual.in
python gerar_kattis.py
python testes.py
```

### Windows PowerShell

```powershell
Get-Content dados/exemplo1.in | python src/main.py
Get-Content dados/rastreio-manual.in | python src/main.py
python rastreamento.py dados/rastreio-manual.in
python gerar_kattis.py
python testes.py
```

Saídas da solução, nessa ordem:

```text
4.236068
9.000000
```

O comando `rastreamento.py` imprime o estado **de cada iteração** e verifica que seu resultado coincide com `main.solve(data)`. `gerar_kattis.py` recria o arquivo único a partir dos módulos locais. `testes.py` executa os testes fixos e aleatórios.

Para enviar ao Kattis, copiar ou submeter apenas **`src/main_kattis.py`** (sem outros arquivos).

## 6. Resultados dos testes e evidências

A execução feita nesta entrega verificou:

- **10 casos específicos**: os três exemplos publicados do problema, casos com ligações prévias/acessos terrestres, casos limite e o caso de rastreamento. Todos passaram com tolerância absoluta de `0.001`.
- **120 instâncias pseudoaleatórias**, com semente fixa `random.Random(42)`, comparadas com uma implementação independente do algoritmo de Prim; todos os resultados corresponderam dentro da tolerância.
- **2 execuções de equivalência** entre a implementação modular e `main_kattis.py` (exemplo oficial 1 e rastreamento).
- **Rastreamento de cinco iterações**, incluindo uma rejeição por ciclo, cujo total corresponde ao resultado de `solve`: `9.000000`.

Registros de execução: `acompanhamento/execucao-local.txt` e `acompanhamento/rastreamento-executado.txt`.

**Limitação:** não foi efetuada submissão ao juiz do Kattis nesta execução; portanto **não** se declara verdict `Accepted` nem tempo/memória oficiais do juiz. A validação é local. O professor ou grupo deve executar a submissão final.

## 7. Análise de complexidade e cuidado de escala

Para `n` casas, o grafo tem `E_g = n(n−1)/2` arestas:

- Construção do grafo e das listas de adjacência: **O(n²)**;
- Inserções e remoções na `MinPQ` binária: **O(E_g log E_g)** no pior caso;
- Operações do `UF`: tempo amortizado quase constante por operação (`O(α(n))`);
- **Tempo total:** `O(n² log n)`;
- **Memória total:** `O(n²)` — o grafo e o heap armazenam as arestas.

Para `n = 1.000`, há **499.500 arestas potenciais**, portanto a implementação é relativamente pesada em Python. A análise assintótica não garante aprovação sob limites de tempo do juiz; é importante verificar **tempo e memória reais no Kattis**. A exigência deste trabalho de reutilizar a arquitetura `algs4` explica a opção por uma implementação clara e diretamente rastreável.

## 8. Conclusão e responsabilidades do grupo

A solução adapta a entrada geométrica do Treehouses para um grafo com custos adicionais, executa Kruskal com módulos locais organizados segundo a arquitetura algs4 e registra uma execução verificável. O **Marco 3** apresenta estados e decisões; o **Marco 4** demonstra organização, justificativas, integração e testes.

**Antes de entregar:** preencher integrantes/autoria e, se exigido, incluir a referência exata/commit do código da disciplina e a evidência da submissão ao Kattis.

**Declaração de uso de IA:** esta versão recebeu auxílio de IA na elaboração dos documentos, separação de funções, instrumentalização do rastreamento, geração do arquivo único e ampliação dos testes. A equipe deve revisar e compreender as decisões e o código antes da apresentação.
