from colorama import Back, Fore, Style

combinacoes =  [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (6,4,2)]

def verificar_vitoria(tabuleiro : list, jogadores : list[dict]):
  
  for a, b, c in combinacoes:
    if tabuleiro[a] == tabuleiro[b] == tabuleiro[c] and tabuleiro[a] is not None:
      for i, jogador in enumerate(jogadores):
        if jogador['marcador'] == tabuleiro[a]:
          print(f"Jogador {i + 1} - {jogador['nome']} venceu")
          jogador['pontos'] += 1
          return True
        
  return False

def realizar_jogada(tabuleiro : list, posicao : int, marcador : str):

    # Verifica se a posição existe
    if posicao < 1 or posicao > 9:
        print("Jogada inválida! Escolha uma posição entre 1 e 9.")

    # Verifica se a posição já está ocupada
    if tabuleiro[posicao - 1] != None:
        print("Posição já ocupada! Escolha outra.")
        return False

    # Registra a jogada
    tabuleiro[posicao - 1] = marcador

    return True

def verificar_empate(tabuleiro : list):
  if tabuleiro.count(None) == 0:
    print("Empate! Ninguém venceu")
    return True
  
  return False

def realizar_jogada(tabuleiro : list, posicao : int, marcador : str):

    # Verifica se a posição existe
    if posicao < 1 or posicao > 9:
        print("Jogada inválida! Escolha uma posição entre 1 e 9.")

    # Verifica se a posição já está ocupada
    if tabuleiro[posicao - 1] != None:
        print("Posição já ocupada! Escolha outra.")
        return False

    # Registra a jogada
    tabuleiro[posicao - 1] = marcador

    return True

def mostrar_tabuleiro(tabuleiro: list):
    texto = ""

    for indice, posicao in enumerate(tabuleiro):
        if posicao is None:
            valor = f"{Style.DIM}{indice + 1}{Style.RESET_ALL}"

        elif posicao == "X":
            valor = f"{Fore.LIGHTCYAN_EX}X{Style.RESET_ALL}"

        else:
            valor = f"{Fore.LIGHTYELLOW_EX}O{Style.RESET_ALL}"

        texto += f" {valor} "

        if indice not in (2, 5, 8):
            texto += f"{Fore.MAGENTA}|{Style.RESET_ALL}"
        else:
            print(texto)
            if indice != 8:
                print(f"{Fore.MAGENTA}{'-' * 11}{Style.RESET_ALL}")
            texto = ""

def mensagem_boas_vindas():
    print(Fore.CYAN + Style.BRIGHT + "Bem-vindo ao Jogo da Velha!" + Style.RESET_ALL)

def menu_inicial():
    print(f"{Fore.GREEN + Style.BRIGHT}1 - Iniciar Jogo{Style.RESET_ALL}")
    print(f"{Fore.RED + Style.BRIGHT}2 - Sair do Jogo{Style.RESET_ALL}")

def mensagem_resultado(jogadores : list[dict]):
    print(Back.WHITE + Fore.BLACK + Style.BRIGHT + "  - Fim de Jogo -  " + Style.RESET_ALL)
    print(" "*9 + "Placar")
    print(Fore.WHITE + Style.BRIGHT + " -"*12 + Style.RESET_ALL)
    print(f" {Fore.LIGHTCYAN_EX} {jogadores[0]["nome"]} {Style.RESET_ALL}-- {Fore.LIGHTCYAN_EX}{jogadores[0]["pontos"]} pontos {Style.RESET_ALL}")
    print(f" {Fore.LIGHTYELLOW_EX} {jogadores[1]["nome"]} {Style.RESET_ALL}-- {Fore.LIGHTYELLOW_EX}{jogadores[1]["pontos"]} pontos {Style.RESET_ALL}")
    print(Fore.WHITE + Style.BRIGHT + " -"*12 + Style.RESET_ALL)

def mensagem_saida(texto : str):
    print(f"{Style.DIM}{texto}{Style.RESET_ALL}")
