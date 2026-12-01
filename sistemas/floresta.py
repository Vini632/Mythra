import random

from sistemas import personagem as p
from sistemas import monstros as m

def explorar():
    numero = random.randint(1, 100)

    if numero <= 40:
        print("Você encontrou um monstro:")
        monstro = m.sortear_monstros()

        print(f"Nome: {monstro['nome']}")
        print(f"Vida: {monstro['vida']}")
        print(f"Ataque: {monstro['ataque']}")
        print(f"Defesa: {monstro['defesa']}")
        print(f"Experiência: {monstro['experiencia']}")
        print(f"Ouro: {monstro['ouro']}")

    elif numero <= 65:
        ouro = random.randint(1, 20)

        p.ouro += ouro
        print(f"Você encontrou um tesouro e ganhou {ouro} ouros!") 
        print(f"Ouro: {p.ouro}")

    elif numero <= 85:
        dano = random.randint(5, 15)

        p.vida = max(p.vida - dano, 0)

        if p.vida == 0:
            print("Game Over...")
            print("Boa sorte na próxima.")
            return
        
        print(f"Você caiu em uma armadilha e recebeu {dano} de dano.")
        print(f"Vida: {p.vida}")

    elif numero <= 100:
        print("Você não encontrou nada.")