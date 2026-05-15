import matplotlib.pyplot as plt

# Läs in data från fil
with open("cmake-build-debug/data.txt", "r") as f:
    lines = f.readlines()[1:] # Hoppa över rubrikraden
    data = [line.strip().split() for line in lines]

# Extrahera kolumner till listor
N = [int(row[0]) for row in data]
T = [float(row[1]) for row in data]
Stdev = [float(row[2]) for row in data]
Samples = [int(row[3]) for row in data]

# Skapa en linjediagram
plt.plot(N, T, 'o-')

# Sätt titel och axelbeskrivningar
plt.title("Bubble Sort")
plt.xlabel("N")
plt.ylabel("T [ms]")

# Visa diagrammet
plt.show()
