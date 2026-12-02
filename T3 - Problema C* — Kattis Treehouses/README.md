# T3 — Treehouses | Árvore Geradora Mínima com Kruskal

**Universidade de Fortaleza (Unifor)**  
**Trabalho Prático 3 — Resolução de Problemas com Grafos**  
**Orientador:** Prof. Me. Ricardo Carubbi  
**Problema:** [Treehouses — Kattis](https://open.kattis.com/problems/treehouses)  
**Linguagem:** Python 3

## Integrantes

- Arthur Gomes de Aguiar
- Guilherme Adley de Souza Batista

> Inserir as matrículas dos integrantes antes da entrega, caso exigidas pela turma.

## 1. Descrição do problema

O *Treehouses* apresenta casas construídas em árvores que devem estar interligadas para permitir o trânsito de pessoas. O objetivo é encontrar o **menor comprimento total de cabos novos** necessário para que todas as casas possam ser alcançadas.

Algumas casas já possuem acesso por terra e podem existir cabos entre pares de casas. Essas ligações disponíveis **não geram custo adicional de instalação**. Neste trabalho, os cabos representam ligações de passagem entre as casas, **não uma rede de transmissão de energia elétrica**.

A entrada informa:

- `n`: número de casas;
- `e`: quantidade de casas iniciais que já possuem acesso por terra (casas `1` até `e`);
- `p`: quantidade de cabos já instalados;
- `n` pares `(x, y)`: coordenadas de cada casa;
- `p` pares de identificadores: casas que já estão ligadas por cabos.

A saída é um único número real: o comprimento mínimo total de **cabos novos**, com precisão suficiente para a tolerância do Kattis.

## 2. Modelagem em grafo

A solução modela o problema como um **grafo completo, não direcionado e ponderado**:

| Elemento | Representação |
| --- | --- |
| Vértice | Uma casa na árvore |
| Aresta | Possibilidade de instalar uma ligação entre duas casas |
| Peso | Comprimento adicional de cabo necessário |
| Ligação existente | Aresta com peso `0`, pois não exige cabo novo |

Para uma ligação nova entre as casas `i` e `j`, usamos a distância euclidiana:

\[
d(i,j)=\sqrt{(x_i-x_j)^2+(y_i-y_j)^2}
\]

Os primeiros `e` vértices são conectados por **arestas fictícias de peso zero**, representando o acesso terrestre; cada um dos `p` cabos existentes também é tratado com peso zero. Essas arestas fictícias não significam que foi instalado um cabo físico entre as casas acessíveis por terra.

## 3. Algoritmo escolhido: Kruskal

Escolhemos o **algoritmo de Kruskal**, que constrói uma Árvore Geradora Mínima (MST) selecionando as arestas de menor peso que unem componentes ainda separadas.

A implementação utiliza duas estruturas importantes:

- **`MinPQ` (fila de prioridade mínima):** permite retirar a próxima aresta candidata de menor peso. No código da disciplina, essa fila usa um *heap mínimo*.
- **`UF` (Union-Find):** verifica se os extremos de uma aresta já pertencem à mesma componente. Se pertencem, a aresta é descartada por formar ciclo; se não, a operação `union()` reúne as componentes.

O fluxo é:

1. Ler as casas e as ligações já disponíveis.
2. Criar o grafo com as distâncias e os pesos zero das conexões preexistentes.
3. Inserir as arestas na `MinPQ`.
4. Retirar repetidamente a aresta de menor peso.
5. Se `find(u) != find(v)`, aceitar a aresta, executar `union(u, v)` e acumular seu peso; caso contrário, descartá-la.
6. Encerrar quando forem aceitas `n - 1` arestas e apresentar o peso total.

O Union-Find da implementação usa **união por tamanho (`sz`)** e **compressão de caminho** nas buscas `find()`. O vetor `sz` representa o número de vértices de uma componente, **não o rank** mostrado em algumas ferramentas de visualização.

## 4. Implementação de referência e adaptações

**Referência disponibilizada na disciplina:** [repositório `algs4-py/algs4`](https://github.com/carubbi/RPG/tree/main/algs4-py/algs4), especialmente `kruskal_mst.py`, `min_pq.py`, `uf.py`, `edge.py` e `edge_weighted_graph.py`.

A solução mantém a **lógica de seleção do Kruskal**. As adaptações principais foram:

| Arquivo / ponto | Adaptação | Justificativa |
| --- | --- | --- |
| `src/main.py` | Leitura do formato de entrada `n`, `e`, `p`, coordenadas e cabos existentes | O Kruskal da referência recebe um grafo ponderado já construído |
| `src/main.py` | Conversão dos identificadores dos cabos existentes de base 1 para base 0 | Adequação aos índices internos do Python |
| `src/main.py` | Construção do grafo completo e cálculo dos pesos com `math.hypot()` | Criar as possibilidades de conexão a partir das coordenadas |
| `src/main.py` | Representação de acessos terrestres e cabos existentes com peso zero | Evitar cobrança de cabos novos onde já existe passagem |
| `src/algs4/min_pq.py` | Uso de `pop()` na remoção final do heap em vez de copiar a lista por fatiamento | Evitar cópia desnecessária a cada remoção, preservando o comportamento do heap |
| `src/algs4/utils/linklist.py` | Implementação de `__iter__()` no iterador | Compatibilidade com iteração em Python 3 |
| `src/main_kattis.py` | Reunião dos módulos necessários em um arquivo único | Permitir submissão do código em arquivo único na plataforma |

**Não foi necessário mudar a condição de parada `n - 1` do Kruskal**, pois as conexões gratuitas já entram no grafo como arestas de peso zero e podem ser selecionadas pela MST sem somar comprimento adicional.

Os arquivos da solução baseados na referência foram organizados de forma compatível com sua interface; não representam uma cópia literal de todos os arquivos originais.

## 5. Estrutura do repositório

Estrutura prevista para a entrega do T3:

```text
T3-Treehouses/
├── README.md
├── acompanhamento/
│   ├── marcos.md             # consolidado exigido pelo professor
│   ├── marco-1.md            # opcional: marcos também separados
│   ├── marco-2.md
│   ├── marco-3.md
│   └── marco-4.md
├── src/
│   ├── main.py
│   ├── main_kattis.py
│   └── algs4/
│       ├── __init__.py
│       ├── kruskal_mst.py
│       ├── min_pq.py
│       ├── uf.py
│       ├── edge.py
│       ├── edge_weighted_graph.py
│       ├── bag.py
│       └── utils/
│           ├── __init__.py
│           └── linklist.py
├── dados/
│   ├── exemplo1.in
│   ├── entrada_5_casas.txt   # caso didático da apresentação, se adicionado
│   └── casos-de-teste.txt
├── testes.py
└── evidencias/
    └── accepted.png         # adicionar somente após obter Accepted
```

> O arquivo `acompanhamento/marcos.md` deve reunir todos os marcos, e a pasta `evidencias/` deve conter a comprovação da submissão quando disponível. Não considere os itens indicados como opcionais ou pendentes como já enviados ao GitHub.

## 6. Como executar

### Requisitos

- Python 3 instalado;
- todos os arquivos em `src/algs4/` presentes no repositório;
- nenhuma dependência externa instalada por `pip` é necessária para a versão fornecida.

### Executar o exemplo oficial 1

Na raiz do projeto, **no PowerShell do VS Code (Windows)**:

```powershell
Get-Content -Raw .\dados\exemplo1.in | python .\src\main.py
```

Saída esperada:

```text
4.236068
```

Em terminais como Bash, a execução equivalente é:

```bash
python src/main.py < dados/exemplo1.in
```

### Executar com um arquivo `entrada.txt` local

Se estiver utilizando a versão de demonstração que abre `entrada.txt` e grava `saida.txt`, mantenha os arquivos na mesma pasta e execute:

```powershell
python .\Main.py
```

Essa variante é conveniente para apresentar o programa no VS Code, mas **não deve ser usada para submissão ao Kattis** sem restaurar a leitura pela entrada padrão.

### Executar os testes

Na raiz do projeto:

```powershell
python .\testes.py
```

### Submeter no Kattis

A versão de arquivo único está em `src/main_kattis.py` e usa a **entrada padrão (`stdin`)**. Ela imprime apenas o resultado numérico, sem mensagens adicionais. A aceitação definitiva depende da submissão à plataforma.

## 7. Exemplos e resultados

### Exemplo oficial 1 do Kattis

**Entrada**

```text
3 1 0
0.0 0.0
2.0 0.0
1.0 2.0
```

A MST escolhe a ligação de comprimento `2` e uma ligação de comprimento `√5`, chegando a `2 + √5 = 4.236067977...`.

**Saída do programa**

```text
4.236068
```

O enunciado apresenta `4.236067`; a diferença é inferior à tolerância de `0.001`.

### Exemplo didático da apresentação: 5 casas

**Entrada**

```text
5 1 0
2.0 5.0
1.0 4.0
3.0 4.0
1.0 1.0
1.0 0.0
```

Identificando as casas internamente de `0` a `4`, uma MST possível utiliza as arestas `3–4`, `0–1`, `0–2` e `1–3` (a ordem de arestas empatadas pode variar):

| Aresta | Peso |
| --- | ---: |
| 3–4 | `1` |
| 0–1 | `√2` |
| 0–2 | `√2` |
| 1–3 | `3` |

**Saída do programa**

```text
6.828427
```

Esse caso é didático, **não** é um dos exemplos oficiais do Kattis.

## 8. Complexidade

Como qualquer par de casas pode receber uma ligação, são geradas até `E = n(n - 1) / 2` arestas.

- **Tempo:** `O(n² log n)`. Gerar todas as arestas custa `O(n²)`; as operações de heap para as possíveis arestas resultam em até `O(E log E)`.
- **Espaço:** `O(n²)`, devido ao armazenamento das possíveis arestas e da fila de prioridade. O Union-Find utiliza `O(n)` de memória adicional.

## 9. Casos especiais e testes

A solução considera situações como mais de uma casa com acesso terrestre, cabos preexistentes entre diferentes pares, todas as casas já conectadas, uma única casa e arestas rejeitadas por formarem ciclos.

Na versão local do projeto, foram executados e conferidos:

- o exemplo oficial 1 do Kattis;
- seis casos específicos de conexões existentes e condições de limite;
- 120 casos aleatórios comparados com uma implementação independente de Prim.

Esses testes locais passaram. **Isso não substitui a evidência de `Accepted` exigida pelo trabalho.**

## 10. Status da submissão

**Accepted no Kattis:** *não comprovado neste README*. Depois da submissão, adicionar a captura em `evidencias/accepted.png` (ou PDF) e atualizar esta seção com o resultado real.

## 11. Declaração de uso de inteligência artificial

Foram utilizadas ferramentas de inteligência artificial como apoio na **explicação dos algoritmos, elaboração da documentação, adaptação e revisão do código, construção de exemplos e planejamento de testes**. Os integrantes são responsáveis por compreender, verificar, justificar e apresentar o funcionamento da solução e por realizar a submissão final.

## 12. Referências

- [Kattis — Treehouses](https://open.kattis.com/problems/treehouses)
- [Repositório da disciplina — `algs4-py/algs4`](https://github.com/carubbi/RPG/tree/main/algs4-py/algs4)
- [Enunciado do Trabalho Prático 3 — T3](https://github.com/carubbi/RPG/blob/main/mat-didatico/trabalhos/T3.md)
- [VisuAlgo — Union-Find / Disjoint Set Union](https://visualgo.net/en/ufds)
