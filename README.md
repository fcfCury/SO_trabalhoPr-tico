# Simulador de Memória Virtual com Paginação por Demanda

Trabalho Prático de Sistemas Operacionais - Simulador de gerenciamento de Memória Virtual implementando quatro políticas de substituição de páginas.

## 📋 Descrição

Este simulador implementa e compara o desempenho de quatro algoritmos de substituição de páginas em um sistema de memória virtual com paginação por demanda:

- **FIFO** (First-In, First-Out) - Remove a página mais antiga na memória
- **RAND** (Aleatória) - Remove uma página escolhida aleatoriamente
- **LRU** (Least Recently Used) - Remove a página menos recentemente usada
- **MIN/OPT** (Ótima) - Remove a página que não será usada por mais tempo (teórica)

## 🚀 Compilação e Execução

### Compilar
```bash
g++ -o exec main.cpp -std=c++11 -Wall
```

### Executar
```bash
# Linux/Mac
./exec < entrada.txt > saida.txt

# Windows PowerShell
Get-Content entrada.txt | .\exec > saida.txt
```

### Com Makefile
```bash
make          # Compila
make test     # Executa com entrada.txt
make clean    # Remove executável
```

## 📥 Formato de Entrada

```
<Tamanho memória física (bytes)>
<Tamanho memória virtual (bytes)>
<Arquitetura: x86 ou x64>
<Número de páginas virtuais>

<Número de sequências>

<Número de requisições da sequência 1>
<Índices das páginas separados por espaço>

<Número de requisições da sequência 2>
<Índices das páginas separados por espaço>
...
```

**Exemplo (entrada.txt):**
```
4096
16384
x86
16

1

8
0 1 2 3 0 1 4 0
```

## 📤 Formato de Saída

```
<Tamanho da página (bytes)>
<Número de frames>
<Tamanho do swap (bytes)>

<Número da sequência>

<Sequência de requisições>
FIFO
<Tempo (segundos)>
<Page faults>
<Páginas no swap>
RAND
<Tempo (segundos)>
<Page faults>
<Páginas no swap>
LRU
<Tempo (segundos)>
<Page faults>
<Páginas no swap>
MIN
<Tempo (segundos)>
<Page faults>
<Páginas no swap>
```

## 🧪 Geração de Casos de Teste

### Opção 1: Gerador Unificado (Recomendado)
```bash
python gerar_casos.py --todos
```
Gera: teste_pequeno.txt, teste_medio.txt, teste_grande.txt, teste_patologico.txt, teste_localidade.txt

### Opção 2: Gerador Original
```bash
python gerar_testes.py
```

### Opção 3: Gerador com Argumentos
```bash
python gen.py -p 32 -s 5 --min_req 50 --max_req 200 > custom.txt
```

**Opções do gen.py:**
- `-p`: Número de páginas (padrão: 16)
- `-s`: Número de sequências (padrão: 3)
- `--min_req`: Mínimo de requisições (padrão: 10)
- `--max_req`: Máximo de requisições (padrão: 100)
- `--mfisica`: Memória física em bytes (padrão: 4096)
- `--mvirtual`: Memória virtual em bytes (padrão: 16384)
- `--arquitetura`: x86, x64 (padrão: x86)

## 📊 Análise de Resultados

```bash
python analisar_resultados.py saida.txt
```

Exibe estatísticas comparativas:
- Número de page faults por política
- Tempo de execução
- Taxa de page fault
- Comparação entre políticas

## 🏗️ Estrutura do Código

### Funções Principais

- `fifo()` - Implementa política FIFO usando queue
- `aleatorio()` - Implementa política aleatória
- `lru()` - Implementa política LRU usando map para timestamps
- `otimo()` - Implementa política MIN/OPT com busca para frente

### Estruturas de Dados

- **FIFO**: `queue<int>` para ordem de entrada
- **RAND**: `vector<int>` para acesso aleatório
- **LRU**: `map<int, int>` para rastreamento de tempo de uso
- **MIN**: Busca linear na sequência futura

## 📈 Complexidade

| Política | Por Acesso | Sequência Completa (R requisições) |
|----------|-----------|-----------------------------------|
| FIFO     | O(log n)  | O(R log n)                        |
| RAND     | O(log n)  | O(R log n)                        |
| LRU      | O(n log n)| O(R × n log n)                    |
| MIN      | O(n × R)  | O(R² × n)                         |

*n = número de frames (tipicamente pequeno)*

## 📝 Exemplo de Execução

```bash
$ g++ -o exec main.cpp -std=c++11
$ ./exec < entrada.txt

1024
4
12288

1

0 1 2 3 0 1 4 0
FIFO
0
6
1
RAND
0
5
2
LRU
0
5
2
MIN
0
5
1
```

## 🔍 Resultados Esperados

**Ordem típica de desempenho (menos page faults):**
```
MIN ≤ LRU ≤ RAND ≤ FIFO
```

- **MIN** é ótima mas impraticável (requer conhecimento do futuro)
- **LRU** é a melhor política prática
- **FIFO** pode sofrer da Anomalia de Belady

## 📁 Arquivos do Projeto

```
.
├── main.cpp                  # Código principal
├── Makefile                  # Build automation
├── entrada.txt               # Exemplo de entrada (1 sequência)
├── entrada2.txt              # Exemplo com 2 sequências
├── gerar_casos.py            # Gerador unificado
├── gerar_testes.py           # Gerador original
├── gen.py                    # Gerador com argumentos
├── analisar_resultados.py    # Analisador de resultados
├── small.txt                 # Caso de teste pequeno
├── medium.txt                # Caso de teste médio
├── large.txt                 # Caso de teste grande
└── README.md                 # Este arquivo
```

## 🛠️ Requisitos

- **Compilador**: g++ com suporte a C++11 ou superior
- **Python**: 3.6+ (para scripts de geração e análise)
- **Sistema**: Linux, macOS ou Windows

## 📚 Referências

- Política FIFO: First-In, First-Out
- Política LRU: Least Recently Used
- Política MIN/OPT: Belady's optimal algorithm
- Anomalia de Belady: Fenômeno onde mais frames podem causar mais page faults em FIFO

## 👥 Autores

Trabalho desenvolvido para a disciplina de Sistemas Operacionais.

## 📄 Licença

Este projeto é de uso educacional.
