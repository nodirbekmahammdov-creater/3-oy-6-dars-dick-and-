talabalar = {"Ali": 85, "Vali": 92, "Zara": 95, "Kamol": 78, "Bek": 91}
natija = []
for ism, baho in talabalar.items():
    if baho > 90:
        natija.append(ism)

print(natija)