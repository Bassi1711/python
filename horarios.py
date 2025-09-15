v_h = float (input("Valor por hora: "))
h_t = float (input("Quantidade de horas trabalhadas: "))

if h_t > 40:
    h_e = h_t - 40
    s_b = 40 * v_h
    s_a = h_e * v_h * 1.5
    s_t = s_b + s_a
else:
    s_t = h_t * v_h

print("O salario total é R$ ", s_t)