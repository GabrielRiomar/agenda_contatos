from functions import add_contact, view_contacts, update_contact, favorite_contact, view_favorite_contacts, delete_contact

contacts = []

while True:
  print("\nAgenda de Contatos:")
  print("1. Adicionar contato")
  print("2. Ver contatos cadastrados")
  print("3. Atualizar Contato")
  print("4. Favoritos")
  print("5. Ver contatos favoritos")
  print("6. Deletar contato")
  print("7. Sair")

  escolha = input("Informe o número de sua escolha: ")

  if escolha == "1":
    name = input("Digite o nome do contato: ")
    number = input("Digite o número do contato: ")
    email = input("Digite o email do contato: ")
    add_contact(contacts, name, number, email)
  elif escolha == "2":
    view_contacts(contacts)
  elif escolha == "3":
    view_contacts(contacts)
    index = input("Digite o contato que deseja atualizar: ")
    update_contact(contacts, index)
  elif escolha == "4":
    view_contacts(contacts)
    index = input("Digite o contato que deseja marcar como favorito: ")
    favorite_contact(contacts, index)
  elif escolha == "5":
    view_favorite_contacts(contacts)
  elif escolha == "6":
    view_contacts(contacts)
    index = input("Digite o contato que deseja deletar: ")
    delete_contact(contacts, index)
  elif escolha == "7":
    print("Saindo da agenda. Até mais!")
    break
  else:
    print("Opção inválida. Por favor, escolha uma opção válida.")