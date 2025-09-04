#importar SQLite3
import sqlite3

#Conectando com o banco de dados
try:
    conec = sqlite3.connect('cadastro_pacientes_MTJ.db')
    print("Conectou com o banco de dados!")
except sqlite3.Error as e:
    print("Erro ao conectar ao banco de dados: ", e)

#Criando tabela de pacientes

try:
    with conec:
        pacientes = conec.cursor()
        pacientes.execute(""" CREATE TABLE IF NOT EXISTS pacientes(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data_nascimento TEXT,
                nome TEXT,
                cpf INT,
                email TEXT,
                telefone INT,
                convenio TEXT
        )""")

        print("Tabela Pacientes criada com sucesso!")

except sqlite3.Error as e:
    print("Erro ao criar a tabela dos pacientes: ", e)


#Criando tabela de triagem

try:
    with conec:
        triagem = conec.cursor()
        triagem.execute(""" CREATE TABLE IF NOT EXISTS triagem(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_id INTEGER NOT NULL,
                motivo_visita TEXT,
                principal_sintoma TEXT,
                escala_dor INT,
                inicio_sintomas TEXT,
                decorrencia_sintoma TEXT,       
                alergia TEXT,
                remedio_controlado TEXT,
                temperatura INT,
                pressao INT,
                altura REAL,
                peso REAL,
                observacoes TEXT,
                FOREIGN KEY (paciente_id) REFERENCES pacientes(id)
        )""")

        print("Tabela Triagem criada com sucesso!")
        
except sqlite3.Error as e:
    print("Erro ao criar a tabela da triagem: ", e)

#Criando tabela de consulta

try:
    with conec:
        consulta = conec.cursor()
        consulta.execute(""" CREATE TABLE IF NOT EXISTS consulta(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_id INTEGER NOT NULL,
                motivo_visita TEXT,
                principal_sintoma TEXT,
                escala_dor INT,
                inicio_sintomas TEXT,
                constancia_sintoma TEXT,
                sintomas_associados TEXT,
                diagnostico TEXT,
                solicitacao_exame TEXT,
                FOREIGN KEY (paciente_id) REFERENCES pacientes(id)
                
                
        )""")

        print("Tabela consulta criada com sucesso!")
        
except sqlite3.Error as e:
    print("Erro ao criar a tabela da consulta: ", e)

