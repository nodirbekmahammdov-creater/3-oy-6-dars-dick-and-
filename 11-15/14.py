matn = "salom dunyo"
natija = {}
for belgi in matn:
    if belgi.isalpha():
        natija[belgi] = natija.get(belgi,0)+1

print(natija)