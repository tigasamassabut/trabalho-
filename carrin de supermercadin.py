carrinho = []

def list_produto():
   for produto in carrinho:
      print(produto)

def remove_produto():
  produto_remove = input("Escreva o produto que voce deseja remover:")
  carrinho.remove(produto_remove)
  if produto_remove not in carrinho:
    print("Produto removido com sucesso!")
  else:
    print("Este produto não existe")

def add_produto():
  produto_add = input("Digite o produto a ser adicionado:")
  carrinho.append(produto_add)
  if produto_add in carrinho:
    print("Produto adicionado com sucesso!")
  else:
    print("Produto não adicionado")
  

while True:
   print("-------Bem-Vindo(a) a rede de supermercados Arco Mix--------")
   print ("MENU DE LISTA DE COMPRAS")
   print ("1. Adicionar produto a lista")
   print ("2. remover produto da lista")
   print ("3. Listar todos os produtos")
   print ("4. Sair")

   menu = int(input("Digite o numero da opcao:"))
   if menu == 1:
      add_produto()
   elif menu == 2:
      remove_produto()
   elif menu == 3:
      list_produto()
   elif menu == 4:
      break

      
      













    





