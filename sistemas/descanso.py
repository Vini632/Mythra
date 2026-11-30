from sistemas import personagem as p

def descansar():
    p.vida = min(
        p.vida + 25,
        p.vida_maxima
    )   
    p.mana = min(
        p.mana + 25,
        p.mana_maxima
    )

    print("Você descansou!")