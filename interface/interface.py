import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from classess.veiculo import Veiculo
from classess.carro import Carro
from classess.moto import Moto
from classess.caminhao import Caminhao
from estoque import estoque
import interface.manipulador2 as m2

# --- Função para carregar estoque inicial ---
def carregar_estoque_inicial():
    global estoque
    estoque.clear()
    veiculos_carregados = m2.carregar_veiculos()
    estoque.extend(veiculos_carregados)
    print(f"Estoque carregado com {len(estoque)} veículos.")

# --- TELA DE CADASTRO ---
def criar_tela_cadastro(parent_frame, callback_voltar):
    # Frame principal para cadastro
    frame_cadastro = tk.Frame(parent_frame)
    frame_cadastro.pack(fill="both", expand=True, padx=20, pady=20)
    
    # Título
    titulo = tk.Label(frame_cadastro, text="🚗 CADASTRAR NOVO VEÍCULO", 
                     font=("Arial", 18, "bold"), fg="green")
    titulo.pack(pady=20)
    
    # Frame para o formulário
    frame_form = tk.Frame(frame_cadastro)
    frame_form.pack(pady=20)
    
    # Variáveis
    tipo_var = tk.StringVar()
    
    # Campos do formulário
    tk.Label(frame_form, text="Tipo:", font=("Arial", 12, "bold")).grid(row=0, column=0, sticky="w", padx=5, pady=5)
    tipo_menu = ttk.Combobox(frame_form, textvariable=tipo_var, 
                            values=["Carro", "Moto", "Caminhão"], width=20)
    tipo_menu.grid(row=0, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Marca:", font=("Arial", 12, "bold")).grid(row=1, column=0, sticky="w", padx=5, pady=5)
    marca_entry = tk.Entry(frame_form, width=23)
    marca_entry.grid(row=1, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Modelo:", font=("Arial", 12, "bold")).grid(row=2, column=0, sticky="w", padx=5, pady=5)
    modelo_entry = tk.Entry(frame_form, width=23)
    modelo_entry.grid(row=2, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Ano:", font=("Arial", 12, "bold")).grid(row=3, column=0, sticky="w", padx=5, pady=5)
    ano_entry = tk.Entry(frame_form, width=23)
    ano_entry.grid(row=3, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Preço (R$):", font=("Arial", 12, "bold")).grid(row=4, column=0, sticky="w", padx=5, pady=5)
    preco_entry = tk.Entry(frame_form, width=23)
    preco_entry.grid(row=4, column=1, padx=5, pady=5)
    
    extra_label = tk.Label(frame_form, text="Info extra:", font=("Arial", 12, "bold"))
    extra_label.grid(row=5, column=0, sticky="w", padx=5, pady=5)
    extra_entry = tk.Entry(frame_form, width=23)
    extra_entry.grid(row=5, column=1, padx=5, pady=5)
    
    def atualizar_label_extra(*args):
        tipo = tipo_var.get()
        if tipo == "Carro":
            extra_label.config(text="Número de portas:")
        elif tipo == "Moto":
            extra_label.config(text="Cilindradas:")
        elif tipo == "Caminhão":
            extra_label.config(text="Carga Máxima (kg):")
    
    tipo_var.trace("w", atualizar_label_extra)
    
    def salvar():
        try:
            tipo = tipo_var.get()
            marca = marca_entry.get().strip()
            modelo = modelo_entry.get().strip()
            ano = int(ano_entry.get())
            preco = float(preco_entry.get())
            
            if not all([tipo, marca, modelo]):
                messagebox.showerror("Erro", "Preencha todos os campos obrigatórios!")
                return
            
            veiculo = None
            if tipo == "Carro":
                portas = int(extra_entry.get())
                veiculo = Carro(marca, modelo, ano, preco, portas)
            elif tipo == "Moto":
                cilindradas = int(extra_entry.get())
                veiculo = Moto(marca, modelo, ano, preco, cilindradas)
            elif tipo == "Caminhão":
                carga_max = float(extra_entry.get())
                veiculo = Caminhao(marca, modelo, ano, preco, carga_max)
            else:
                messagebox.showerror("Erro", "Selecione um tipo de veículo!")
                return
            
            estoque.append(veiculo)
            if m2.adicionar_veiculo(veiculo):
                messagebox.showinfo("Sucesso", "Veículo cadastrado com sucesso!")
                callback_voltar()
            else:
                messagebox.showerror("Erro", "Falha ao salvar veículo no arquivo.")
                
        except ValueError:
            messagebox.showerror("Erro", "Verifique os valores numéricos inseridos!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro inesperado: {str(e)}")
    
    # Botões
    frame_botoes = tk.Frame(frame_cadastro)
    frame_botoes.pack(pady=20)
    
    btn_salvar = tk.Button(frame_botoes, text="💾 SALVAR", command=salvar,
                          font=("Arial", 12, "bold"), bg="#4CAF50", fg="white",
                          width=12)
    btn_salvar.pack(side="left", padx=10)
    
    btn_voltar = tk.Button(frame_botoes, text="🏠 VOLTAR", command=callback_voltar,
                          font=("Arial", 12, "bold"), bg="#f44336", fg="white",
                          width=12)
    btn_voltar.pack(side="left", padx=10)

# --- TELA DE CONSULTA ---
def criar_tela_consulta(parent_frame, callback_voltar):
    frame_consulta = tk.Frame(parent_frame)
    frame_consulta.pack(fill="both", expand=True, padx=20, pady=20)
    
    # Título
    titulo = tk.Label(frame_consulta, text="🔍 CONSULTAR VEÍCULOS", 
                     font=("Arial", 18, "bold"), fg="blue")
    titulo.pack(pady=20)
    
    if not estoque:
        msg = tk.Label(frame_consulta, text="📭 Não há veículos cadastrados no estoque.",
                      font=("Arial", 14), fg="orange")
        msg.pack(pady=50)
    else:
        # Frame para a lista
        frame_lista = tk.Frame(frame_consulta)
        frame_lista.pack(fill="both", expand=True, pady=20)
        
        # Scrollbar e Text widget
        scrollbar = tk.Scrollbar(frame_lista)
        scrollbar.pack(side="right", fill="y")
        
        text_display = tk.Text(frame_lista, wrap="word", yscrollcommand=scrollbar.set,
                              font=("Courier", 10), height=20)
        text_display.pack(fill="both", expand=True)
        scrollbar.config(command=text_display.yview)
        
        # Preenchendo com os veículos
        for i, v in enumerate(estoque, 1):
            text_display.insert(tk.END, f"{i:2d}. {v.exibir_info()}\n\n")
        
        text_display.config(state="disabled")
    
    # Botão voltar
    btn_voltar = tk.Button(frame_consulta, text="🏠 VOLTAR", command=callback_voltar,
                          font=("Arial", 12, "bold"), bg="#2196F3", fg="white",
                          width=12)
    btn_voltar.pack(pady=20)

# --- TELA DE ATUALIZAÇÃO ---
def criar_tela_atualizacao(parent_frame, callback_voltar):
    frame_update = tk.Frame(parent_frame)
    frame_update.pack(fill="both", expand=True, padx=20, pady=20)
    
    # Título
    titulo = tk.Label(frame_update, text="✏️ ATUALIZAR VEÍCULO", 
                     font=("Arial", 18, "bold"), fg="orange")
    titulo.pack(pady=20)
    
    if not estoque:
        msg = tk.Label(frame_update, text="📭 Estoque vazio. Não há veículos para atualizar.",
                      font=("Arial", 14), fg="red")
        msg.pack(pady=50)
        btn_voltar = tk.Button(frame_update, text="🏠 VOLTAR", command=callback_voltar,
                              font=("Arial", 12, "bold"), bg="#FF9800", fg="white")
        btn_voltar.pack(pady=20)
        return
    
    # Lista de veículos para seleção
    frame_lista = tk.Frame(frame_update)
    frame_lista.pack(fill="both", expand=True, pady=10)
    
    tk.Label(frame_lista, text="Selecione o veículo para atualizar:", 
             font=("Arial", 12, "bold")).pack(pady=5)
    
    # Listbox com scrollbar
    frame_listbox = tk.Frame(frame_lista)
    frame_listbox.pack(fill="both", expand=True)
    
    scrollbar = tk.Scrollbar(frame_listbox)
    scrollbar.pack(side="right", fill="y")
    
    listbox = tk.Listbox(frame_listbox, yscrollcommand=scrollbar.set, height=10)
    listbox.pack(fill="both", expand=True)
    scrollbar.config(command=listbox.yview)
    
    # Preenchendo listbox
    for i, v in enumerate(estoque):
        listbox.insert(tk.END, f"{i+1}. {v.exibir_info()}")
    
    def atualizar_selecionado():
        try:
            indice = listbox.curselection()[0]
            veiculo_original = estoque[indice]
            
            # Criar janela de edição inline
            criar_formulario_edicao(frame_update, veiculo_original, indice, callback_voltar)
            
        except IndexError:
            messagebox.showerror("Erro", "Selecione um veículo da lista!")
    
    # Botões
    frame_botoes = tk.Frame(frame_update)
    frame_botoes.pack(pady=20)
    
    btn_atualizar = tk.Button(frame_botoes, text="✏️ ATUALIZAR SELECIONADO", 
                             command=atualizar_selecionado,
                             font=("Arial", 12, "bold"), bg="#FF9800", fg="white")
    btn_atualizar.pack(side="left", padx=10)
    
    btn_voltar = tk.Button(frame_botoes, text="🏠 VOLTAR", command=callback_voltar,
                          font=("Arial", 12, "bold"), bg="#607D8B", fg="white")
    btn_voltar.pack(side="left", padx=10)

def criar_formulario_edicao(parent_frame, veiculo_original, indice, callback_voltar):
    # Limpar frame e criar formulário de edição
    for widget in parent_frame.winfo_children():
        widget.destroy()
    
    # Título
    titulo = tk.Label(parent_frame, text="✏️ EDITANDO VEÍCULO", 
                     font=("Arial", 18, "bold"), fg="orange")
    titulo.pack(pady=20)
    
    # Informações do veículo atual
    info_atual = tk.Label(parent_frame, text=f"Veículo atual: {veiculo_original.exibir_info()}",
                         font=("Arial", 10), fg="gray", wraplength=600)
    info_atual.pack(pady=10)
    
    # Formulário
    frame_form = tk.Frame(parent_frame)
    frame_form.pack(pady=20)
    
    tipo = type(veiculo_original).__name__
    
    # Campos
    tk.Label(frame_form, text="Marca:", font=("Arial", 12, "bold")).grid(row=0, column=0, sticky="w", padx=5, pady=5)
    marca_entry = tk.Entry(frame_form, width=23)
    marca_entry.insert(0, veiculo_original.marca)
    marca_entry.grid(row=0, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Modelo:", font=("Arial", 12, "bold")).grid(row=1, column=0, sticky="w", padx=5, pady=5)
    modelo_entry = tk.Entry(frame_form, width=23)
    modelo_entry.insert(0, veiculo_original.modelo)
    modelo_entry.grid(row=1, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Ano:", font=("Arial", 12, "bold")).grid(row=2, column=0, sticky="w", padx=5, pady=5)
    ano_entry = tk.Entry(frame_form, width=23)
    ano_entry.insert(0, str(veiculo_original.ano))
    ano_entry.grid(row=2, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Preço (R$):", font=("Arial", 12, "bold")).grid(row=3, column=0, sticky="w", padx=5, pady=5)
    preco_entry = tk.Entry(frame_form, width=23)
    preco_entry.insert(0, str(veiculo_original.preco))
    preco_entry.grid(row=3, column=1, padx=5, pady=5)
    
    # Campo específico baseado no tipo
    extra_label_text = ""
    extra_value = ""
    
    if tipo == "Carro":
        extra_label_text = "Número de portas:"
        extra_value = str(veiculo_original.portas)
    elif tipo == "Moto":
        extra_label_text = "Cilindradas:"
        extra_value = str(veiculo_original.cilindradas)
    elif tipo == "Caminhao":
        extra_label_text = "Carga Máxima (kg):"
        extra_value = str(veiculo_original.carga_max)
    
    tk.Label(frame_form, text=extra_label_text, font=("Arial", 12, "bold")).grid(row=4, column=0, sticky="w", padx=5, pady=5)
    extra_entry = tk.Entry(frame_form, width=23)
    extra_entry.insert(0, extra_value)
    extra_entry.grid(row=4, column=1, padx=5, pady=5)
    
    def salvar_alteracoes():
        try:
            marca = marca_entry.get().strip()
            modelo = modelo_entry.get().strip()
            ano = int(ano_entry.get())
            preco = float(preco_entry.get())
            
            if not all([marca, modelo]):
                messagebox.showerror("Erro", "Marca e modelo são obrigatórios!")
                return
            
            veiculo_atualizado = None
            if tipo == "Carro":
                portas = int(extra_entry.get())
                veiculo_atualizado = Carro(marca, modelo, ano, preco, portas)
            elif tipo == "Moto":
                cilindradas = int(extra_entry.get())
                veiculo_atualizado = Moto(marca, modelo, ano, preco, cilindradas)
            elif tipo == "Caminhao":
                carga_max = float(extra_entry.get())
                veiculo_atualizado = Caminhao(marca, modelo, ano, preco, carga_max)
            
            if veiculo_atualizado:
                estoque[indice] = veiculo_atualizado
                if m2.atualiza_veiculo(veiculo_original, veiculo_atualizado):
                    messagebox.showinfo("Sucesso", "Veículo atualizado com sucesso!")
                    callback_voltar()
                else:
                    messagebox.showerror("Erro", "Falha ao atualizar veículo no arquivo.")
            
        except ValueError:
            messagebox.showerror("Erro", "Verifique os valores numéricos inseridos!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro inesperado: {str(e)}")
    
    # Botões
    frame_botoes = tk.Frame(parent_frame)
    frame_botoes.pack(pady=20)
    
    btn_salvar = tk.Button(frame_botoes, text="💾 SALVAR ALTERAÇÕES", 
                          command=salvar_alteracoes,
                          font=("Arial", 12, "bold"), bg="#4CAF50", fg="white")
    btn_salvar.pack(side="left", padx=10)
    
    btn_cancelar = tk.Button(frame_botoes, text="❌ CANCELAR", command=callback_voltar,
                            font=("Arial", 12, "bold"), bg="#f44336", fg="white")
    btn_cancelar.pack(side="left", padx=10)

# --- TELA DE DELEÇÃO ---
def criar_tela_delecao(parent_frame, callback_voltar):
    frame_delete = tk.Frame(parent_frame)
    frame_delete.pack(fill="both", expand=True, padx=20, pady=20)
    
    # Título
    titulo = tk.Label(frame_delete, text="🗑️ DELETAR VEÍCULO", 
                     font=("Arial", 18, "bold"), fg="red")
    titulo.pack(pady=20)
    
    if not estoque:
        msg = tk.Label(frame_delete, text="📭 Estoque vazio. Não há veículos para deletar.",
                      font=("Arial", 14), fg="red")
        msg.pack(pady=50)
        btn_voltar = tk.Button(frame_delete, text="🏠 VOLTAR", command=callback_voltar,
                              font=("Arial", 12, "bold"), bg="#f44336", fg="white")
        btn_voltar.pack(pady=20)
        return
    
    # Lista de veículos para seleção
    frame_lista = tk.Frame(frame_delete)
    frame_lista.pack(fill="both", expand=True, pady=10)
    
    tk.Label(frame_lista, text="Selecione o veículo para DELETAR:", 
             font=("Arial", 12, "bold"), fg="red").pack(pady=5)
    
    # Listbox com scrollbar
    frame_listbox = tk.Frame(frame_lista)
    frame_listbox.pack(fill="both", expand=True)
    
    scrollbar = tk.Scrollbar(frame_listbox)
    scrollbar.pack(side="right", fill="y")
    
    listbox = tk.Listbox(frame_listbox, yscrollcommand=scrollbar.set, height=10)
    listbox.pack(fill="both", expand=True)
    scrollbar.config(command=listbox.yview)
    
    # Preenchendo listbox
    for i, v in enumerate(estoque):
        listbox.insert(tk.END, f"{i+1}. {v.exibir_info()}")
    
    def deletar_selecionado():
        try:
            indice = listbox.curselection()[0]
            veiculo_a_remover = estoque[indice]
            
            # Confirmação
            resposta = messagebox.askyesno(
                "Confirmar Deleção", 
                f"Tem certeza que deseja deletar este veículo?\n\n{veiculo_a_remover.exibir_info()}",
                icon=messagebox.WARNING
            )
            
            if resposta:
                del estoque[indice]
                if m2.remover_veiculo(veiculo_a_remover):
                    messagebox.showinfo("Sucesso", "Veículo removido com sucesso!")
                    callback_voltar()
                else:
                    messagebox.showerror("Erro", "Falha ao remover veículo do arquivo.")
            
        except IndexError:
            messagebox.showerror("Erro", "Selecione um veículo da lista!")
    
    # Botões
    frame_botoes = tk.Frame(frame_delete)
    frame_botoes.pack(pady=20)
    
    btn_deletar = tk.Button(frame_botoes, text="🗑️ DELETAR SELECIONADO", 
                           command=deletar_selecionado,
                           font=("Arial", 12, "bold"), bg="#f44336", fg="white")
    btn_deletar.pack(side="left", padx=10)
    
    btn_voltar = tk.Button(frame_botoes, text="🏠 VOLTAR", command=callback_voltar,
                          font=("Arial", 12, "bold"), bg="#607D8B", fg="white")
    btn_voltar.pack(side="left", padx=10)

# --- FUNÇÕES ORIGINAIS (mantidas para compatibilidade) ---
'''     def cadastrar_veiculo(root):
            """Função original mantida para compatibilidade"""
            pass

        def consultar_veiculos():
            """Função original mantida para compatibilidade"""
            pass

        def atualizar_veiculo():
            """Função original mantida para compatibilidade"""
            pass

        def deletar_veiculo():
            """Função original mantida para compatibilidade"""
            pass'''