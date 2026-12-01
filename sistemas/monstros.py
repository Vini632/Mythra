import random

slime = {
    "nome": "Slime",
    "vida": 20,
    "ataque": 3,
    "defesa": 1,
    "experiencia": 10,
    "ouro": 5
}

goblin = {
    "nome": "Goblin",
    "vida": 30,
    "ataque": 5,
    "defesa": 2,
    "experiencia": 15,
    "ouro": 10
}

lobo = {
    "nome": "Lobo",
    "vida": 45,
    "ataque": 8,
    "defesa": 3,
    "experiencia": 25,
    "ouro": 15
}

orc = {
    "nome": "Orc",
    "vida": 80,
    "ataque": 12,
    "defesa": 6,
    "experiencia": 50,
    "ouro": 30 
}

monstros = [slime, goblin, lobo, orc]

def sortear_monstros():
    monstro_sorteado = random.choice(monstros)

    return monstro_sorteado.copy()