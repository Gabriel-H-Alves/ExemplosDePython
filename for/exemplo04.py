
# For range  
# "2" (Primeiro valor, nele a repetição irá se iniciar, exemplo ele NÃO irá começar a conta de 0123 e sim a partir do  2 Ficando 2345)
# "30"(Segundo valor, nele a repetição irá ir até esse número. Porém como ela tem o limete o número 30, ela irá finalizar no número 29, SEMPRE UM NÚMERO ANTES!) 
# "3"(Terceiro valor, nele a repetição irá se Multiplicar o seja o 3 ele será basicamente a Tabuada do 3 e tem o limite resultado até 30. Seguinte toda a lógica + a explicação ele irá iniciar no número 2 e finalizará no 29!)


print("Exemplo 04")
for repeticao in range(2, 30, 3):
    print(repeticao)

