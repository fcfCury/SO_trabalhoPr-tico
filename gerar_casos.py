#!/usr/bin/env python3
"""
Script unificado para gerar casos de teste
Combina funcionalidades de gerar_testes.py e gen.py
"""

import random
import argparse
import sys

def gerar_sequencia(num_req, max_pag):
    """Gera sequência de requisições aleatórias"""
    return [random.randint(0, max_pag - 1) for _ in range(num_req)]

def gerar_caso_teste(mfisica, mvirtual, arch, num_pag, num_seq, min_req, max_req, arquivo):
    """Gera um caso de teste completo"""
    with open(arquivo, 'w') as f:
        f.write(f"{mfisica}\n{mvirtual}\n{arch}\n{num_pag}\n\n{num_seq}\n")
        
        for i in range(num_seq):
            f.write("\n")
            num_req = random.randint(min_req, max_req)
            f.write(f"{num_req}\n")
            seq = gerar_sequencia(num_req, num_pag)
            f.write(" ".join(map(str, seq)) + "\n")
    
    print(f"✓ {arquivo} gerado ({num_seq} sequências, {min_req}-{max_req} requisições)")

def gerar_teste_localidade(arquivo):
    """Gera teste com alta localidade temporal"""
    with open(arquivo, 'w') as f:
        f.write("4096\n16384\nx86\n16\n\n1\n\n")
        
        requisicoes = []
        # Alta localidade - trabalha principalmente com páginas 0,1,2
        for _ in range(30):
            requisicoes.extend([0, 1, 2, random.randint(0, 2)])
        # Ocasionalmente acessa outras páginas
        for _ in range(10):
            requisicoes.append(random.randint(3, 15))
        
        random.shuffle(requisicoes)
        f.write(f"{len(requisicoes)}\n")
        f.write(" ".join(map(str, requisicoes)) + "\n")
    
    print(f"✓ {arquivo} gerado (localidade temporal)")

def gerar_teste_patologico(arquivo):
    """Gera pior caso para FIFO (Anomalia de Belady)"""
    with open(arquivo, 'w') as f:
        f.write("4096\n16384\nx86\n16\n\n1\n\n")
        
        # Padrão que causa máximo de page faults em FIFO
        num_frames = 4  # 4096 / 1024
        requisicoes = []
        for i in range(50):
            requisicoes.append(i % (num_frames + 1))
        
        f.write(f"{len(requisicoes)}\n")
        f.write(" ".join(map(str, requisicoes)) + "\n")
    
    print(f"✓ {arquivo} gerado (pior caso FIFO)")

def main():
    parser = argparse.ArgumentParser(description="Gerador de casos de teste")
    parser.add_argument('--todos', action='store_true', help='Gera todos os casos predefinidos')
    parser.add_argument('--custom', action='store_true', help='Modo personalizado')
    parser.add_argument('-o', '--output', default='teste.txt', help='Arquivo de saída')
    parser.add_argument('-p', '--paginas', type=int, default=16, help='Número de páginas')
    parser.add_argument('-s', '--sequencias', type=int, default=3, help='Número de sequências')
    parser.add_argument('--min', type=int, default=10, help='Mín requisições')
    parser.add_argument('--max', type=int, default=100, help='Máx requisições')
    parser.add_argument('--mf', type=int, default=4096, help='Memória física')
    parser.add_argument('--mv', type=int, default=16384, help='Memória virtual')
    parser.add_argument('-a', '--arch', default='x86', choices=['x86', 'x64'], help='Arquitetura')
    
    args = parser.parse_args()
    
    random.seed(42)  # Reproduzível
    
    if args.todos:
        print("\n=== Gerando todos os casos de teste ===\n")
        
        # Pequeno
        gerar_caso_teste(4096, 16384, 'x86', 16, 2, 5, 10, 'teste_pequeno.txt')
        
        # Médio
        gerar_caso_teste(8192, 32768, 'x86', 32, 5, 20, 50, 'teste_medio.txt')
        
        # Grande
        gerar_caso_teste(16384, 65536, 'x64', 64, 10, 100, 500, 'teste_grande.txt')
        
        # Especiais
        gerar_teste_patologico('teste_patologico.txt')
        gerar_teste_localidade('teste_localidade.txt')
        
        print("\n✓ Todos os casos de teste gerados com sucesso!\n")
        
    elif args.custom:
        gerar_caso_teste(args.mf, args.mv, args.arch, args.paginas, 
                        args.sequencias, args.min, args.max, args.output)
    else:
        parser.print_help()
        print("\nExemplos:")
        print("  python gerar_casos.py --todos")
        print("  python gerar_casos.py --custom -o meu_teste.txt -s 5 --min 20 --max 100")

if __name__ == '__main__':
    main()
