import sqlite3

def logar():
 print("\n======ENTRAR======")
 print("\n PARA LOGAR NA SUA CONTRA DIGITE: ")

 email=input("\n EMAIL: ")
 senha=input(" SENHA: ")

 conexao = sqlite3.connect("clientes.db")
 cursor = conexao.cursor()

 cursor.execute(
        "SELECT * FROM usuarios WHERE email = ? AND senha = ?",
        (email, senha)
    )

 usuario = cursor.fetchone()

 conexao.close()

 if usuario:
        print("\nLOGIN REALIZADO COM SUCESSO!")
 else:
        print("\nEMAIL OU SENHA INCORRETOS!")