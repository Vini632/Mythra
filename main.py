import random
import time

from textwrap import dedent
from sistemas.personagem import status

def menu_inicial():
    while True:
        escolha = input(dedent("""
            === Menu Inicial ===

            [1] Floresta
            [2] Descansar
            [3] Status
            [4] Sair

            ====================
            Escolha: """))
        
        if escolha == "1":
            print("Em desenvolvimento.")
            time.sleep(1)

        elif escolha == "2":
            print("Em desenvolvimento.")
            time.sleep(1)

        elif escolha == "3":
            status()

        elif escolha == "4":
            print('Até mais!')
            break

        else:
            print("Opção invalida.")

menu_inicial()