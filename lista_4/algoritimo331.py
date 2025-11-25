""" - Um marciano chegou a uma floresta e se escondeu atrás de uma
das 100 árvore quando viu um caçador. O caçador só tinha cinco balas em sua
espingarda. Cada vez que ele atirava, e não acertava, é claro, o marciano dizia:
estou mais à direita ou mais à esquerda. Se o caçador não conseguir acertar o
marciano, ele será levado para Marte. Implementar este jogo para dois jogadores,
onde um escolhe a árvore em que o marciano irá se esconder, e o outro tenta acertar """


import random

arvore = random.randint(1,100)

tentativas = 5

for i in range(tentativas):
    try:
        chute_cacador = int(input(f"Vc tem {tentativas - i} balas:"))
        if chute_cacador == arvore:
           print("voçe acertou")
           break
        elif chute_cacador < arvore:
            print("O marciano disse: estou mais a direita")
        else:
            print("O marciano disse: estou mais a esquerda")
    except ValueError:

        print("Entrada invalida. Digite um numero.")
else:
     print(f"As balas acabaram. O marciano te abduziu")
     print(f"O marciano estava escondido na arvore:{arvore}")







