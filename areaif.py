Base = float(input("Digite a base da área: "))
Altura = float(input("Digite a altura da área: "))

Área = (Base * Altura) / 2
print("Área:", Área)

if Área >100: 
    print("Triângulo grande")
elif Área >= 50:
    print("Triângulo médio")
else:
    print("Triângulo pequeno")