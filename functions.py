def add_contact(contacts, contact_name, contact_number, contact_email):
  """Adiciona contato para lista"""
  contact = {"name": contact_name, "number": contact_number, "email": contact_email, "favorite": False}
  contacts.append(contact)
  print(f"\nContato {contact_name}\nNúmero: {contact_number}\nEmail: {contact_email}\nfoi adicionado com sucesso!")
  return

def index_check(contacts, index):
  """Verifica se o índice é válido para a lista de contatos"""
  index_contact = int(index) - 1
  if 0 <= index_contact < len(contacts):
    return index_contact
  else:
    print("\nÍndice inválido. Por favor, escolha um índice válido.")
    return

def view_contacts(contacts):
  """Exibe os contatos cadastrados"""
  if not contacts:
    print("\nNenhum contato cadastrado.")
    return
  print("\nContatos Cadastrados:")
  for index, contact in enumerate(contacts, start=1):
    if contact["favorite"]:
      favorite = "🥇"
    else:
      favorite = " "
    print(f"{index}.[{favorite}] {contact['name']} / {contact['number']} / {contact['email']}")

def update_contact(contacts, index):
  """Atualiza um contato existente"""
  index_contact = index_check(contacts, index)
  
  if index_contact != -1 and index_contact is not None:
    new_name = input("Digite o novo nome do contato: ")
    new_number = input("Digite o novo número do contato: ")
    new_email = input("Digite o novo email do contato: ")
    
    contacts[index_contact]["name"] = new_name
    contacts[index_contact]["number"] = new_number
    contacts[index_contact]["email"] = new_email
    print(f"\nContato atualizado com sucesso!")
  else:    
    print("\nNão foi possível atualizar o contato. Contato inválido.")
    return

def favorite_contact(contacts, index):
  """Marca um contato como favorito"""
  index_contact = index_check(contacts, index)
  
  if index_contact != -1 and index_contact is not None:
    contacts[index_contact]["favorite"] = True
    contact_name = contacts[index_contact]["name"]
    print(f"\nContato {contact_name} marcado como favorito com sucesso!")
  else:    
    print("\nNão foi possível marcar o contato como favorito. Contato inválido.")
    return

def view_favorite_contacts(contacts):
  """Exibe os contatos favoritos"""
  favorite_contacts = [contact for contact in contacts if contact["favorite"]]
  
  if not favorite_contacts:
    print("\nNenhum contato favorito encontrado.")
    return
  
  print("\n🥇Contatos Favoritos🥇:")
  for index, contact in enumerate(favorite_contacts, start=1):
    print(f"{index}. {contact['name']} / {contact['number']} / {contact['email']}")

def delete_contact(contacts, index):
  """Deleta um contato existente"""
  index_contact = index_check(contacts, index)
  
  if index_contact != -1 and index_contact is not None:
    contact_name = contacts[index_contact]["name"]
    del contacts[index_contact]
    print(f"\nContato {contact_name} deletado com sucesso!")
  else:    
    print("\nNão foi possível deletar o contato. Contato inválido.")
    return