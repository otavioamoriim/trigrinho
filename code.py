import random
banco = 300.0
valor = float(input(f"Seu saldo atual é R$ {banco} Quanto você deseja apostar? R$ "))

if valor > banco:
    print("Você não tem saldo suficiente para essa aposta.")
elif valor <=banco:
     numero = random.randint(1, 10)
     chute = int(input("Escolha um número entre 1 e 10: "))

if chute == numero:
    banco += valor * 2
    print(f"Parabéns! Você ganhou R$ {valor * 2:.2f}. Seu saldo agora é R$ {banco:.2f}.")
else: 
    banco -= valor
    print(f"Que pena! Você perdeu R$ {valor:.2f}. Seu saldo agora é R$ {banco:.2f}.")
