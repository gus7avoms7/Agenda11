from colorama import Fore, Style

niveis = [1, 2, 3, 4, 5]

def cor_nivel(nivel):
    if nivel == 1:
        print (Fore.RED + "Muito baixo (crítico)")
    elif nivel == 2:
        print (Fore.YELLOW + "Baixo")
    elif nivel == 3:
        print (Fore.GREEN + "Médio")
    elif nivel == 4:
        print (Fore.CYAN + "Alto")
    elif nivel == 5:
        print (Fore.BLUE + "Muito alto (alerta)")
    print(Style.RESET_ALL)

for nivel in niveis:
    cor_nivel(nivel)

print("Teste de Reset de Cor")