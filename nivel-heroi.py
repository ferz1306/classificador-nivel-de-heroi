
#Laço de repetição
while True:
    #variaveis/Entradas
    nome = str(input("Digite o nome do seu super herói (ou digite sair para encerrar):"))
    if nome.lower() == "sair":
        print("Até uma próxima!")
        break #parar o laço de repetição
    

    pontos = int(input("Digite seu total de pontos:")) # varivael referente a XP da atividade

#estrutura para decisão
    if pontos < 1000:
        nivel = "Ferro"
    elif 1001 <= pontos <= 2000:
        nivel = "Bronze"
    elif 2001 <= pontos <= 5000:
        nivel = "Prata"
    elif 5001 <= pontos <= 7000:
        nivel = "Ouro"
    elif 7001 <= pontos <= 8000:
        nivel = "Platina"
    elif 8001 <= pontos <= 9000:
        nivel = "Acendente"
    elif 9001 <= pontos <= 10000:
        nivel = "Imortal"
    elif pontos >= 100001:
        nivel = "Radiante"
  

# exibir resultado
    print (f"O herói {nome}, está o nível {nivel}!")