# A classe é um conjunto de objetos
class Mercado:
    mercados = []

# métodos especiais( dunder methods)
# __init__ é o construtor da classe
# Construir o obejto na memoria
# Stack é a pilha de chamadas
# Heap é a mémoria dinamica
# self serve para derfinir os atributos do objeto    
    def __init__(self, nome, midia, ativo):
        self.nome = nome
        self.midia = midia
        self.ativo = ativo

    def ativar(self):
        self.ativo = True

    def desativar(self):
        self.ativo = False


       


