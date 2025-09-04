import sqlite3 as lite 
import tkinter as tk 
from tkinter import messagebox
from datetime import datetime
# from PIL import Image, ImageTk 
paciente_id = None


#Inicio da interface
root = tk.Tk()
root.title("Triagem de Paciente")
root.configure(bg="#ffffff")
root.geometry("600x600") 

# --- Parte Fixa em cima ---

#Carregar a imagem do hospital 
imagem = Image.open("IMAGE/1.jpg")
imagem = imagem.resize((150, 150))
imagem_tk = ImageTk.PhotoImage(imagem)

#Criar o cabeçalho 
topo =  tk.Frame(root, bg="#0E9AB8", padx=20, pady=20)
topo.pack(fill="y") 

titulo = tk.Label(topo, text="Triagem de Paciente", font=("Verdana", 18, "bold"), fg="white", bg="#0E9AB8")
titulo.grid(row=0, column=1, sticky="w", padx=10) 

label_imagem = tk.Label(topo, image=imagem_tk)
label_imagem.grid(row=0, column=0, rowspan=6, padx=20) 


#Criar um frame para buscar a pessoa pelo cpf 
cpf_frame = tk.Frame(root, bg="white", padx=10, pady=10)
cpf_frame.pack(fill="x")

#Fazer o campo de pesquisa 
tk.Label(cpf_frame, text="Digite o CPF de busca: ", bg="white", fg="#0E9AB8", font=("Verdana", 12) ).pack(side="left")
#Fazer o entry para a pesquisa
entry_busca_cpf = tk.Entry(cpf_frame, font=("Verdana", 12), width=20)
entry_busca_cpf.pack(side="left", padx=10)


#Frame que aparece os dados do paciente
dados_paciente = tk.Frame(root, bg="white", padx=10, pady=10)
dados_paciente.pack(fill="x")

def buscar_dados_pacientes():
    cpf = entry_busca_cpf.get()
    if not cpf: 
        messagebox.showwarning("Erro!", "Digite um CPF para a busca.")
        return
    
    try:
        #Conecta com o banco de dados
        conec = lite.connect('SQL/cadastro_pacientes_MTJ.db')
        cur = conec.cursor()

        global paciente_id
        cur.execute("SELECT id, nome, cpf, data_nascimento FROM pacientes WHERE cpf = ?", (cpf,))
        resultado = cur.fetchone() 
        conec.close() 
        if resultado: 
            paciente_id, nome, cpf, nascimento = resultado
            #Mostra os dados na tela no frame dos dados dos pacientes
            tk.Label(dados_paciente, text="Dados do Paciente", font=("Verdana", 14, "bold"), bg="white", fg="#0E9AB8").grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 10))
            tk.Label(dados_paciente, text=f"Nome: {nome}", font=("Verdana", 12), bg="white", fg="#0E9AB8").grid(row=1, column=0, sticky="w", padx=10)
            tk.Label(dados_paciente, text=f"CPF: {cpf}", font=("Verdana", 12), bg="white", fg="#0E9AB8").grid(row=1, column=1, sticky="w", padx=10)
            tk.Label(dados_paciente, text=f"Nascimento: {nascimento}", font=("Verdana", 12), bg="white", fg="#0E9AB8").grid(row=1, column=2, sticky="w", padx=10)
        else: 
            messagebox.showwarning("Não encontrado!", "Verifique os dados, paciente não encontrado")

    except lite.Error as e:
        print(f"Erro ao buscar paciente: {e}")
        return None
        

btn_buscar = tk.Button(cpf_frame, text="Buscar Paciente", command=buscar_dados_pacientes,
                       bg="#0E9AB8", fg="white", font=("Verdana", 11), width=18)
btn_buscar.pack(side="left")


# --- Final da parte fixa ---
# --- Começo da parte rolavel --- 

main_frame_rolavel = tk.Frame(root) 
main_frame_rolavel.pack(fill="both", expand=True, side="top") 

canvas = tk.Canvas(main_frame_rolavel, bg="#ffffff", highlightthickness=0) 
canvas.pack(side="left", fill="both", expand=True) 


scrollbar = tk.Scrollbar(main_frame_rolavel, orient="vertical", command=canvas.yview) 
scrollbar.pack(side="right", fill="y")

#Conectando o canvas com a scrollbar
canvas.configure(yscrollcommand=scrollbar.set)

#Criar o frame dentro do canvas para o conteúdo que fica dentro dele
frame = tk.Frame(canvas, bg="#ffffff", padx=20, pady=20) 
canvas.create_window((0, 0), window=frame, anchor="nw") 


#Atualizando a área rolável do canvas automaticamente 
def atualizar_scroll(event):
    canvas.configure(scrollregion=canvas.bbox("all")) 

frame.bind("<Configure>", atualizar_scroll) 
    
# Tornando o layout interno do frame responsivo
frame.grid_columnconfigure(1, weight=1)  # Coluna dos rótulos
frame.grid_columnconfigure(2, weight=2)  # Coluna dos campos de entrada


def adicionar_linha(texto, row, type="Entry", values=[0,10]):
    tk.Label(frame, text=texto, font=("Verdana", 12), bg="white", fg="#0E9AB8").grid(row=row, column=0, sticky="w", pady=5)
    if (type == "Entry"):
        entry = tk.Entry(frame, font=("Verdana", 12), width=30)
        entry.grid(row=row, column=2, pady=10)
    else:
        entry = tk.Scale(frame, from_=values[0], to=values[1], orient='horizontal', font=("Verdana", 12), width=10, bg='white', fg="#0E9AB8")
        entry.grid(row=row, column=2, pady=5, sticky='we')
    return entry

entry_movito_visita = adicionar_linha("Motivo Visita", 0)

entry_principal_sintoma = adicionar_linha("Principal Sintoma", 1)

entry_escala_dor = adicionar_linha("Escala da Dor", 2, type="Slider")

entry_inicio_sintomas = adicionar_linha("Inicio dos sintomas", 3)

entry_decorrencia_sintoma = adicionar_linha("Frequencia dos sintomas", 4)

entry_alergia = adicionar_linha("Alergias", 5)

entry_remedio_controlado = adicionar_linha("Remedio Controlado", 6)

entry_temperatura = adicionar_linha("Temperatura", 7, type="Slider", values=[30, 40])

entry_pressao = adicionar_linha("Pressão", 8)

entry_altura = adicionar_linha("Altura", 9)

entry_peso = adicionar_linha("Peso", 10)

entry_observacoes = adicionar_linha("Observações", 11)



def salvar_triagem():
    global paciente_id #Não vai criar uma variavel nova, vai pegar essa variavel de algum lugar
    if paciente_id is None: #
        return

    motivo = entry_movito_visita.get()
    principal_sintoma = entry_principal_sintoma.get()
    escala = entry_escala_dor.get()
    inicio_sintomas = entry_inicio_sintomas.get()
    decorrencia = entry_decorrencia_sintoma.get()
    alergia = entry_alergia.get()
    remedio = entry_remedio_controlado.get()
    temperatura = entry_temperatura.get()
    pressao = entry_pressao.get()
    altura = entry_altura.get()
    peso = entry_peso.get()
    observacoes = entry_observacoes.get()
    print("---------- Dados Salvos -------------")
    print("Motivo da Visita - ", entry_movito_visita.get())
    print("Principal Sintoma - " , entry_principal_sintoma.get())
    print("Escala de Dor - " , entry_escala_dor.get())
    print("Inicio dos Sintomas - " , entry_inicio_sintomas.get())
    print("Frequencia - " , entry_decorrencia_sintoma.get())
    print("Alergia - " , entry_alergia.get())
    print("Remedio Controlado - " , entry_remedio_controlado.get())
    print("Temperatura - " , entry_temperatura.get())
    print("Pressão - " , entry_pressao.get())
    print("Altura - " , entry_altura.get())
    print("Peso - " , entry_peso.get())

    #Verificação 

    if motivo and principal_sintoma and escala and inicio_sintomas and alergia and remedio and temperatura and pressao and altura and peso: 
        try:
            conec = lite.connect('SQL/cadastro_pacientes_MTJ.db')
            cur = conec.cursor()
            cur.execute(""" 
                INSERT INTO triagem(paciente_id, motivo_visita, principal_sintoma, escala_dor, inicio_sintomas, decorrencia_sintoma,       
                alergia, remedio_controlado, temperatura ,pressao ,altura ,peso ,observacoes)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)    
            """, (paciente_id, motivo, principal_sintoma, escala, inicio_sintomas, decorrencia, alergia, remedio, temperatura, pressao, altura, peso, observacoes))
            conec.commit()
            conec.close()
            messagebox.showinfo("Sucesso!", "Triagem feita com sucesso!")
        except lite.Error as e:
            messagebox.showerror("Erro!", f"Erro ao fazer a triagem no banco de dados: {e}")
    else:
        messagebox.showwarning("Campos obrigatórios!", "Por Favor, preencha todos os dados para o cadastro!")


# Botão de continuar
btn_salvar = tk.Button(frame, text="Cadastrar", command=salvar_triagem, #Cria um butão no Tkinter, coloca um texto, e quando executado ele faz a def salvar_pacientes
                       bg="#0E9AB8", fg="white", font=("Verdana", 12), width=25)
btn_salvar.grid(row=14, columnspan=3, pady=20) #Posiciona o botão dentro do frame

# Centralizar a janela
root.eval('tk::PlaceWindow . center') 
root.mainloop() 