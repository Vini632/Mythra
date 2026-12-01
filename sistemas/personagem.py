nome = input("Nome do personagem: ")

vida = 100
vida_maxima = 100
mana = 50
mana_maxima = 50
nivel = 1
experiencia = 0
ouro = 100
ataque = 10
defesa = 5

def status():
    from sistemas import progressao as r
    print(f"""
=== Status do personagem ===

Nome: {nome}
Nível: {nivel}
Experiência: {experiencia}/{r.experiencia_necessaria()}
Vida: {vida}/{vida_maxima}
Mana: {mana}/{mana_maxima}
Ouro: {ouro}
Ataque: {ataque}
Defesa: {defesa}

============================
""")

