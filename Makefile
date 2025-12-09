# Makefile para o Simulador de Memória Virtual
# Compatível com Windows (MinGW) e Linux

CXX = g++
CXXFLAGS = -std=c++11 -Wall -O2
TARGET = exec
SOURCE = main.cpp

# Detectar sistema operacional
ifeq ($(OS),Windows_NT)
    RM = del /Q
    EXEC_EXT = .exe
    SEP = \\
else
    RM = rm -f
    EXEC_EXT =
    SEP = /
endif

# Alvo padrão
all: $(TARGET)

# Compilar o executável
$(TARGET): $(SOURCE)
	$(CXX) $(CXXFLAGS) -o $(TARGET) $(SOURCE)
	@echo Compilacao concluida com sucesso!

# Executar teste com entrada.txt
test: $(TARGET)
	@echo Executando teste com entrada.txt...
	$(TARGET) < entrada.txt > saida.txt
	@echo Resultado salvo em saida.txt

# Executar teste com entrada2.txt
test2: $(TARGET)
	@echo Executando teste com entrada2.txt...
	$(TARGET) < entrada2.txt > saida2.txt
	@echo Resultado salvo em saida2.txt

# Gerar casos de teste
generate:
	python gerar_testes.py

# Executar todos os testes gerados
test-all: $(TARGET) generate
	@echo Executando teste pequeno...
	$(TARGET) < teste_pequeno.txt > resultado_pequeno.txt
	@echo Executando teste medio...
	$(TARGET) < teste_medio.txt > resultado_medio.txt
	@echo Executando teste grande...
	$(TARGET) < teste_grande.txt > resultado_grande.txt
	@echo Executando teste patologico...
	$(TARGET) < teste_patologico.txt > resultado_patologico.txt
	@echo Executando teste localidade...
	$(TARGET) < teste_localidade.txt > resultado_localidade.txt
	@echo Todos os testes executados!

# Limpar arquivos compilados e resultados
clean:
	$(RM) $(TARGET)$(EXEC_EXT) *.txt 2>nul || true
	@echo Arquivos de saida removidos

# Limpar apenas resultados
clean-results:
	$(RM) saida*.txt resultado_*.txt 2>nul || true
	@echo Resultados removidos

# Verificar se há erros de compilação
check: $(SOURCE)
	$(CXX) $(CXXFLAGS) -fsyntax-only $(SOURCE)
	@echo Verificacao de sintaxe concluida

# Compilar com símbolos de debug
debug: CXXFLAGS += -g -DDEBUG
debug: $(TARGET)
	@echo Compilado com informacoes de debug

# Mostrar ajuda
help:
	@echo Alvos disponiveis:
	@echo   make          - Compila o simulador
	@echo   make test     - Executa teste com entrada.txt
	@echo   make test2    - Executa teste com entrada2.txt
	@echo   make generate - Gera casos de teste
	@echo   make test-all - Executa todos os testes
	@echo   make clean    - Remove executavel e resultados
	@echo   make debug    - Compila com debug
	@echo   make help     - Mostra esta ajuda

.PHONY: all test test2 generate test-all clean clean-results check debug help
