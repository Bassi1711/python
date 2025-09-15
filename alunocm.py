class aluno:
    nome = ""
    nota = 0

    def mostrarsituacao(self):
        if self.nota >=5:
            print(self.nome, "Foi aprovado")
        else:
            print(self.nome, "Foi reprovado")
#
a1 = aluno()
a1.nome = "Diego"
a1.nota = 3

a1.mostrarsituacao()
#
a2 = aluno()
a2.nome = "Matheus"
a2.nota = 10

a2.mostrarsituacao()
#
a3 = aluno()
a3.nome = "Julio"
a3.nota = 5

a3.mostrarsituacao()
#
a4 = aluno()
a4.nome = "Cesar"
a4.nota = 4

a4.mostrarsituacao()
#
a5 = aluno()
a5.nome = "Lucas"
a5.nota = 8

a5.mostrarsituacao()
#
a6 = aluno()
a6.nome = "Roberto"
a6.nota = 55

a6.mostrarsituacao()
#
a7 = aluno()
a7.nome = "Nayra"
a7.nota = 3

a7.mostrarsituacao()