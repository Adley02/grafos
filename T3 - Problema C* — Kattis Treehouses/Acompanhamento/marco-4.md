[marco-4.md](https://github.com/user-attachments/files/35651080/marco-4.md)
# Marco 4 — Adaptação e integração

**Trabalho Prático 3 — Resolução de Problemas com Grafos**  
**Problema:** [Treehouses — Kattis](https://open.kattis.com/problems/treehouses)  
**Linguagem:** Python 3  
**Algoritmo:** Kruskal (árvore geradora mínima)  
**Referência da disciplina:** [algs4-py/algs4](https://github.com/carubbi/RPG/tree/main/algs4-py/algs4)

## 1. Integração da implementação de referência

A solução utiliza a estrutura e o funcionamento do algoritmo `KruskalMST` apresentado na biblioteca Python da disciplina. Na referência, o Kruskal recebe um `EdgeWeightedGraph` já construído. Porém, a entrada do problema Treehouses contém o número de casas, as coordenadas de cada casa, o número de casas acessíveis por terra e os pares de casas que já possuem cabos de passagem.

Para integrar essas informações, criamos `src/main.py`, responsável por **ler a entrada do Kattis, construir o grafo ponderado e chamar `KruskalMST`**. O programa minimiza o comprimento total dos **novos cabos para o trânsito de pessoas**, sem tratar o problema como uma rede elétrica.

Na construção do grafo, cada casa corresponde a um vértice e cada possível ligação entre duas casas corresponde a uma aresta não direcionada. Como qualquer par de casas pode receber uma nova ligação, o programa considera todos os pares distintos.

O núcleo do Kruskal foi mantido: todas as arestas são inseridas em uma fila de prioridade mínima (`MinPQ`); a menor aresta é retirada; o `Union-Find` (`UF`) verifica se seus vértices já pertencem ao mesmo componente; se não pertencerem, os componentes são unidos, a aresta é adicionada à MST e seu peso é acumulado. O processo termina ao selecionar `V - 1` arestas.

## 2. Adaptações realizadas e justificativas

| Arquivo/estrutura | Adaptação realizada | Justificativa |
|---|---|---|
| `src/main.py` | Criado para ler `n`, `e`, `p`, as coordenadas e as ligações existentes. | O Kattis fornece dados diferentes do grafo pronto exigido pela referência. |
| `src/main.py` | Converte a numeração dos pares informados (de `1` a `n`) para índices de `0` a `n-1`. | Compatibilizar a entrada do problema com os índices dos vértices da biblioteca Python. |
| `src/main.py` | Liga as primeiras `e` casas por uma cadeia de `e - 1` arestas de peso zero. | Essas casas já são acessíveis por terra; a cadeia representa sua conectividade sem custo de cabo novo. |
| `src/main.py` | Define peso zero para cada um dos `p` cabos já instalados. | Uma ligação disponível não exige a compra de cabo adicional. |
| `src/main.py` | Calcula as distâncias das demais ligações usando `math.hypot(dx, dy)`. | O peso de um novo cabo é a distância euclidiana entre as duas casas. |
| `src/main.py` | Imprime o peso da árvore com seis casas decimais. | Produzir a saída numérica exigida pelo Kattis, respeitando a tolerância de erro. |
| `src/algs4/min_pq.py` | Usa `pop()` na remoção final do heap, em vez do fatiamento que cria outra lista. | Evitar cópia desnecessária da fila durante `del_min()`, sem alterar a escolha da menor aresta. |
| `src/algs4/utils/linklist.py` | Implementa `__iter__()` no iterador da lista encadeada. | Permitir iteração com `for` no Python 3. |
| `src/main_kattis.py` | Reúne a solução e suas classes auxiliares em um único arquivo. | Permitir submissão em um ambiente que recebe um único arquivo-fonte. |

Os módulos auxiliares do projeto foram **organizados/reconstituídos com interfaces compatíveis** com a biblioteca `algs4-py`. Não afirmamos que sejam cópias idênticas, linha por linha, dos arquivos do professor. As alterações de desempenho e compatibilidade foram registradas acima.

**Não foi alterada a decisão central do `KruskalMST`:** a aresta é escolhida pelo menor peso, entra na árvore somente quando une componentes diferentes e a condição de parada continua relacionada a `V - 1` arestas. As conexões preexistentes são tratadas na construção do grafo, sem modificar essa regra.

### 2.1. Como são representadas as ligações gratuitas

O conjunto `gratis` armazena os pares que não exigem construção de novos cabos. Uma ligação existente pode ter distância física diferente de zero, mas seu **custo adicional** é zero:

```python
if (i, j) in gratis:
    peso = 0.0
else:
    x1, y1 = casas[i]
    x2, y2 = casas[j]
    peso = math.hypot(x2 - x1, y2 - y1)
```

Por exemplo, se as casas 1 e 3 já têm um cabo, a aresta correspondente recebe peso zero, e o Kruskal poderá aproveitá-la sem aumentar a soma dos novos cabos. Se as primeiras `e` casas já são acessíveis por terra, basta conectá-las na representação por uma cadeia de arestas fictícias de peso zero: não estamos afirmando que há cabos físicos entre elas.

## 3. Dependências diretas e organização

O repositório precisa conter os módulos locais usados pelo `main.py`. A versão preparada do projeto apresenta a seguinte estrutura:

```text
T3-Treehouses/
├── README.md
├── acompanhamento/
│   ├── marco-1.md
│   ├── marco-2.md
│   ├── marco-3.md
│   ├── marco-4.md
│   └── marcos.md              # consolidado, exigido na entrega
├── dados/
│   ├── exemplo1.in
│   └── casos-de-teste.txt
├── src/
│   ├── main.py
│   ├── main_kattis.py
│   └── algs4/
│       ├── __init__.py
│       ├── edge.py
│       ├── edge_weighted_graph.py
│       ├── kruskal_mst.py
│       ├── min_pq.py
│       ├── uf.py
│       ├── bag.py
│       └── utils/
│           ├── __init__.py
│           └── linklist.py
└── testes.py
```

Os arquivos `main.py`, `main_kattis.py`, os módulos `algs4`, `testes.py` e os dados de exemplo devem ser enviados junto com esta documentação. **O arquivo `marco-4.md` sozinho não executa a solução.** Não são necessárias bibliotecas Python externas, apenas Python 3 e os arquivos locais da pasta `src/algs4`.

A pasta `acompanhamento` pode conservar marcos separados para facilitar a consulta, mas o professor solicita também o arquivo consolidado **`acompanhamento/marcos.md`**. Por isso, este conteúdo deve ser incorporado a ele antes da entrega.

## 4. Execução reproduzível

O teste a seguir foi executado com a versão de `src/main.py` que lê a entrada padrão até o fim (`sys.stdin.buffer.read()`). Para evitar que o programa continue esperando o fim da entrada durante a digitação manual, utilizamos redirecionamento de um arquivo de entrada.

### 4.1. Entrada do exemplo oficial 1

Arquivo: `dados/exemplo1.in`

```text
3 1 0
0.0 0.0
2.0 0.0
1.0 2.0
```

Nesse exemplo, existem três casas; somente a primeira tem acesso terrestre; não existe nenhum cabo pré-instalado. As distâncias possíveis são `2`, `√5` e `√5`. O Kruskal escolhe a aresta de peso `2` e uma das arestas de peso `√5`.

### 4.2. Comandos para executar

Abra um terminal na **raiz do projeto** (a pasta que contém `src` e `dados`).

**No CMD do Windows ou em um terminal Unix:**

```bash
python src/main.py < dados/exemplo1.in
```

**No PowerShell do Windows:**

```powershell
Get-Content -Raw dados/exemplo1.in | python src/main.py
```

**Saída registrada da execução local:**

```text
4.236068
```

O valor exato é `2 + √5 = 4.236067977...`. A saída exibida no enunciado do Kattis é `4.236067`; a diferença é menor que `0.001`, tolerância admitida pelo problema.

Para repetir a bateria de testes do projeto, execute:

```bash
python testes.py
```

### 4.3. Testes locais observados

Na execução local desta versão do projeto, foram obtidos os seguintes resultados:

| Caso | Saída |
|---|---:|
| Exemplo oficial 1 do Kattis | `4.236068` |
| Um cabo já existente entre duas casas | `2.000000` |
| Duas casas acessíveis por terra | `1.000000` |
| Todas as casas acessíveis por terra | `0.000000` |
| Cabos preexistentes já conectam todas as casas | `0.000000` |
| Apenas uma casa | `0.000000` |
| Cabo preexistente entre casas sem acesso terrestre | `2.000000` |

O arquivo `testes.py` também verificou **120 instâncias aleatórias**, comparando a saída do Kruskal com uma solução independente por Prim, sem encontrar divergências acima da tolerância de `0.001`.

Esses são testes **locais**. Eles não devem ser apresentados como comprovação de `Accepted` no Kattis; essa evidência deverá ser obtida por submissão à plataforma e documentada no Marco 6.

## 5. Complexidade e justificativa da implementação

Considerando `V = n` casas, o programa gera até `E = V(V - 1)/2` arestas, uma para cada par de casas. Gerar o grafo demanda `O(V²)` operações e memória `O(V²)`. As operações na fila mínima custam `O(log E)` por inserção ou remoção, e o Union-Find realiza consultas e uniões com custo amortizado muito baixo graças à união por tamanho e à compressão de caminhos.

Assim, para esta implementação que armazena todas as arestas, o **tempo de pior caso é `O(V² log V)` e o espaço é `O(V²)`**. A substituição do fatiamento por `pop()` na `MinPQ` evita que a remoção da menor aresta incorra em cópia linear da lista, o que comprometeria essa análise.

## 6. Síntese da adaptação

O Marco 4 consistiu em integrar a referência `algs4-py` ao formato específico do Treehouses. A lógica de Kruskal, a fila mínima e o Union-Find foram preservados; a principal adaptação foi criar o grafo ponderado com custos de novas ligações e custos zero para acessos existentes. Os módulos auxiliares foram incluídos localmente para permitir execução sem instalar a biblioteca do professor no computador.

**Referências:**

- [Enunciado do trabalho T3 — Ricardo Carubbi](https://github.com/carubbi/RPG/blob/main/mat-didatico/trabalhos/T3.md)
- [Biblioteca Python de referência `algs4-py`](https://github.com/carubbi/RPG/tree/main/algs4-py/algs4)
- [Problema Treehouses — Kattis](https://open.kattis.com/problems/treehouses)

**Observação de entrega:** registrar também no `README.md` o uso de inteligência artificial e manter o repositório autocontido, conforme solicitado no T3. A equipe deve conferir o código e compreender as decisões antes da apresentação.
