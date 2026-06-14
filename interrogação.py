from time import sleep
import random

CFE = "charada de formato especial"
FCA = "formato cor e ação"

print("Olá, seja bem-vindo ao jogo de charadas!")
print("Você quer jogar? (S/n)")
resposta = input().lower()
if resposta != "s":
    print("Tudo bem, até a próxima!")
    exit()
    
print("Ótimo! Vamos começar...")

sleep(1)

charadas = [
    ["verde", "canto da sala", "uma ervilha de castigo"],
    ["amarelo", "no mar", "Ruffles, a batata da onda"],
    ["azul", "no palco", "um cantor de blues"],
    ["verde", "no aeroporto internacional", "um GREENgo"],
    ["rosa", "no armário", "um cuPINK"],
    ["preto", "no castelo", "uma pimenta do reino"],
    ["verde", "shopping", "uma ervilha consumista"],
    ["vermelho", "na porta", "um olho mágico com conjuntivite"],
    ["O que são dois pontinhos azuis dentro de uma casinha de cachorro?", "", "um pitBLUE e um BLUEdog", CFE],
    ["marrom e azul", "voando", "uma BROWNBLUEleta", FCA],
]

while len(charadas) > 0:
    charada = random.choice(charadas)
    if len(charada) == 4:
        match (charada[3]):
            case "charada de formato especial":
                input(f"{charada[0]} (Digite enter quando quiser...)")
                print(charada[2])
            case "formato cor e ação":
                input(f"O que é um pontinho {charada[0]} {charada[1]}? (Digite enter quando quiser...)")
                print(charada[2])
                
    else:
        input(f"O que é um pontinho {charada[0]} no(a) {charada[1]}? (Digite enter quando quiser...)")
        print(charada[2])

    sleep(1)
    print("\n-----------------------------------\n")
    
    charadas.remove(charada)
    
print("Parabéns, você completou todas as charadas! Até a próxima!")
exit()