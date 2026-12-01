import random

from textwrap import dedent
from sistemas import personagem as p
from sistemas import monstros as m
from sistemas import progressao as r

def acoes(monstro):
    acao = input(dedent("""
        ==== Ações ====
        [1] Atacar
        [2] Habilidades
        [3] Fugir
        ===============
        Escolha: """).lstrip())

    if acao == "1":

        ataque = max(p.ataque - monstro["defesa"], 1)
        monstro["vida"] = max(monstro["vida"] - ataque, 0)
        print(f"Você atacou o monstro e deu {ataque} de dano")


        # O monstro só contra-ataca se sobreviver ao ataque.
        if monstro["vida"] > 0:
            ataque_monstro = max(monstro["ataque"] - p.defesa, 1)
            p.vida = max(p.vida - ataque_monstro, 0)
            print(f"Você recebeu {ataque_monstro} de dano.")

        # Concede as recompensas após a derrota do monstro.
        elif monstro["vida"] == 0:
            p.experiencia += monstro["experiencia"]
            p.ouro += monstro["ouro"]
            r.verificar_nivel()


    elif acao == "2":
        print("Função em desenvolvimento.")

    elif acao == "3":
        fuga = random.randint(1, 20)
        dano_falha = random.randint(1, 20)

        if fuga <= 12:
            p.vida = max(p.vida - dano_falha, 0)
            print(f"Você não conseguiu fugir e levou {dano_falha} de dano")
            
        elif fuga <= 17:
            ouro_perdido = random.randint(1, 50)
            p.ouro = max(p.ouro - ouro_perdido, 0)
            print(f"Você conseguiu fugir com dificuldades e acabou perdendo {ouro_perdido} moedas de ouro.")
            return "fuga"
        
        elif fuga <= 20:
            print("Você conseguiu fugir!")
            return "fuga"

    else:
        print("Opção inválida.")

def combate():
    
    monstro = m.sortear_monstros()
    print("Combate iniciado!")
    print(dedent(f"""\
    ==== Status ====
    Vida: {p.vida}/{p.vida_maxima} | Mana: {p.mana}/{p.mana_maxima}
    ================
"""))
    print("Monstro:")

    # Mostra os stats do monstro
    m.status_monstro(monstro)

    # Serve para chamar o menu de batalha
    while p.vida > 0 and monstro["vida"] > 0:
        resultado = acoes(monstro)

        if resultado == "fuga":
            break

        if p.vida == 0:
            print("Game Over...")
            print("Boa sorte na próxima.")
            return
        elif monstro["vida"] == 0:
            print(f"Você matou o monstro e recebeu as seguintes recompensas: ")
            print(f"Experiência: {monstro["experiencia"]}")
            print(f"Ouro: {monstro["ouro"]}")