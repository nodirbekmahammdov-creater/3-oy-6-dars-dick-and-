sozlar = ["olma", "banan", "olma", "uzum", "banan"]
nechta = 0
for soz in set(sozlar):
    if sozlar.count(soz)>1:
        nechta+=1
print(f"Takroriy sozlar soni: {nechta}")