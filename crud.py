import mysql.connector

# Ajuste estas variáveis com os dados do seu banco
HOST = "<Host>"
USUARIO = "<user>"
SENHA = "<senha>"
BANCO = "<banco>"
PORTA = 3306


def conectar_banco():
    return mysql.connector.connect(
        host=HOST,
        port=PORTA,
        user=USUARIO,
        password=SENHA,
        database=BANCO,
    )
