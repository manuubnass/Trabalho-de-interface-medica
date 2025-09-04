import sqlite3 as lite
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

# Variável global para armazenar o ID do paciente
paciente_id = None

root = tk.Tk()
root.title("Consulta do Paciente")
root.configure(bg="white")
root.geometry("1050x700")

# --- TOPO ---
topo = tk.Frame(root, bg="#0E9AB8", padx=20, pady=20)
topo.pack(fill="x")

imagem = Image.open("IMAGE/1.jpg")
imagem = imagem.resize((150, 150))
imagem_tk = ImageTk.PhotoImage(imagem)

label_imagem = tk.Label(topo, image=imagem_tk)
label_imagem.grid(row=0, column=0, rowspan=6, padx=20)

titulo = tk.Label(topo, text="Consulta do Paciente", font=("Verdana", 18, "bold"), fg="white", bg="#0E9AB8")
titulo.grid(row=0, column=1, sticky="w", padx=10)

# --- BUSCA CPF ---
cpf_frame = tk.Frame(root, bg="white", padx=10, pady=10)
cpf_frame.pack(fill="x")

tk.Label(cpf_frame, text="Digite o CPF: ", bg="white", fg="#0E9AB8", font=("Verdana", 12)).pack(side="left")
entry_cpf = tk.Entry(cpf_frame, font=("Verdana", 12), width=20)
entry_cpf.pack(side="left", padx=10)

btn_buscar = tk.Button(cpf_frame, text="Buscar", 
                       bg="#0E9AB8", fg="white", font=("Verdana", 11), width=15)
btn_buscar.pack(side="left")

# --- FRAME PRINCIPAL: dados (esq) e formulário (dir) ---
frame_principal = tk.Frame(root, bg="white", padx=10, pady=10)
frame_principal.pack(fill="both", expand=True)

# LADO ESQUERDO - dados do paciente e triagem
frame_dados = tk.Frame(frame_principal, bg="white")
frame_dados.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

label_paciente = tk.Label(frame_dados, text="", bg="white", fg="#0E9AB8", font=("Verdana", 12), justify="left")
label_paciente.pack(anchor="nw", pady=5)

label_triagem = tk.Label(frame_dados, text="", bg="white", fg="#0E9AB8", font=("Verdana", 12), justify="left")
label_triagem.pack(anchor="nw", pady=5)

# LADO DIREITO - campos para consulta
form = tk.Frame(frame_principal, bg="white")
form.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

# Configurar colunas para crescer igualmente
frame_principal.grid_columnconfigure(0, weight=1)
frame_principal.grid_columnconfigure(1, weight=1)
frame_principal.grid_rowconfigure(0, weight=1)

def adicionar_linha(label, linha):
    tk.Label(form, text=label, font=("Verdana", 12), bg="white", fg="#0E9AB8").grid(row=linha, column=0, sticky="w", pady=5)
    entry = tk.Entry(form, font=("Verdana", 12), width=40)
    entry.grid(row=linha, column=1, pady=5, padx=5)
    return entry

entry_motivo = adicionar_linha("Motivo da Visita", 0)
entry_sintoma = adicionar_linha("Principal Sintoma", 1)
entry_escala = adicionar_linha("Escala da Dor", 2)
entry_inicio = adicionar_linha("Início dos Sintomas", 3)
entry_constancia = adicionar_linha("Frequência dos Sintomas", 4)
entry_associados = adicionar_linha("Sintomas Associados", 5)
entry_diagnostico = adicionar_linha("Diagnóstico", 6)
entry_exames = adicionar_linha("Solicitação de Exames", 7)

btn_salvar = tk.Button(form, text="Cadastrar Consulta", bg="#0E9AB8", fg="white", font=("Verdana", 12), width=25)
btn_salvar.grid(row=8, columnspan=2, pady=20)

def buscar_dados():
    global paciente_id
    cpf = entry_cpf.get()
    if not cpf:
        messagebox.showwarning("Erro", "Digite um CPF para buscar!")
        return
    try:
        conec = lite.connect('SQL/cadastro_pacientes_MTJ.db')
        cur = conec.cursor()
        cur.execute("SELECT id, nome, data_nascimento FROM pacientes WHERE cpf = ?", (cpf,))
        paciente = cur.fetchone()

        if paciente:
            paciente_id = paciente[0]
            nome = paciente[1]
            nascimento = paciente[2]
            label_paciente.config(text=f"Paciente: {nome}\nNascimento: {nascimento}")

            cur.execute("""SELECT motivo_visita, principal_sintoma, escala_dor, alergia, remedio_controlado, 
                        temperatura, pressao, altura, peso 
                        FROM triagem WHERE paciente_id = ? ORDER BY id DESC LIMIT 1""", (paciente_id,))
            triagem = cur.fetchone()
            if triagem:
                motivo = triagem[0]
                sintoma = triagem[1]
                dor = triagem[2]
                alergia = triagem[3]
                remedio = triagem[4]
                temperatura = triagem[5]
                pressao = triagem[6]
                altura = triagem[7]
                peso = triagem[8]

                # Quebrar linhas com \n e alinhar à esquerda
                texto_triagem = (
                    f"Triagem:\n"
                    f" - Motivo: {motivo}\n"
                    f" - Sintoma Principal: {sintoma}\n"
                    f" - Escala de Dor: {dor}\n"
                    f" - Alergia: {alergia}\n"
                    f" - Remédio Controlado: {remedio}\n"
                    f" - Temperatura: {temperatura}ºC\n"
                    f" - Pressão: {pressao}\n"
                    f" - Altura: {altura}\n"
                    f" - Peso: {peso}\n"
                )
                label_triagem.config(text=texto_triagem)
            else:
                label_triagem.config(text="Triagem: Não encontrada")
        else:
            messagebox.showwarning("Aviso", "Paciente não encontrado!")
            label_paciente.config(text="")
            label_triagem.config(text="")

        conec.close()
    except lite.Error as e:
        messagebox.showerror("Erro", f"Erro ao buscar dados: {e}")

def salvar_consulta():
    global paciente_id
    if paciente_id is None:
        messagebox.showerror("Erro", "Busque um paciente primeiro!")
        return
    dados = ( paciente_id,
        entry_motivo.get(), entry_sintoma.get(), entry_escala.get(),
        entry_inicio.get(), entry_constancia.get(), entry_associados.get(),
        entry_diagnostico.get(), entry_exames.get()
    )
    if not all(dados[1:]):
        messagebox.showwarning("Aviso", "Preencha todos os campos!")
        return
    try:
        conec = lite.connect('SQL/cadastro_pacientes_MTJ.db')
        cur = conec.cursor()
        cur.execute("""
            INSERT INTO consulta (paciente_id, motivo_visita, principal_sintoma, escala_dor,
            inicio_sintomas, constancia_sintoma, sintomas_associados,
            diagnostico, solicitacao_exame)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, dados)
        conec.commit()
        conec.close()
        messagebox.showinfo("Sucesso", "Consulta cadastrada com sucesso!")
    except lite.Error as e:
        messagebox.showerror("Erro", f"Erro ao salvar consulta: {e}")





btn_buscar.config(command=buscar_dados)
btn_salvar.config(command=salvar_consulta)

# Centralizar
root.eval('tk::PlaceWindow . center')
root.mainloop()
