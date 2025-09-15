Massa = float(input("Digite a massa: "))
Volume = float(input("Digite o volume: "))

Densidade = (Massa/Volume)
print("A densidade é", Densidade)

if Densidade > 5: 
    print("Material muito denso")
elif Densidade >= 2:
    print("Material com densidade média")
else:
    print("Material com pouca densidade")