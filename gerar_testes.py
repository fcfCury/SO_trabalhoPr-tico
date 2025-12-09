#!/usr/bin/env python3
"""
Script para gerar casos de teste para o simulador de memória virtual
"""

import random
import sys

def generate_test_case(mem_fisica, mem_virtual, arch, num_paginas, num_sequencias, min_req, max_req, output_file):
    """
    Gera um caso de teste para o simulador
    
    Args:
        mem_fisica: Tamanho da memória física em bytes
        mem_virtual: Tamanho da memória virtual em bytes
        arch: Arquitetura (x86 ou x64)
        num_paginas: Número de páginas virtuais
        num_sequencias: Número de sequências de requisições
        min_req: Número mínimo de requisições por sequência
        max_req: Número máximo de requisições por sequência
        output_file: Nome do arquivo de saída
    """
    with open(output_file, 'w') as f:
        # Escrever parâmetros do sistema
        f.write(f"{mem_fisica}\n")
        f.write(f"{mem_virtual}\n")
        f.write(f"{arch}\n")
        f.write(f"{num_paginas}\n")
        f.write("\n")
        f.write(f"{num_sequencias}\n")
        
        # Gerar sequências
        for i in range(num_sequencias):
            f.write("\n")
            num_req = random.randint(min_req, max_req)
            f.write(f"{num_req}\n")
            
            # Gerar requisições de páginas
            requisicoes = [random.randint(0, num_paginas - 1) for _ in range(num_req)]
            f.write(" ".join(map(str, requisicoes)))
            f.write("\n")
    
    print(f"Caso de teste gerado: {output_file}")
    print(f"  Memória física: {mem_fisica} bytes")
    print(f"  Memória virtual: {mem_virtual} bytes")
    print(f"  Arquitetura: {arch}")
    print(f"  Páginas: {num_paginas}")
    print(f"  Sequências: {num_sequencias}")
    print(f"  Requisições por sequência: {min_req}-{max_req}")

def generate_small_test():
    """Gera um caso de teste pequeno"""
    generate_test_case(
        mem_fisica=4096,
        mem_virtual=16384,
        arch="x86",
        num_paginas=16,
        num_sequencias=2,
        min_req=5,
        max_req=10,
        output_file="teste_pequeno.txt"
    )

def generate_medium_test():
    """Gera um caso de teste médio"""
    generate_test_case(
        mem_fisica=8192,
        mem_virtual=32768,
        arch="x86",
        num_paginas=32,
        num_sequencias=5,
        min_req=20,
        max_req=50,
        output_file="teste_medio.txt"
    )

def generate_large_test():
    """Gera um caso de teste grande"""
    generate_test_case(
        mem_fisica=16384,
        mem_virtual=65536,
        arch="x64",
        num_paginas=64,
        num_sequencias=10,
        min_req=100,
        max_req=500,
        output_file="teste_grande.txt"
    )

def generate_pathological_test():
    """Gera um caso de teste patológico (pior caso para FIFO)"""
    with open("teste_patologico.txt", 'w') as f:
        mem_fisica = 4096
        mem_virtual = 16384
        num_paginas = 16
        
        f.write(f"{mem_fisica}\n")
        f.write(f"{mem_virtual}\n")
        f.write("x86\n")
        f.write(f"{num_paginas}\n")
        f.write("\n")
        f.write("1\n")
        f.write("\n")
        
        # Sequência que causa máximo de page faults em FIFO
        # Padrão: 0,1,2,3,4,0,1,2,3,4,... (mais frames que memória)
        num_frames = mem_fisica // (mem_virtual // num_paginas)
        requisicoes = []
        for i in range(50):
            requisicoes.append(i % (num_frames + 1))
        
        f.write(f"{len(requisicoes)}\n")
        f.write(" ".join(map(str, requisicoes)))
        f.write("\n")
    
    print("Caso de teste patológico gerado: teste_patologico.txt")

def generate_locality_test():
    """Gera um caso de teste com localidade de referência"""
    with open("teste_localidade.txt", 'w') as f:
        mem_fisica = 4096
        mem_virtual = 16384
        num_paginas = 16
        
        f.write(f"{mem_fisica}\n")
        f.write(f"{mem_virtual}\n")
        f.write("x86\n")
        f.write(f"{num_paginas}\n")
        f.write("\n")
        f.write("1\n")
        f.write("\n")
        
        # Sequência com alta localidade (bom para LRU)
        requisicoes = []
        # Trabalha principalmente com páginas 0,1,2
        for _ in range(30):
            requisicoes.extend([0, 1, 2, random.randint(0, 2)])
        # Ocasionalmente acessa outras páginas
        for _ in range(10):
            requisicoes.append(random.randint(3, num_paginas - 1))
        
        random.shuffle(requisicoes)
        
        f.write(f"{len(requisicoes)}\n")
        f.write(" ".join(map(str, requisicoes)))
        f.write("\n")
    
    print("Caso de teste com localidade gerado: teste_localidade.txt")

if __name__ == "__main__":
    random.seed(42)  # Para resultados reproduzíveis
    
    print("Gerador de Casos de Teste - Simulador de Memória Virtual\n")
    print("=" * 60)
    
    generate_small_test()
    print()
    generate_medium_test()
    print()
    generate_large_test()
    print()
    generate_pathological_test()
    print()
    generate_locality_test()
    
    print("\n" + "=" * 60)
    print("Todos os casos de teste foram gerados com sucesso!")
    print("\nArquivos criados:")
    print("  - teste_pequeno.txt")
    print("  - teste_medio.txt")
    print("  - teste_grande.txt")
    print("  - teste_patologico.txt")
    print("  - teste_localidade.txt")
