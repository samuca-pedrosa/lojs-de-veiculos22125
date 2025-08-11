''''import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import tkinter as tk
from tkinter import ttk
import webbrowser
import tempfile
import os

class GraficosInterativos:
    def __init__(self):
        self.carregar_dados()
    
    def carregar_dados(self):
        """Carrega e atualiza os dados do CSV"""
        try:
            self.tabela = pd.read_csv("planilha_venda_carros.csv")
            print(f"Dados carregados: {len(self.tabela)} registros")
        except FileNotFoundError:
            print("Arquivo CSV não encontrado. Criando dados de exemplo...")
            self.criar_dados_exemplo()
    
    def criar_dados_exemplo(self):
        """Cria dados de exemplo caso o CSV não exista"""
        dados_exemplo = {
            'Carro': ['Honda Civic', 'Toyota Corolla', 'Volkswagen Gol', 'Chevrolet Onix', 'Fiat Argo', 'Honda Civic', 'Toyota Corolla'],
            'Forma_Pagamento': ['À Vista', 'Cartão', 'Financiado', 'À Vista', 'Cartão', 'Financiado', 'À Vista'],
            'Preco': [85000, 78000, 45000, 52000, 48000, 85000, 78000],
            'Data_Venda': ['2024-01-15', '2024-01-20', '2024-01-22', '2024-01-25', '2024-01-28', '2024-02-01', '2024-02-03']
        }
        self.tabela = pd.DataFrame(dados_exemplo)
        self.tabela.to_csv("planilha_venda_carros.csv", index=False)
    
    def criar_grafico_carros(self):
        """Cria gráfico interativo de distribuição por carro"""
        # Atualiza os dados
        self.carregar_dados()
        
        fig = px.histogram(
            self.tabela,
            x="Carro",
            color="Forma_Pagamento",
            title="📊 Distribuição de Formas de Pagamento por Carro",
            labels={
                'Carro': 'Modelo do Carro',
                'count': 'Quantidade de Vendas',
                'Forma_Pagamento': 'Forma de Pagamento'
            },
            color_discrete_map={
                'À Vista': '#2E8B57',      # Verde
                'Cartão': '#4169E1',       # Azul
                'Financiado': '#FF6347'    # Vermelho
            }
        )
        
        fig.update_layout(
            bargap=0.2,
            font=dict(size=12),
            title_font_size=16,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            ),
            hovermode='x unified'
        )
        
        # Adiciona informações no hover
        fig.update_traces(
            hovertemplate="<b>%{x}</b><br>" +
                         "Forma: %{legendgroup}<br>" +
                         "Vendas: %{y}<br>" +
                         "<extra></extra>"
        )
        
        return fig
    
    def criar_grafico_pagamento(self):
        """Cria gráfico interativo de formas de pagamento"""
        # Atualiza os dados
        self.carregar_dados()
        
        # Conta as formas de pagamento
        contagem_pagamento = self.tabela['Forma_Pagamento'].value_counts().reset_index()
        contagem_pagamento.columns = ['Forma_Pagamento', 'Quantidade']
        
        # Calcula percentuais
        contagem_pagamento['Percentual'] = (contagem_pagamento['Quantidade'] / contagem_pagamento['Quantidade'].sum() * 100).round(1)
        
        # Cria gráfico de pizza interativo
        fig = px.pie(
            contagem_pagamento,
            values='Quantidade',
            names='Forma_Pagamento',
            title="💳 Distribuição de Vendas por Forma de Pagamento",
            color_discrete_map={
                'À Vista': '#2E8B57',      # Verde
                'Cartão': '#4169E1',       # Azul
                'Financiado': '#FF6347'    # Vermelho
            }
        )
        
        fig.update_traces(
            textposition='inside',
            textinfo='percent+label',
            hovertemplate="<b>%{label}</b><br>" +
                         "Vendas: %{value}<br>" +
                         "Percentual: %{percent}<br>" +
                         "<extra></extra>"
        )
        
        fig.update_layout(
            font=dict(size=12),
            title_font_size=16,
            showlegend=True,
            legend=dict(
                orientation="v",
                yanchor="middle",
                y=0.5,
                xanchor="left",
                x=1.01
            )
        )
        
        return fig
    
    def criar_dashboard_completo(self):
        """Cria um dashboard com ambos os gráficos"""
        # Atualiza os dados
        self.carregar_dados()
        
        # Cria subplots
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=("📊 Vendas por Carro e Forma de Pagamento", "💳 Distribuição por Forma de Pagamento"),
            specs=[[{"type": "xy"}], [{"type": "domain"}]],
            vertical_spacing=0.15
        )
        
        # Gráfico 1: Histograma por carro
        cores_pagamento = {'À Vista': '#2E8B57', 'Cartão': '#4169E1', 'Financiado': '#FF6347'}
        
        for forma in self.tabela['Forma_Pagamento'].unique():
            dados_forma = self.tabela[self.tabela['Forma_Pagamento'] == forma]
            contagem_carros = dados_forma['Carro'].value_counts()
            
            fig.add_trace(
                go.Bar(
                    x=contagem_carros.index,
                    y=contagem_carros.values,
                    name=forma,
                    marker_color=cores_pagamento.get(forma, '#666666'),
                    hovertemplate="<b>%{x}</b><br>Forma: " + forma + "<br>Vendas: %{y}<extra></extra>"
                ),
                row=1, col=1
            )
        
        # Gráfico 2: Gráfico de pizza
        contagem_pagamento = self.tabela['Forma_Pagamento'].value_counts()
        
        fig.add_trace(
            go.Pie(
                labels=contagem_pagamento.index,
                values=contagem_pagamento.values,
                name="Formas de Pagamento",
                marker_colors=[cores_pagamento.get(forma, '#666666') for forma in contagem_pagamento.index],
                hovertemplate="<b>%{label}</b><br>Vendas: %{value}<br>Percentual: %{percent}<extra></extra>",
                textinfo='percent+label',
                showlegend=False
            ),
            row=2, col=1
        )
        
        fig.update_layout(
            height=800,
            title_text="🚗 Dashboard de Vendas de Veículos",
            title_font_size=20,
            font=dict(size=11),
            bargap=0.2
        )
        
        return fig

# Instância global dos gráficos
graficos = GraficosInterativos()

def mostrar_grafico_em_browser(fig, titulo="Gráfico"):
    """Mostra o gráfico em uma nova aba do browser"""
    # Cria arquivo temporário
    with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False) as f:
        fig.write_html(f.name, include_plotlyjs='cdn')
        webbrowser.open(f'file://{f.name}')
        # Agenda limpeza do arquivo temporário após 30 segundos
        tk.Tk().after(30000, lambda: os.unlink(f.name) if os.path.exists(f.name) else None)

def criar_widget_grafico_tkinter(parent_frame, callback_voltar):
    """Cria interface para seleção de gráficos"""
    frame_graficos = tk.Frame(parent_frame)
    frame_graficos.pack(fill="both", expand=True, padx=20, pady=20)
    
    # Título
    titulo = tk.Label(frame_graficos, text="📊 ANÁLISE DE VENDAS", 
                     font=("Arial", 18, "bold"), fg="purple")
    titulo.pack(pady=20)
    
    # Informações dos dados
    graficos.carregar_dados()
    total_vendas = len(graficos.tabela)
    carros_unicos = graficos.tabela['Carro'].nunique()
    
    info_text = f"""
    📈 Total de Vendas: {total_vendas}
    🚗 Modelos Diferentes: {carros_unicos}
    💰 Formas de Pagamento: {graficos.tabela['Forma_Pagamento'].nunique()}
    """
    
    info_label = tk.Label(frame_graficos, text=info_text, 
                         font=("Arial", 12), bg="#f0f0f0", relief="ridge")
    info_label.pack(pady=15)
    
    # Frame para botões
    frame_botoes = tk.Frame(frame_graficos)
    frame_botoes.pack(pady=30)
    
    def mostrar_grafico_carros():
        fig = graficos.criar_grafico_carros()
        mostrar_grafico_em_browser(fig, "Gráfico de Carros")
    
    def mostrar_grafico_pagamento():
        fig = graficos.criar_grafico_pagamento()
        mostrar_grafico_em_browser(fig, "Gráfico de Pagamentos")
    
    def mostrar_dashboard():
        fig = graficos.criar_dashboard_completo()
        mostrar_grafico_em_browser(fig, "Dashboard Completo")
    
    # Botões dos gráficos
    btn_carros = tk.Button(frame_botoes, text="📊 GRÁFICO POR CARROS", 
                          command=mostrar_grafico_carros,
                          font=("Arial", 12, "bold"), bg="#4CAF50", fg="white",
                          width=20, height=2)
    btn_carros.pack(pady=10)
    
    btn_pagamento = tk.Button(frame_botoes, text="💳 GRÁFICO DE PAGAMENTOS", 
                             command=mostrar_grafico_pagamento,
                             font=("Arial", 12, "bold"), bg="#2196F3", fg="white",
                             width=20, height=2)
    btn_pagamento.pack(pady=10)
    
    btn_dashboard = tk.Button(frame_botoes, text="📈 DASHBOARD COMPLETO", 
                             command=mostrar_dashboard,
                             font=("Arial", 12, "bold"), bg="#FF9800", fg="white",
                             width=20, height=2)
    btn_dashboard.pack(pady=10)
    
    # Botão atualizar dados
    def atualizar_dados():
        graficos.carregar_dados()
        # Atualiza as informações
        total_vendas = len(graficos.tabela)
        carros_unicos = graficos.tabela['Carro'].nunique()
        novo_info = f"""
    📈 Total de Vendas: {total_vendas}
    🚗 Modelos Diferentes: {carros_unicos}
    💰 Formas de Pagamento: {graficos.tabela['Forma_Pagamento'].nunique()}
        """
        info_label.config(text=novo_info)
    
    btn_atualizar = tk.Button(frame_botoes, text="🔄 ATUALIZAR DADOS", 
                             command=atualizar_dados,
                             font=("Arial", 10), bg="#607D8B", fg="white",
                             width=20)
    btn_atualizar.pack(pady=15)
    
    # Botão voltar
    btn_voltar = tk.Button(frame_botoes, text="🏠 VOLTAR AO INÍCIO", 
                          command=callback_voltar,
                          font=("Arial", 12, "bold"), bg="#9E9E9E", fg="white",
                          width=20)
    btn_voltar.pack(pady=20)

# Funções para compatibilidade com o código existente
def grafico_carro():
    """Função de compatibilidade - retorna caminho para imagem temporária"""
    fig = graficos.criar_grafico_carros()
    temp_path = tempfile.mktemp(suffix='.png')
    fig.write_image(temp_path)
    return temp_path

def grafico_de_pagamente():
    """Função de compatibilidade - retorna caminho para imagem temporária"""
    fig = graficos.criar_grafico_pagamento()
    temp_path = tempfile.mktemp(suffix='.png')
    fig.write_image(temp_path)
    return temp_path

def gerar_imagem_grafico_carros():
    fig = graficos.criar_grafico_carros()
    caminho_imagem = tempfile.mktemp(suffix=".png")
    fig.write_image(caminho_imagem)
    return caminho_imagem
'''''