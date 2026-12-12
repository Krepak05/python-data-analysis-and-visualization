import numpy as np

def data_reader(filename):
    data = np.loadtxt(filename, delimiter=",", comments='#', skiprows=1, dtype=str)
    return data

data = data_reader("data.csv")

filiale = data[:, 0]
umsatz_heute = data[:, 1].astype(float)
umsatz_durchschnitt = data[:, 2].astype(float)
umsatz_jahr = data[:, 3].astype(float)
gestohlene_artikel_jahr = data[:, 4].astype(float)
abgeschriebene_artikel_heute = data[:, 5].astype(float)
abgeschriebene_artikel_durchschnitt = data[:, 6].astype(float)

print(filiale,umsatz_heute,umsatz_durchschnitt,umsatz_jahr,gestohlene_artikel_jahr,abgeschriebene_artikel_heute,abgeschriebene_artikel_durchschnitt)