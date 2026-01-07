import math as mt

print("Calcule des solutions d'un polynome du second degré (ax² + bx + c = 0)")
print("Entrez les valeurs de a, b et c")
a = float(input(" a : ").replace(",", "."))
b = float(input(" b : ").replace(",", "."))
c = float(input(" c : ").replace(",", "."))

if a == 0:
    print("Erreur a = 0 n'est pas un polynome du second degré.")
else:
    delta = b**2 - (4 * a * c)
    print("On calcule ∆ = b² - 4ac")
    print(f"∆ = {delta}")

eps = 1e-12

if abs(delta) < 0:
    print("Si ∆ = 0 l'équation admet une solution double. x = -b/2a")
    x = (-b)/(2*a)
    print(f"On a donc x = {x}")
elif delta > 0:
    print("Si ∆ > 0 l'équation admet deux solutions dans les réels. x1 = (-b - √∆)/(2a) et x2 = (-b + √∆)/(2a)")
    racine = mt.sqrt(delta)
    x1 = (-b - racine) / (2 * a)
    x2 = (-b + racine) / (2 * a)
    print(f"On a donc x1 = {x1} et x2 = {x2}")
else:
    print("Si ∆ < 0 l'équation n'admet pas de solution dans les réels")
