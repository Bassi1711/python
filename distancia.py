Distancia = float (input("Digite a distancia percorrida: "))
Tempo = float (input("Digite o tempo de viajem: "))

Velocidade = (Distancia / Tempo)
print("Sua velocidade média foi: ", Velocidade)

if Velocidade > 100:
    print("Trânsito livre")
elif Velocidade >= 60:
    print("Trânsito moderado")
else:
    print("Trânsito lento")