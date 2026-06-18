#Sem funções o código se torna repetitivo

temperatura01 = 77
celsius01 = (temperatura01 - 32) * 5 / 9
print(celsius01)

temperatura02 = 95
celsius02 = (temperatura02 - 32) * 5 / 9
print(celsius02)

temperatura03 = 50
celsius03 = (temperatura03 - 32) * 5 / 9
print(celsius03)

#Podemos melhorar isso com apenas uma função e trazendo mais velocidade no Code

def temperatura04():
    temperatura = float(input("\nDigite a temperatura em Fahrenheit: "))
    celsius = (temperatura - 32) * 5 / 9
    print(f"A temperatura em Celsius é: {celsius} °C")

temperatura04()    