class Avaliacao:
    def __init__(self, descricao, valor):
        self.__descricao = descricao
        self.__valor = valor

    def consultar_descricao(self):
        return self.__descricao

    def consultar_valor(self):
        return self.__valor


class Aluno:
    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula
        self.__avaliacoes = []
        self.__total_aulas = 0
        self.__total_faltas = 0

    def lancar_nota(self, descricao, valor):
        if 0 <= valor <= 10:
            self.__avaliacoes.append(Avaliacao(descricao, valor))
            print("Nota lancada!")
        else:
            print("Nota invalida. Use de 0 a 10.")

    def calcular_media(self):
        if len(self.__avaliacoes) == 0:
            return 0

        soma = 0
        for avaliacao in self.__avaliacoes:
            soma += avaliacao.consultar_valor()

        return round(soma / len(self.__avaliacoes), 2)

    def listar_notas(self):
        for avaliacao in self.__avaliacoes:
            print(f"- {avaliacao.consultar_descricao()}: {avaliacao.consultar_valor()}")

    def registrar_aula(self, presente):
        self.__total_aulas += 1

        if not presente:
            self.__total_faltas += 1

    def calcular_frequencia(self):
        if self.__total_aulas == 0:
            return 100

        presencas = self.__total_aulas - self.__total_faltas
        return round(presencas / self.__total_aulas * 100, 2)

    def consultar_situacao(self):
        if self.calcular_frequencia() < 65:
            return "REPROVADO POR FALTAS"
        elif self.calcular_media() < 7:
            return "REPROVADO POR NOTA"
        else:
            return "APROVADO"


nome = input("Nome do aluno: ")
matricula = int(input("Matricula: "))

aluno = Aluno(nome, matricula)

while True:
    print("\n1 - Lancar nota")
    print("2 - Registrar aula")
    print("3 - Ver notas e media")
    print("4 - Ver frequencia")
    print("5 - Ver situacao")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        descricao = input("Avaliacao: ")
        valor = float(input("Nota: "))
        aluno.lancar_nota(descricao, valor)

    elif opcao == "2":
        resposta = input("Presente? (s/n): ")
        aluno.registrar_aula(resposta == "s")

    elif opcao == "3":
        aluno.listar_notas()
        print(f"Media: {aluno.calcular_media()}")

    elif opcao == "4":
        print(f"Frequencia: {aluno.calcular_frequencia()}%")

    elif opcao == "5":
        print(f"Situacao de {aluno.nome}: {aluno.consultar_situacao()}")

    elif opcao == "0":
        break

    else:
        print("Opcao invalida.")