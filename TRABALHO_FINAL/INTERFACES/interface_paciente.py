import sqlite3 as lite
import tkinter as tk
from tkinter import messagebox
from datetime import datetime
# from PIL import Image, ImageTk

root = tk.Tk()
root.title("Cadastro de Paciente")
root.configure(bg="#0E9AB8")

# Carrega a imagem da logo
# imagem = Image.open("IMAGE/2.jpg")
# imagem = imagem.resize((200, 200))
# imagem_tk = ImageTk.PhotoImage(imagem)

# Cria o frame principal
frame = tk.Frame(root, bg="#0E9AB8", padx=20, pady=20)
frame.pack(padx=10, pady=10, fill="both", expand=True)

# Layout responsivo
frame.grid_columnconfigure(1, weight=1)
frame.grid_columnconfigure(2, weight=2)

# # Adiciona imagem
# label_imagem = tk.Label(frame, image=imagem_tk, bg="#0E9AB8")
# label_imagem.grid(row=0, column=0, rowspan=6, padx=20)
# label_imagem.imagem = imagem_tk

# Função para adicionar uma linha de label + campo
def adicionar_linha(texto, row):
    tk.Label(frame, text=texto, font=("Verdana", 12), bg="#0E9AB8", fg="white").grid(row=row, column=1, sticky="w", pady=5)
    entry = tk.Entry(frame, font=("Verdana", 12), width=30)
    entry.grid(row=row, column=2, pady=10)
    return entry


def salvar_paciente():
    nome = entry_nome.get()
    data_nascimento = entry_nascimento.get()
    cpf = entry_cpf.get()
    telefone = entry_telefone.get()
    convenio = entry_convenio.get()
    email = entry_email.get()

    print("---------- Dados Salvos -------------")
    print("Nome:", nome)
    print("Data de Nascimento:", data_nascimento)
    print("CPF:", cpf)
    print("Email:", email)
    print("Telefone:", telefone)
    print("Convênio:", convenio)

    # Validação da data
    try:
        nascimento_formatado = datetime.strptime(data_nascimento, "%d/%m/%Y").strftime("%Y-%m-%d")
    except ValueError:
        messagebox.showwarning("Data inválida", "Por favor, insira a data no formato DD/MM/YYYY.")
        return

    if nome and data_nascimento and cpf and email and telefone and convenio:
        try:
            conec = lite.connect('SQL/cadastro_pacientes_MTJ.db')
            cur = conec.cursor()
            cur.execute("""
                INSERT OR IGNORE INTO pacientes(data_nascimento, nome, cpf, email, telefone, convenio)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (nascimento_formatado, nome, cpf, email, telefone, convenio))
            conec.commit()

            cur.execute("SELECT id FROM pacientes WHERE cpf = ?", (cpf,))
            paciente_id = cur.fetchone()[0]
            conec.close()

            messagebox.showinfo("Sucesso!", "Paciente Cadastrado com sucesso!")
            return paciente_id

        except lite.Error as e:
            messagebox.showerror("Erro!", f"Erro ao cadastrar paciente no banco de dados: {e}")
    else:
        messagebox.showwarning("Campos obrigatórios", "Por favor, preencha todos os dados para o cadastro!")


# Campos de entrada (agora o frame já existe!)
entry_nome = adicionar_linha("Nome", 0)
entry_nascimento = adicionar_linha("Data de Nascimento", 1)
entry_cpf = adicionar_linha("CPF", 2)
entry_email = adicionar_linha("Email", 3)
entry_telefone = adicionar_linha("Telefone", 4)
entry_convenio = adicionar_linha("Convênio", 5)

# Botão cadastrar
btn_salvar = tk.Button(frame, text="Cadastrar", command=salvar_paciente,
                        bg="white", fg="#0E9AB8", font=("Verdana", 12), width=25)
btn_salvar.grid(row=6, columnspan=3, pady=20)

# Centraliza a janela
root.eval('tk::PlaceWindow . center')
root.mainloop()
