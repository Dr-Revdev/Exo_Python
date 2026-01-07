import numpy as np
import matplotlib.pyplot as plt
import math as mt

# échantillon de taille n
n = 200

# Liste des x et calcule de la fonction f(x) = x*cos(2x)*cos(3x) pour chaque x de l'échantillon ici x = [0, 7] avec n points
X = np.linspace(0, 7.0, n)
Y = X * np.cos(2 * X) * np.cos(3 * X)

# Calcule de la dérivée approchée pour chaque x
DY = np.zeros(n)
DY[0] = (Y[1] - Y[0])/(X[1] - X[0])
DY[n - 1] = (Y[n - 1] - Y[n - 2])/(X[n - 1] - X[n - 2])
for i in range(1, n - 1):
    DY[i] = (Y[i + 1] - Y[i - 1])/(X[i + 1] - X[i - 1])

# Trouve le dernier maximum local
for i in range(0, n - 1):
    if DY[i] > 0 and DY[i + 1] < 0:
        k = i

# Estimation du x max et calcule de f(x max)
xMax = X[k] + (X[k+1] - X[k]) * (-DY[k]/(DY[k + 1] - DY[k]))
FxMax = xMax * mt.cos(2 * xMax) * mt.cos(3 * xMax)

print("xMax = ", xMax, "f(xMax) =", FxMax)

# Tracer de la fonction f(x)
plt.plot(X, Y, label="f(x)")
plt.scatter([xMax], [FxMax], label="maximum local", zorder=3)
plt.axvline(xMax, linewidth=1, linestyle="--", label="xMax")
plt.annotate(f"xMax={xMax:.4f}\nfMax={FxMax:.4f}", (xMax, FxMax))
plt.axhline(0.0, linewidth=1, label="y=0")
plt.title("f(x) = x.cos(2x).cos(3x)")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.grid(True)
plt.legend()

# Tracer de la dérivée approchée
plt.figure()
plt.plot(X, DY, label="DY (dérivée approchée)")
plt.axhline(0.0, linewidth=1, label="y=0")
plt.title("DY")
plt.xlabel("x")
plt.ylabel("DY")
plt.grid(True)
plt.legend()

# Affichages
plt.show()
        
