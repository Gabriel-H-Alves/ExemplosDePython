#Em um função também utilizamos o Return 

def fahrenheit_to_celsius(fahrenheit):   
    return (fahrenheit - 32) * 5 / 9

print("Sua temperatura em Celsius", fahrenheit_to_celsius(float(input("Digite a temperatura em Fahrenheit: "))), "°C")