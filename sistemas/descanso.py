import random
from sistemas import personagem as p

def descansar():
    vida = random.randint(5, 20)
    mana = random.randint(5, 20)

    p.vida = min(p.vida + vida,
                 p.vida_maxima)
    p.mana = min(p.mana + mana,
                 p.mana_maxima)

    print("Você descansou e recuperou suas energias!")
    print(f"Vida: {p.vida}/{p.vida_maxima}")
    print(f"Mana: {p.mana}/{p.mana_maxima}")