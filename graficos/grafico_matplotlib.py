# grafico_matplotlib.py
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk

def carregar_dados():
    try:
        tabela = pd.read_csv("planilha_venda_carros.csv")
    except FileNotFoundError:
        dados_exemplo = {
            'Carro': ['Honda Civic', 'Toyota Corolla', 'Volkswagen Gol', 'Chevrolet Onix', 'Fiat Argo', 'Honda Civic', 'Toyota Corolla'],
            'Forma_Pagamento': ['À Vista', 'Cartão', 'Financiado', 'À Vista', 'Cartão', 'Financiado', 'À Vista'],
            'Preco': [85000, 78000, 45000, 52000, 48000, 85000, 78000],
            'Data_Venda': ['2024-01-15', '2024-01-20', '2024-01-22', '2024-01-25', '2024-01-28', '2024-02-01', '2024-02-03']
        }
        tabela = pd.DataFrame(dados_exemplo)
        tabela.to_csv("planilha_venda_carros.csv", index=False)
    return tabela

def grafico_carros_tkinter(frame):
    tabela = carregar_dados()
    contagem = tabela['Carro'].value_counts()

    fig, ax = plt.subplots(figsize=(8, 5))
    contagem.plot(kind='bar', ax=ax, color='skyblue')
    ax.set_title("📊 Quantidade de Vendas por Modelo")
    ax.set_xlabel("Modelo")
    ax.set_ylabel("Quantidade")
    plt.xticks(rotation=45)

    for widget in frame.winfo_children():
        widget.destroy()

    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack()
    toolbar = NavigationToolbar2Tk(canvas, frame)
    toolbar.update()
    toolbar.pack()

def grafico_pagamento_tkinter(frame):
    tabela = carregar_dados()
    contagem = tabela['Forma_Pagamento'].value_counts()

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(contagem.values, labels=contagem.index, autopct='%1.1f%%', startangle=140)
    ax.set_title("💳 Distribuição por Forma de Pagamento")
    ax.axis('equal')

    for widget in frame.winfo_children():
        widget.destroy()

    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack()
    toolbar = NavigationToolbar2Tk(canvas, frame)
    toolbar.update()
    toolbar.pack()
