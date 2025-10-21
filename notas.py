class Estudante:
    def __init__(self, nome, notas):
        self.nome = nome
        self.notas = notas
    
    def calcularMedia(self):
        soma = 0
        quantidade = len(self.notas)
        
        # Soma todas as notas
        for nota in self.notas:
            soma = soma + nota
        
        # Calcula a média
        media = soma / quantidade
        return media

# Testando
notas_bimestres = [6.0, 7.5, 8.0, 9.0]
meu_estudante = Estudante("Ana", notas_bimestres)

print(f"Estudante: {meu_estudante.nome}")
print(f"Notas: {meu_estudante.notas}")
print(f"Média final: {meu_estudante.calcularMedia()}")