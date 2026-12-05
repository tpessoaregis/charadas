from time import sleep as d
import random
from datetime import datetime

seculo_atual = (datetime.now().year - 1) // 100 + 1
print(f"Estamos no século {seculo_atual}.")

def main():
    print("Bem-vindo ao jogo de adivinhação de idade!")
    d(1)
    nome = input("Por favor, digite seu nome: ")
    idade = random.randint(1, 1000)
    tentativas = 0
    while True:
        try:
            palpite = int(input("Tente adivinhar a idade (1-1000): "))
            tentativas += 1
            if palpite == idade:
                print(f"Parabéns! Você acertou em {tentativas} tentativas.")
                d(1)
                if tentativas == 1:
                    print("Incrível! Você acertou de primeira!")
                elif tentativas <= 3:
                    print("Muito bem! Você acertou em poucas tentativas!")
                elif tentativas <= 5:
                    print("Bom trabalho! Você acertou em algumas tentativas.")
                elif tentativas <= 10:
                    print("Poderia ter sido melhor, mas poderia ter sido pior!")
                elif tentativas <= 15:
                    print("Você acertou, mas demorou bastante. Continue treinando!")
                elif tentativas <= 20:
                    print("Você acertou, mas demorou muito. Não desista, tente ir de novo!")
                elif tentativas <= 30:
                    print("Você já acertou? Eu pensei que você fosse desistir! Mas você é muito persistente!")
                elif tentativas <= 50:
                    print("Você acertou!? Eu já fiz aniversário!")
                else:
                    ano_atual = datetime.now().year - 1990
                    print(f"Você acertou!? Nos já estamos no século {ano_atual}!")
                j_n = input("Você deseja jogar novamente? (s/N): ")
                if j_n.lower() != "sim" and j_n.lower() != "s":
                    break
            elif palpite < idade:
                print("Tente um número maior.")
            else:
                print("Tente um número menor.")
        except ValueError:
            print("Por favor, insira um número válido.")

if __name__ == "__main__":
    main()