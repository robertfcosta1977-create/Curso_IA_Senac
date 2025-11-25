from mercado import Mercado
# Se eu programo sem oo, eu sou um programador procedual.
# programo com funções soltas, estruturas sequenciais e dicionarios.
# criar um dicionario mercado: nome,site,ativo
mercado = {
    "nome": "Tudo Bom",
    "midia": "www.tudobom.com.br",
    "ativo": False
    }

# Paradigma procedual
# Paradigma Orientado a Objeto
# Paradigma Funcional (lambda)
m1 = Mercado("Tudo Bom", "www.tudobom.com.br", False)
m2 = Mercado("Compra Fácil", "www.comprafacil.com.br", True)
m3 = Mercado("Mercado Legal", "www.mercadolagal.com.br", False)
m4 = Mercado("Mercado Show", "www.mercadoshow", True)

print(m1.ativo)
m1.ativar()
print(m1.ativo)
m1.desativar()
print(m1.ativo)

mercados = [m1, m2, m3, m4]
print("Lista de Mercados:")
for mercado in mercados:
    status = "Ativo" if mercado.ativo else "Inativo"
    print(f"{mercado.nome}, Site: {mercado.midia}, Status: {status}")

print(vars(m1))



