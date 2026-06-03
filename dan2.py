# Dan 2 - Python osnove

# Spremenljivke
ime = "Nejc"
starost = 18
visina = 1.75

print("Ime:", ime)
print("Starost:", starost)
print("Visina:", visina)
# Pogoji (if/else)
if starost >= 18:
    print("Si polnoleten")
else:
    print("Nisi polnoleten")

# Zanka
for i in range(5):
    print("Ponovitev:", i)
    # Funkcije
def pozdravi(ime):
    return "Zdravo, " + ime + "!"

def sestej(a, b):
    return a + b

print(pozdravi("Nejc"))
# Seznam
besede = ["AI", "SaaS", "Python", "startup"]
for beseda in besede:
    print(beseda)

# Slovar (kot JSON)
user = {
    "ime": "Nejc",
    "plan": "pro",
    "krediti": 100
}
print(user["ime"])
print(user["plan"])