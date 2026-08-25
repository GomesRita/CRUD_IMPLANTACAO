import sys

from crud import conectar_banco

def cria_minha_tabela():
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS RitaGomes (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(255) NOT NULL
        )
    """)
    conexao.commit()
    cursor.close()
    conexao.close()

def insere_professor(nome):
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute("INSERT INTO ritagomes (nome) VALUES (%s)", (nome,))
    conexao.commit()
    cursor.close()
    conexao.close()


def exclui_professor(nome):
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM ritagomes WHERE nome = %s", (nome,))
    conexao.commit()
    cursor.close()
    conexao.close()


def consulta_professor():
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM ritagomes")
    resultado = cursor.fetchall()
    for linha in resultado:
        print(linha)
    cursor.close()
    conexao.close()


def edita_professor(nome_antigo, nome_novo):
    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute("UPDATE ritagomes SET nome = %s WHERE nome = %s", (nome_novo, nome_antigo))
    conexao.commit()
    cursor.close()
    conexao.close()


def main():
    if len(sys.argv) < 2:
        print("Uso: python3 main.py <inserir|listar|editar|excluir> [valores]")
        print("Exemplos:")
        print("  python3 main.py inserir \"Maria Rita\"")
        print("  python3 main.py listar")
        print("  python3 main.py editar \"Maria Rita\" \"Rita Gomes\"")
        print("  python3 main.py excluir \"Rita Gomes\"")
        return

    comando = sys.argv[1].lower()

    if comando == "inserir":
        if len(sys.argv) < 3:
            print("Use: python3 main.py inserir \"nome\"")
            return
        insere_professor(sys.argv[2])
        print(f"Professor inserido: {sys.argv[2]}")

    elif comando == "listar":
        consulta_professor()

    elif comando == "editar":
        if len(sys.argv) < 4:
            print("Use: python3 main.py editar \"nome_antigo\" \"nome_novo\"")
            return
        edita_professor(sys.argv[2], sys.argv[3])
        print(f"Professor atualizado: {sys.argv[2]} -> {sys.argv[3]}")

    elif comando == "excluir":
        if len(sys.argv) < 3:
            print("Use: python3 main.py excluir \"nome\"")
            return
        exclui_professor(sys.argv[2])
        print(f"Professor excluído: {sys.argv[2]}")
    
    elif comando == "criartabela":
        cria_minha_tabela()
        print("Tabela criada com sucesso.")

    else:
        print("Comando inválido.")
        print("Use: inserir, listar, editar ou excluir.")


if __name__ == "__main__":
    main()

