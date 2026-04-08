def menu_com_if():
  print("menu")
  print("=== MENU ===")
  print("1 - bomdia")
  print("2 - boa tarde")
  print("3 - boa noite")

  opcao = input("escolha uma opçao: ")

  if opcao == "1":
    print("bom dia")
  elif opcao =="2":
    print("boa tarde")
  elif opcao == "3":
    print("boa noite")
  else:
    print("opçao invaLIDA!")

    menu_com_if()