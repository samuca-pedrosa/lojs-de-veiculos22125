import tkinter as tk
from tkinter import ttk, messagebox
import interface.interface as interface
from PIL import Image, ImageTk
import pandas as pd
import graficos.grafico as grafico
from estoque import estoque
import graficos.grafico_matplotlib as gplt
from classess.veiculo import Veiculo



class LojaVeiculos:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Loja de Veículos")
        self.root.geometry("1000x700")
        self.root.iconbitmap("img/police_car_18551.ico")
        self.root.protocol("WM_DELETE_WINDOW", self.sair)
        
        # Carrega o estoque inicial
        interface.carregar_estoque_inicial()
        
        # Leitura da planilha
        self.tabela = pd.read_csv("planilha_venda_carros.csv")
        
        self.criar_interface()
        
    def criar_interface(self):
        # --- Menu principal ---
        menu_con = tk.Menu(self.root)
        self.root.config(menu=menu_con)
        
        # Menus
        menu_v = tk.Menu(menu_con, tearoff=0)
        menu_a2 = tk.Menu(menu_con, tearoff=0)
        menu_b = tk.Menu(menu_con, tearoff=0)
        menu_c = tk.Menu(menu_con, tearoff=0)
        menu_d = tk.Menu(menu_con, tearoff=0)
        menu_e = tk.Menu(menu_con, tearoff=0)
        menu_f = tk.Menu(menu_con, tearoff=0)
        
        # Comandos do menu
        menu_con.add_cascade(label="Cadastrar", menu=menu_v)
        menu_v.add_command(label="Cadastrar Veículo", command=self.mostrar_cadastro)
        
        menu_con.add_cascade(label="Vendas", menu=menu_f)
        menu_f.add_command(label="Registrar Venda", command=self.mostrar_tela_vendas)
        
        menu_con.add_cascade(label="Consultar", menu=menu_a2)
        menu_a2.add_command(label="Consultar Veículo", command=self.mostrar_consulta)
        
        menu_con.add_cascade(label="Atualizar", menu=menu_b)
        menu_b.add_command(label="Atualizar Veículo", command=self.mostrar_atualizacao)
        
        menu_con.add_cascade(label="Deletar", menu=menu_c)
        menu_c.add_command(label="Deletar Veículo", command=self.mostrar_delecao)
        
        menu_con.add_cascade(label="Gráficos", menu=menu_e)
        menu_e.add_command(label="📊 Análise de Vendas", command=self.mostrar_graficos_interativos)
        
        menu_con.add_cascade(label="Sair", menu=menu_d)
        menu_d.add_command(label="Sair", command=self.sair)
        
        # --- Frame principal (container para tudo) ---
        self.frame_principal = tk.Frame(self.root)
        self.frame_principal.pack(fill="both", expand=True, padx=10, pady=10)
        
        # --- Frame para conteúdo dinâmico ---
        self.frame_conteudo = tk.Frame(self.frame_principal)
        self.frame_conteudo.pack(fill="both", expand=True)
        
        # --- Label de imagem para gráficos (inicialmente no centro) ---
        self.label_imagem = tk.Label(self.frame_conteudo)
        self.label_imagem.place(relx=0.5, rely=0.5, anchor='center')
        
        # Mensagem inicial
        self.mostrar_tela_inicial()
    
    def limpar_conteudo(self):
        """Remove todos os widgets do frame de conteúdo"""
        for widget in self.frame_conteudo.winfo_children():
            widget.destroy()
    
    def voltar_inicio(self):
        """Retorna para a tela inicial"""
        self.mostrar_tela_inicial()

    def mostrar_tela_inicial(self):
        """Mostra a tela inicial com informações básicas"""
        self.limpar_conteudo()
        
        # Frame central para a mensagem inicial
        frame_inicial = tk.Frame(self.frame_conteudo)
        frame_inicial.place(relx=0.5, rely=0.5, anchor='center')
        
        # Título
        titulo = tk.Label(frame_inicial, text="🚗 LOJA DE VEÍCULOS 🚗", 
                         font=("Arial", 24, "bold"), fg="blue")
        titulo.pack(pady=20)
        
        # Informações
        info_text = f"""
        Bem-vindo ao Sistema de Gerenciamento de Veículos!
        
         Veículos no estoque: {len(estoque)}
        
        Use o menu superior para:
        • Cadastrar novos veículos
        • Consultar veículos existentes  
        • Atualizar informações
        • Deletar veículos
        • Visualizar gráficos
        """
        
        info_label = tk.Label(frame_inicial, text=info_text, 
                             font=("Arial", 12), justify="left")
        info_label.pack(pady=10)
        
        # Botão para atualizar contagem
        btn_atualizar = tk.Button(frame_inicial, text=" Atualizar Informações", 
                                 command=self.mostrar_tela_inicial,
                                 font=("Arial", 10), bg="#e1e1e1")
        btn_atualizar.pack(pady=10)
    
    def mostrar_cadastro(self):
        """Mostra o formulário de cadastro dentro da janela principal"""
        self.limpar_conteudo()
        interface.criar_tela_cadastro(self.frame_conteudo, self.voltar_inicio)
    
    def mostrar_consulta(self):
        """Mostra a consulta de veículos dentro da janela principal"""
        self.limpar_conteudo()
        interface.criar_tela_consulta(self.frame_conteudo, self.voltar_inicio)
    
    def mostrar_atualizacao(self):
        """Mostra a tela de atualização dentro da janela principal"""
        self.limpar_conteudo()
        interface.criar_tela_atualizacao(self.frame_conteudo, self.voltar_inicio)
    
    def mostrar_delecao(self):
        """Mostra a tela de deleção dentro da janela principal"""
        self.limpar_conteudo()
        interface.criar_tela_delecao(self.frame_conteudo, self.voltar_inicio)
        
    def mostrar_tela_vendas(self):
        self.limpar_conteudo()

        frame_vendas = tk.Frame(self.frame_conteudo)
        frame_vendas.pack(fill="both", expand=True, padx=20, pady=20)

        # Label e Combobox para escolher veículo
        tk.Label(frame_vendas, text="Selecione o Veículo:", font=("Arial", 12)).pack(pady=5)
        carros = [v.modelo for v in estoque]  # supondo que estoque seja uma lista de dicts com campo 'modelo'
        combo_carro = ttk.Combobox(frame_vendas, values=carros, state="readonly")
        combo_carro.pack(pady=5)

        # Label e Combobox para forma de pagamento
        tk.Label(frame_vendas, text="Selecione a Forma de Pagamento:", font=("Arial", 12)).pack(pady=5)
        formas_pagamento = ['À Vista', 'Cartão', 'Financiado']
        combo_pagamento = ttk.Combobox(frame_vendas, values=formas_pagamento, state="readonly")
        combo_pagamento.pack(pady=5)

        # Botão para registrar venda
        def registrar_venda():
            carro_selecionado = combo_carro.get()
            pagamento_selecionado = combo_pagamento.get()
            if not carro_selecionado or not pagamento_selecionado:
                messagebox.showwarning("Atenção", "Selecione veículo e forma de pagamento!")
                return

            # Salvar venda na planilha CSV
            import datetime
            df = pd.read_csv("planilha_venda_carros.csv")
            nova_venda = {
                'Carro': carro_selecionado,
                'Forma_Pagamento': pagamento_selecionado,
                'Preco': self.obter_preco_veiculo(carro_selecionado),  # crie esse método para pegar preço do estoque
                'Data_Venda': datetime.date.today().isoformat()
            }
            df = pd.concat([df, pd.DataFrame([nova_venda])], ignore_index=True)
            df.to_csv("planilha_venda_carros.csv", index=False)
            messagebox.showinfo("Sucesso", "Venda registrada com sucesso!")

            # Exibir gráfico atualizado
            self.mostrar_graficos_interativos()

        btn_registrar = tk.Button(frame_vendas, text="Registrar Venda", command=registrar_venda)
        btn_registrar.pack(pady=15)

        # Botão para voltar
        btn_voltar = tk.Button(frame_vendas, text="Voltar", command=self.voltar_inicio)
        btn_voltar.pack(pady=5)

    def obter_preco_veiculo(self, modelo):
        # Aqui você recupera o preço do veículo do estoque pelo modelo
        for v in estoque:
            if v.modelo == modelo:
                return v.preco
        return 0  # padrão se não encontrar

    def mostrar_graficos_interativos(self):
        """Mostra a tela de gráficos diretamente na janela"""
        self.limpar_conteudo()

        frame_graficos = tk.Frame(self.frame_conteudo)
        frame_graficos.pack(fill="both", expand=True)

        # Botões para escolher o gráfico
        frame_botoes = tk.Frame(frame_graficos)
        frame_botoes.pack(pady=10)

        btn1 = tk.Button(frame_botoes, text=" Vendas por Carro", command=lambda: gplt.grafico_carros_tkinter(frame_plot))
        btn1.pack(side="left", padx=10)

        btn2 = tk.Button(frame_botoes, text=" Por Forma de Pagamento", command=lambda: gplt.grafico_pagamento_tkinter(frame_plot))
        btn2.pack(side="left", padx=10)

        # Área onde o gráfico será inserido
        frame_plot = tk.Frame(frame_graficos)
        frame_plot.pack(fill="both", expand=True, padx=20, pady=20)

    def gerar_grafico_carro(self):
        """Gera e exibe o gráfico de carros dentro da janela"""
        self.limpar_conteudo()
        try:
            caminho_imagem = grafico.gerar_imagem_grafico_carros()
            imagem = Image.open(caminho_imagem)

            # Redimensiona para caber na janela
            imagem = imagem.resize((800, 500), Image.LANCZOS)
            imagem_tk = ImageTk.PhotoImage(imagem)

            frame_grafico = tk.Frame(self.frame_conteudo)
            frame_grafico.pack(fill="both", expand=True, padx=20, pady=20)

            # Título
            tk.Label(frame_grafico, text=" Gráfico de Carros", 
                    font=("Arial", 18, "bold")).pack(pady=10)

            # Imagem
            label_imagem = tk.Label(frame_grafico, image=imagem_tk)
            label_imagem.image = imagem_tk  # Importante manter referência!
            label_imagem.pack()

            # Botão voltar
            btn_voltar = tk.Button(frame_grafico, text=" Voltar ao Início", 
                                command=self.voltar_inicio,
                                font=("Arial", 12), bg="#4CAF50", fg="white")
            btn_voltar.pack(pady=20)

        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao gerar gráfico: {str(e)}")
            self.voltar_inicio()

    def gerar_grafico_pagamento(self):
        """Gera e exibe o gráfico de pagamentos"""
        self.limpar_conteudo()
        try:
            caminho_imagem = grafico.grafico_de_pagamente()
            imagem = Image.open(caminho_imagem)
            
            # Redimensiona a imagem se necessário
            imagem = imagem.resize((700, 500), Image.LANCZOS)
            imagem_tk = ImageTk.PhotoImage(imagem)
            
            # Frame para o gráfico
            frame_grafico = tk.Frame(self.frame_conteudo)
            frame_grafico.pack(fill="both", expand=True, padx=20, pady=20)
            
            # Título
            titulo = tk.Label(frame_grafico, text=" Gráfico de Pagamentos", 
                             font=("Arial", 16, "bold"))
            titulo.pack(pady=10)
            
            # Imagem
            label_img = tk.Label(frame_grafico, image=imagem_tk)
            label_img.image = imagem_tk  # Mantém referência
            label_img.pack()
            
            # Botão voltar
            btn_voltar = tk.Button(frame_grafico, text=" Voltar ao Início", 
                                  command=self.voltar_inicio,
                                  font=("Arial", 10), bg="#4CAF50", fg="white")
            btn_voltar.pack(pady=10)
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao gerar gráfico: {str(e)}")
            self.voltar_inicio()
    
    def sair(self):
        """Função para sair do programa"""
        resposta = messagebox.askyesno("Sair", "Tem certeza que deseja sair?", 
                                      icon=messagebox.WARNING)
        if resposta:
            self.root.destroy()
    
    def executar(self):
        """Inicia o loop principal da aplicação"""
        self.root.mainloop()

# --- Execução do programa ---
if __name__ == "__main__":
    app = LojaVeiculos()
    app.executar()