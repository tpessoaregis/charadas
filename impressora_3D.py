from time import sleep
import random
p1 = input("Você quer ver nosso catálogo de impressões 3D? Temos uma variedade de modelos incríveis para você explorar!(S/n): ")
if p1.lower() == "s" or p1.lower() == "sim" or p1 == "":
    print("Aqui estão alguns dos nossos modelos de impressões 3D:")
    print("1. Cubo Yes/No")
    print("2. Engrenagem 1.5 x 1.5cm")
    print("3. Chaveiro de bola de futebol")
    print("4. Chaveiro personalizado com letras e números (max. 10 caracteres)")
    p2 = input("Qual modelo você gostaria de ver? (Digite o número correspondente): ")
    while p2 not in ["1", "2", "3", "4"]:
        print("Opção inválida. Por favor, escolha um número de 1 a 4.")
        p2 = input("Qual modelo você gostaria de ver? (Digite o número correspondente): ")
    if p2 == "1":
        print("Você escolheu o modelo Cubo Yes/No. São R$ 5,00 por unidade!")
    elif p2 == "2":
        print("Você escolheu o modelo Engrenagem 1.5 x 1.5cm. São R$ 5,00 por unidade!")
    elif p2 == "3":
        print("Você escolheu o modelo Chaveiro de bola de futebol. São R$ 7,00 por unidade!")
    elif p2 == "4":
        print("Você escolheu o modelo Chaveiro personalizado com letras e números. São R$ 1,00 por caractere!")
        p3 = input("Digite as letras e números que você deseja no chaveiro (max. 10 caracteres): ")
        while len(p3) > 10:
            print(f"Desculpe, você excedeu o limite de 10 caracteres usando o texto '{p3}'. Por favor, tente novamente.")
            p3 = input("Digite as letras e números que você deseja no chaveiro (max. 10 caracteres): ")
        print(f"Você escolheu o texto como '{p3}'!")
    p4 = input("Você tem certeza de que deseja fazer o pedido? (S/n): ")
    if p4.lower() == "s" or p4.lower() == "sim" or p4 == "":
        print("Aguarde enquanto processamos seu pedido...")
        random_number = random.randint(3, 5)
        sleep(random_number)
        print("Seu pedido foi concluído com sucesso! Obrigado por escolher nossa loja de impressões 3D!")
        p4 = input("Você quer pedir mais outro modelo? (S/n): ")
    else:
        print("Pedido cancelado. Se mudar de ideia, estamos sempre aqui para ajudá-lo!")
exit("Obrigado por visitar nossa loja de impressões 3D! Esperamos vê-lo novamente em breve!")