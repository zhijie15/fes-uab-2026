paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
compte = {}
for paraula in paraules:
    if paraula in compte:
        compte[paraula] += 1
    else:
        compte[paraula] = 1
print(compte)