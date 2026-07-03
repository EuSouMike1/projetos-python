import random
# 1. O Gerador de Desculpas Aleatórias
#
# Em vez de um simples "Olá Mundo", crie um script que combina listas de frases para gerar uma desculpa esfarrapada para faltar ao trabalho ou à escola.
#
#    Como funciona: Você cria três listas: quem, o que fez e o resultado. O Python sorteia um item de cada e monta a frase.
#
#    Exemplo gerado: "O meu gato / escondeu a chave do carro / e por isso vou me atrasar 2 horas."
#
#    O que você treina: Listas, biblioteca random e concatenação de strings.


sujeitos = ["O meu gato", "Jesus", "Peter Griffin", "Minha avó", "O Lula", "O Neymar", "Você"]

acoes = ["escondeu a chave do quarto", "matou o prefeito", "virou o presidente dos Estados unidos", "existe", "se cagou todo", "explodiu", "sucumbiu", "não sabe falar", "roubou a lua", "derrotou o demiurgo", "quebrou a bedrock no minecraft com as mãos", "reencarnou", "virou Deus", "transcendeu a materia se tornando um ser além da compreensão humana", "forjou a propria morte"]

resultados = ["e por isso por vou me atrasar 2 horas", "e por isso a Inglaterra não é mais um país", "e isso prova que a terra é plana", "e isso prova que Deus esta triste com a humanidade", "provocando a criação de um buraco negro que destruiu toda a terra", "e por isso a Argentina passa fome", "e por isso o titanic afundou", "e por isso a sua vida é triste", "e tudo isso não passa de uma ilusão criada na sua mente"]

sujeitoSorteado = random.choice(sujeitos)
acaoSorteada = random.choice(acoes)
resultadoSorteado = random.choice(resultados)

desculpa = f"{sujeitoSorteado} {acaoSorteada} {resultadoSorteado}."
print(desculpa)