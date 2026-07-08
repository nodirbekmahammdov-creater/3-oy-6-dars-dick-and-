baholar = {"Ali": 85, "Vali": 92, "Zara": 78, "Kamol": 90}
max = 0
ism = " "
for k, son in baholar.items():
    if son > max:
        max = son
        ism =k
print(ism ,max)