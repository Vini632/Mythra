from sistemas import personagem as p

def experiencia_necessaria():
    return 100 + (p.nivel - 1) * 50

def verificar_nivel():
    niveis_ganhos = 0

    while p.experiencia >= experiencia_necessaria():
        p.experiencia -= experiencia_necessaria()
        p.nivel += 1
        niveis_ganhos += 1
        p.vida_maxima += 10
        p.mana_maxima += 5
        p.ataque += 2
        p.defesa += 1

        p.vida = p.vida_maxima
        p.mana = p.mana_maxima

    if niveis_ganhos == 1:
        print("Parabens! Você subiu de nível.")
    elif niveis_ganhos > 1:
        print(f"Parabens! Você subiu {niveis_ganhos} níveis.")

    if niveis_ganhos > 0:
        print(f"Nivel: {p.nivel}")
        print(f"Experiência: {p.experiencia}/{experiencia_necessaria()}")
        print(f"Vida máxima: {p.vida_maxima}")
        print(f"Mana máxima: {p.mana_maxima}")
        print(f"Ataque: {p.ataque}")
        print(f"Defesa: {p.defesa}")