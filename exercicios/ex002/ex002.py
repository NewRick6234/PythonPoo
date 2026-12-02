# Declaração de Classe 
class Gafanhoto:
    """
    Classe que cria um gafanhoto que tem os atributos nome e idade e os métodos 
    aniversario e mensagem
    Para criar uma nova pessoa que é um gafanhoto
    variavel = Gafanhoto(nome, idade)
    """
    def __init__(self, n = "vazio", i = 0):
        # Atributos de Intância
        self.nome = n
        self.idade = i

    #Métodos de Instância
    def aniversario(self):
        self.idade += 1

    def mensagem(self):
        return f"{self.nome} é Gafanhoto(a) e tem {self.idade} anos de idade."

    #Com esse método __str__ podemos printar o objeto e ele vai chamar o método automaticamente.
    def __str__(self): #Dunder Method
            return f"{self.nome} é Gafanhoto(a) e tem {self.idade} anos de idade."

g1 = Gafanhoto("Maria", 17)
g1.aniversario()
print(g1.mensagem())
# print(g1.__doc__) Dunder Attribute
print(g1.__dict__) #Attribute
print(g1.__getstate__()) #Attribute 

#Como no exemplo abaixo so chamamos o objeto e ele vai printar a mensagem automaticamente.
print(g1)



        