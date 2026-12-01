from entrar import logar
from criar_conta import conta

def menu():
 print("\n====== CHOPY ======")
 print('\n ENTRE NA SUA CONTA')
 print("\n ENTRAR = 1 ")
 print(" CRIAR CONTA = 2")

while True:
  menu()

  opcao=int(input("\n DIGITE OQUE VOCÊ DESEJA: "))

  if opcao == 1:
     logar()

  elif opcao == 2:
    conta()

  else:
   print("OPÇAO INVALIDA!!!")