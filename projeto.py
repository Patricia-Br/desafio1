def adicionar_contato(contatos, nome, numero, email, favoritar):
  contato = {"favoritar": favoritar, "nome": nome, "numero": numero, "email": email}

  contatos.append(contato)

  print("\nContato adicionado")
  return

def ver_contatos(contatos):
  print("\nLista de contatos:\n")
  total_contatos = len(contatos)

  if (total_contatos == 0):
    print("Sem contatos")
  else:
    for indice, contato in enumerate(contatos, start=1):

      nome = contato["nome"]
      numero = contato["numero"]
      email = contato["email"]
      favoritar = "★" if(contato["favoritar"] == True) else " "
      
      print(f"{indice} ➤ {nome} {favoritar}")
      print(f"{numero} / {email}")
      print("_________________________________\n")
  return

def editar_contato(contatos, escolha_contato, item_para_editar, novo_valor):
  indice_contato = escolha_contato - 1

  contatos[indice_contato][item_para_editar] = novo_valor

  print(f"Contato {indice_contato} atualizado com sucesso! \n")
  
  return
  
def editando_contato_favorito(contatos, escolha_favorito):
  indice_favorito = escolha_favorito - 1

  if contatos[indice_favorito]["favoritar"] == True:
    contatos[indice_favorito]["favoritar"] = False
    print(f"\nContato {escolha_favorito} removido dos favoritos\n")
  else:
    contatos[indice_favorito]["favoritar"] = True
    print(f"\nContato {escolha_favorito} adicionado aos favoritos\n")

  
  return

def ver_contatos_favoritos(contatos):
  print("\n★ Lista de contatos favoritos ★\n")

  existe_contato_favorito = False

  for indice, contato in enumerate(contatos):
    if contatos[indice]["favoritar"] == True:
      nome = contato["nome"]
      numero = contato["numero"]
      email = contato["email"]
      favoritar = "★"
      
      print(f"{indice + 1} ➤ {nome} {favoritar}")
      print(f"{numero} / {email}")
      print("_________________________________\n")

      existe_contato_favorito = True
  
  if(existe_contato_favorito == False):
    print("Sem contatos favoritos")
  
  return

def apagar_contato(contatos, contato_para_apagar):
  indice_contato_para_apagar = contato_para_apagar - 1

  for indice, contato in enumerate(contatos):
    if indice == indice_contato_para_apagar:
      print("Contato apagado com sucesso!")
      contatos.remove(contato)


contatos = []

while True:
  print("\n*** Agenda de contatos ***\n")
  print("1. Adicionar contato")
  print("2. Ver contato(s)")
  print("3. Editar contato(s)")
  print("4. Adicionar/Remover contato(s) de favoritos")
  print("5. Ver contato(s) favoritos")
  print("6. Apagar contato(s)")
  print("0. Sair da agenda\n")

  escolha = int(input("Digite a opção desejada: "))

  if (escolha == 1):
    nome = input("Nome do contato: ")
    numero = input("Número do contato: ")
    email = input("Deseja adicionar email pro contato? s/n: ")

    if(email == "s"):
      email = input("- Email do contato: ")
    elif(email == "n"):
      email = "Sem email"
    else:
      print("Opção invalida")
      

    favoritar = input("Adicionar contato aos favoritos? s/n: ")
    
    if (favoritar == "s"):
      favoritar = True
    else:
      favoritar = False

    adicionar_contato(contatos, nome, numero, email, favoritar)

  if (escolha == 2):
    ver_contatos(contatos)

  if (escolha == 3):
    if (len(contatos) == 0):
      print("\nNenhum contato pra editar :(")
    else:
      ver_contatos(contatos)

      escolha_contato = int(input("\nQual contato deseja editar? "))

      while True:
        print("1. Nome")
        print("2. Número")
        print("3. Email")
        print("0. Sair de edição de contato")
        onde_editar = int(input("\nO que você deseja editar? "))

        if(onde_editar == 0):
          break
        elif (onde_editar == 1):
          novo_nome = input("\nDigite o novo nome do contato: ")
          editar_contato(contatos, escolha_contato, "nome", novo_nome) 

        elif (onde_editar == 2):
          novo_numero = int(input("\nDigite o novo número do contato: "))
          editar_contato(contatos, escolha_contato, "numero", novo_numero) 

        elif (onde_editar == 3):
          novo_email = input("\nDigite o novo email do contato: ")
          editar_contato(contatos, escolha_contato, "email", novo_email) 

        else:
          print("Opção invalida\n")
          continue

  if (escolha == 4):
    
    if (len(contatos) == 0):
      print("\nSem contatos para alterar!\n")
    else:
      ver_contatos(contatos)
      escolha_favorito = int(input("Qual contato desejar alterar? "))
      editando_contato_favorito(contatos, escolha_favorito)
      
  if (escolha == 5):
    ver_contatos_favoritos(contatos)
  
  if (escolha == 6):
    if(len(contatos) == 0):
      print("Sem contatos para apagar")
    else:
      ver_contatos(contatos)
      contato_para_apagar = int(input("Qual contato deseja apagar?\n- "))

      apagar_contato(contatos, contato_para_apagar)
  
  elif (escolha == 0):
    print("\nSaindo da Agenda, obrigada!👋")
    break