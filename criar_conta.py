import sqlite3 as sql

def conta():
    print('\n======CRIAR CONTA======')
    print("\n PREENCHA SEUS DADOS:")

    cpf = input("\n CPF: ")
    email = input(" EMAIL: ")
    senha = input(" SENHA: ")
    rua = input(" RUA: ")
    bairro = input(" BAIRRO: ")
    cidade = input(" CIDADE: ")
    estado = input(" ESTADO: ")

    conn = sql.connect("chopy_db")

    try:
            conn.execute("""
                INSERT INTO cliente
                (cpf, email, senha, rua_cliente, bairro_cliente,
                cidade_cliente, estado_cliente)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (cpf, email, senha, rua, bairro, cidade, estado))

            conn.commit()

            print("\nCONTA CRIADA COM SUCESSO!")

    except sql.IntegrityError:
            print("\nERRO: ESSE CPF JÁ ESTÁ CADASTRADO!")

    finally:
        conn.close()