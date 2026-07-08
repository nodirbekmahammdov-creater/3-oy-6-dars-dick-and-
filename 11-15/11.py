royxat = [3, 1, 4, 1, 5, 3, 3]
natija = {}
for son in royxat:
    if son in natija:
        natija[son] += 1
    else:
        natija[son] = 1
print(natija)