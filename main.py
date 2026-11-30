import random
import time

from textwrap import dedent
from sistemas import personagem as p
from sistemas import descanso as d
from sistemas import floresta as f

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
            f.explorar()

            if p.vida == 0:
                break

        elif escolha == "2":
            d.descansar()
            print(f"Vida: {p.vida}/{p.vida_maxima}")
            print(f"Mana: {p.mana}/{p.mana_maxima}")

        elif escolha == "3":
            p.status()

        elif escolha == "4":
            print('Até mais!')
            break

        else:
            print("Opção invalida.")

menu_inicial()