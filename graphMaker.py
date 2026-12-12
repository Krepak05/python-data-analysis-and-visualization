import numpy as np
import matplotlib.pyplot as plt
from dataReader import filiale,umsatz_heute,umsatz_durchschnitt,umsatz_jahr,gestohlene_artikel_jahr,abgeschriebene_artikel_heute,abgeschriebene_artikel_durchschnitt

def umsatz_graph(filiale_var, umsatz, umsatz_durchschnitt_var):

    umsatz_plus = []
    umsatz_minus = []

    for umsatzHeuteValue, umsatzDurchschnittValue in zip(umsatz, umsatz_durchschnitt_var):
        if umsatzHeuteValue > umsatzDurchschnittValue:
            umsatz_plus.append(umsatzHeuteValue)           
        elif umsatzHeuteValue < umsatzDurchschnittValue:
            umsatz_minus.append(umsatzHeuteValue)
        else:
            umsatz_minus.append(0) 
            umsatz_plus.append(0)

    plt.figure()
    plt.gca().set_axisbelow(True)
    plt.grid(True)
    plt.bar(filiale_var, umsatz_plus, label="Heutiger Umsatz über dem Durchschnitt", color="green")
    plt.bar(filiale_var, umsatz_durchschnitt_var, label="Durchschnittlicher Umsatz", color="blue")
    plt.bar(filiale_var, umsatz_minus, label="Heutiger Umsatz unter dem Durchschnitt", color="red")
    plt.xlabel("Filiale")
    plt.ylabel("Umsatz in EUR")
    plt.title("Heutiger Umsatz pro Filiale")
    plt.legend()
    plt.tight_layout()
    plt.savefig("umsatz_graph.png")
    plt.show()
    plt.close()

def gestohlene_artikel_graph(filiale, gestohlene_artikel_jahr_var):

    gesamt_gestohlene_artikel_jahr = np.sum(gestohlene_artikel_jahr_var)

    plt.figure()
    plt.gca().set_axisbelow(True)
    plt.grid(True)
    plt.pie(gestohlene_artikel_jahr_var, radius=3, center=(4, 4), wedgeprops={"linewidth": 1, "edgecolor": "white"}, frame=True)
    plt.legend(
        filiale,
        title="Filialen",
        loc="center left",
        bbox_to_anchor=(1, 0.5)
    )
    plt.title(
        f"Gestohlene Artikel pro Jahr\nGesamt: {gesamt_gestohlene_artikel_jahr} Artikel"
    )
    plt.tight_layout()
    plt.savefig("gesamt_gestohlene_artikel_jahr_grafik.png")    
    plt.show()
    plt.close()

umsatz_graph(filiale, umsatz_heute, umsatz_durchschnitt)
gestohlene_artikel_graph(filiale, gestohlene_artikel_jahr)