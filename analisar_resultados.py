#!/usr/bin/env python3
"""
Script para analisar e comparar resultados das políticas de substituição
"""

import sys
import re

def parse_output_file(filename):
    """Parseia arquivo de saída e extrai estatísticas"""
    try:
        # Tentar diferentes encodings
        for encoding in ['utf-8', 'utf-16', 'latin-1', 'cp1252']:
            try:
                with open(filename, 'r', encoding=encoding) as f:
                    content = f.read()
                break
            except UnicodeDecodeError:
                continue
        else:
            print(f"Erro ao decodificar arquivo {filename}")
            return None
    except FileNotFoundError:
        print(f"Arquivo {filename} não encontrado!")
        return None
    
    lines = content.strip().split('\n')
    
    # Parâmetros do sistema
    page_size = int(lines[0])
    num_frames = int(lines[1])
    swap_size = int(lines[2])
    
    print(f"\n{'='*60}")
    print(f"Análise do arquivo: {filename}")
    print(f"{'='*60}")
    print(f"Tamanho da página: {page_size} bytes")
    print(f"Número de frames: {num_frames}")
    print(f"Tamanho do swap: {swap_size} bytes")
    print()
    
    # Processar sequências
    i = 4  # Pula linhas iniciais
    seq_num = 1
    
    while i < len(lines):
        if lines[i].strip() == '':
            i += 1
            continue
        
        # Número da sequência
        if lines[i].strip().isdigit() and int(lines[i]) == seq_num:
            print(f"\n--- Sequência {seq_num} ---")
            i += 1
            
            # Pula linha vazia
            if i < len(lines) and lines[i].strip() == '':
                i += 1
            
            # Sequência de requisições
            if i < len(lines):
                sequence = lines[i].strip()
                num_requests = len(sequence.split())
                print(f"Requisições ({num_requests}): {sequence}")
                i += 1
            
            # Resultados das políticas
            results = {}
            policies = ['FIFO', 'RAND', 'LRU', 'MIN']
            
            for policy in policies:
                if i < len(lines) and lines[i].strip() == policy:
                    i += 1
                    time = int(lines[i]) if i < len(lines) else 0
                    i += 1
                    page_faults = int(lines[i]) if i < len(lines) else 0
                    i += 1
                    swap_state = lines[i].strip() if i < len(lines) else ''
                    i += 1
                    
                    swap_pages = len(swap_state.split()) if swap_state else 0
                    
                    results[policy] = {
                        'time': time,
                        'page_faults': page_faults,
                        'swap_pages': swap_pages,
                        'swap_state': swap_state
                    }
            
            # Imprimir tabela comparativa
            print(f"\n{'Política':<10} {'Tempo (s)':<12} {'Page Faults':<15} {'Páginas no Swap':<20}")
            print('-' * 60)
            
            for policy in policies:
                if policy in results:
                    r = results[policy]
                    print(f"{policy:<10} {r['time']:<12} {r['page_faults']:<15} {r['swap_pages']:<20}")
            
            # Análise
            if results:
                min_pf = min(r['page_faults'] for r in results.values())
                max_pf = max(r['page_faults'] for r in results.values())
                
                print(f"\nAnálise:")
                print(f"  Melhor desempenho: {min_pf} page faults", end='')
                best = [p for p, r in results.items() if r['page_faults'] == min_pf]
                print(f" ({', '.join(best)})")
                
                print(f"  Pior desempenho: {max_pf} page faults", end='')
                worst = [p for p, r in results.items() if r['page_faults'] == max_pf]
                print(f" ({', '.join(worst)})")
                
                if 'MIN' in results and 'LRU' in results:
                    min_opt = results['MIN']['page_faults']
                    lru_pf = results['LRU']['page_faults']
                    diff = lru_pf - min_opt
                    pct = (diff / min_opt * 100) if min_opt > 0 else 0
                    print(f"  LRU vs MIN: +{diff} PFs (+{pct:.1f}%)")
                
                # Taxa de page fault
                pf_rate = (min_pf / num_requests) * 100
                print(f"  Taxa de page fault (melhor): {pf_rate:.1f}%")
            
            seq_num += 1
    
    print(f"\n{'='*60}\n")

def compare_multiple_files(filenames):
    """Compara resultados de múltiplos arquivos"""
    print("\n" + "="*60)
    print("COMPARAÇÃO DE MÚLTIPLOS CASOS DE TESTE")
    print("="*60)
    
    for filename in filenames:
        parse_output_file(filename)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Arquivos especificados na linha de comando
        files = sys.argv[1:]
    else:
        # Arquivos padrão
        files = [
            'saida.txt',
            'resultado_pequeno.txt',
            'resultado_medio.txt'
        ]
    
    for filename in files:
        try:
            parse_output_file(filename)
        except Exception as e:
            print(f"Erro ao processar {filename}: {e}")
    
    print("\n" + "="*60)
    print("RESUMO GERAL")
    print("="*60)
    print("""
Comportamento esperado das políticas:

1. MIN (Ótima): Sempre o melhor resultado teoricamente
   - Requer conhecimento do futuro
   - Não implementável em sistemas reais
   - Baseline para comparação

2. LRU (Least Recently Used): Melhor política prática
   - Explora localidade temporal
   - Próxima da MIN em casos com localidade
   - Complexidade moderada

3. FIFO (First-In First-Out): Simples mas limitada
   - Pode sofrer Anomalia de Belady
   - Ignora padrões de acesso
   - Fácil de implementar

4. RAND (Aleatória): Baseline aleatória
   - Resultados variam entre execuções
   - Útil para comparação
   - Sem garantias de desempenho

Ordem típica de desempenho (menos PFs):
MIN ≤ LRU ≤ RAND ≤ FIFO
    """)
