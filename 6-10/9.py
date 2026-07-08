ismlar = {}

for i in range(5):
    ism = input(f"{i+1} - ismni kiriting: ")
    if ism in ismlar:
        ismlar[ism] +=1
    else:
        ismlar[ism] = 1
print(ismlar)