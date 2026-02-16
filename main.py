import csv
import os
import matplotlib.pyplot as plt

# 1. FUNÇÕES DE PROCESSAMENTO (BACK-END)

def ler_dataset(caminho):
    """Realiza a leitura do CSV e valida a existência do ficheiro."""
    if not os.path.exists(caminho):
        print(f"Erro: Ficheiro '{caminho}' não encontrado.")
        return []
    try:
        with open(caminho, mode='r', encoding='utf-8') as f:
            return list(csv.DictReader(f))
    except Exception as e:
        print(f"Erro ao processar dados: {e}")
        return []

def filtrar_por_criterio(lista, coluna, valor):
    """Algoritmo de filtragem universal para qualquer tema."""
    return [item for item in lista if item.get(coluna, "").lower() == valor.lower()]

def calcular_estatisticas(lista, coluna_numerica):
    """Calcula métricas e limpa strings numéricas (M1)."""
    valores = []
    for item in lista:
        try:
            # Converte texto para float, tratando vírgulas e espaços
            num = float(item[coluna_numerica].replace(',', '.').replace(' ', ''))
            valores.append(num)
        except (ValueError, KeyError, TypeError):
            continue

    if not valores:
        return {"min": 0, "max": 0, "avg": 0, "total": 0}

    return {
        "min": min(valores), 
        "max": max(valores), 
        "avg": sum(valores) / len(valores),
        "total": len(valores)
    }
# 2. FUNÇÕES DE VISUALIZAÇÃO (FRONT-END)

def gerar_dashboard(lista, coluna_agrupar, titulo):
    """Cria gráficos de barras e tarte lado a lado (M4)."""
    # Contagem de frequências
    contagem = {}
    for item in lista:
        chave = item.get(coluna_agrupar, "N/A")
        contagem[chave] = contagem.get(chave, 0) + 1

    labels = list(contagem.keys())
    quantidades = list(contagem.values())

    

    plt.figure(figsize=(12, 6))

    # Gráfico 1: Barras
    plt.subplot(1, 2, 1)
    plt.bar(labels, quantidades, color='steelblue')
    plt.title("Volume por Categoria")
    plt.xticks(rotation=45)

    # Gráfico 2: Tarte
    plt.subplot(1, 2, 2)
    plt.pie(quantidades, labels=labels, autopct='%1.1f%%', startangle=140)
    plt.title("Distribuição Percentual")

    plt.suptitle(titulo, fontsize=16)
    plt.tight_layout()
    plt.show()

# 3. (MAIN)

def main():
    FICHEIRO = "./files/carros_usados.csv"
    COLUNA_ANALISE = "Make"        # Ex: Marca, Continente, Género
    COLUNA_NUMERICA = "price"      # Ex: Preço, População, Rating
    COLUNA_GRAFICO = "fuelType"    # Ex: Combustível, Idioma, Ano
    # ---------------------------------------------------

    # 1. Carregamento
    dados = ler_dataset(FICHEIRO)
    if not dados: return

    # 2. Interação e Filtragem
    valor_filtro = input(f"Filtrar por {COLUNA_ANALISE}: ")
    dados_filtrados = filtrar_por_criterio(dados, COLUNA_ANALISE, valor_filtro)
    
    # 3. Estatísticas
    resumo = calcular_estatisticas(dados_filtrados, COLUNA_NUMERICA)
    
    # 4. Resultados (Output Humano)
    if resumo["total"] > 0:
        print(f"\n--- RESULTADOS PARA: {valor_filtro.upper()} ---")
        print(f"Registos: {resumo['total']}")
        print(f"Preço Médio: {resumo['avg']:,.2f} €")
        print(f"Limites: {resumo['min']:,.2f} € - {resumo['max']:,.2f} €")
    else:
        print(f"\nNenhum registo encontrado para '{valor_filtro}'.")

    # 5. Visualização
    print("\nA gerar dashboards globais...")
    gerar_dashboard(dados, COLUNA_GRAFICO, f"Análise Global de {COLUNA_GRAFICO}")

if __name__ == "__main__":
    main()
