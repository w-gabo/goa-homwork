num = int(input("seikvane kodi rac ginda: "))

if num > 0:
    print("dadebiti ritkvi")
else:
    print("arkpopiti ritkvi")







    sales = [45, 50, 62, 40, 55, 90, 105]

# pirveli elemenmti (orsabatiws)
print("orasabatis gAKIDVEBI:", sales[0])

# mesame elementi(otxsabati)
print("oorsabatis gakvidebi:", sales[2])

#bolo indeqsi
print("kviris bolo gayvvida:", sales[-1])

#xutsabatis gakvida
sales[3] = 48

# ganaxlebu;li sisiis dabetva
print("ganaxlebuli elementi", sales)




ratings = [8.5, 7.2, 9.0, 6.8, 9.5]
#mmeore filmis reitttingi
print(ratings[1])

# meotzre fiklmis reitisngi
print(ratings[3])

# bolo filmid reitingi
print(ratings[-1])

# mesame filmis reitingis ganaxleba
ratings[2] = 9.3

# gansaxlebadi siis dabedtva
print(ratings)