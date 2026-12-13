import numpy as np
import matplotlib.pyplot as plt
from dataReader import filiale,umsatz_heute,umsatz_durchschnitt,umsatz_jahr,gestohlene_artikel_jahr,abgeschriebene_artikel_heute,abgeschriebene_artikel_durchschnitt

def umsatz_graph(filiale_var, umsatz, umsatz_durchschnitt_var):

    umsatz_plus = []
    umsatz_minus = []

    for umsatzHeuteValue, umsatzDurchschnittValue in zip(umsatz, umsatz_durchschnitt_var):
        if umsatzHeuteValue > umsatzDurchschnittValue:
            umsatz_plus.append(umsatzHeuteValue)
            umsatz_minus.append(0)           
        elif umsatzHeuteValue < umsatzDurchschnittValue:
            umsatz_minus.append(umsatzHeuteValue)
            umsatz_plus.append(0)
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

def abgeschriebene_artikel_heute_funktion(filiale_var, abgeschriebene_var, abgeshriebene_d_var):

    plus = []
    minus = []

    for avValue, advValue in zip(abgeschriebene_var, abgeshriebene_d_var):
        if avValue > advValue:
            plus.append(avValue)
            minus.append(0)
        elif avValue < advValue:
            minus.append(avValue)
            plus.append(0)
        else:
            plus.append(0)
            minus.append(0)

    
    plt.figure()
    plt.grid(True)
    plt.gca().set_axisbelow(True)
    plt.bar(filiale_var, plus, color="red", label="Über dem Tagesdurchschnitt")
    plt.bar(filiale_var, abgeshriebene_d_var, color="blue", label="Tagesdurchschnitt")
    plt.bar(filiale_var, minus, color="green", label="Unter dem Tagesdurchschnitt")
    plt.xlabel("Filiale")
    plt.ylabel("Anzahl der abgeschriebenen Artikel")
    plt.title("Heute abgeschriebene Artikel im Vergleich zum Tagesdurchschnitt")
    plt.legend()
    plt.savefig("abgeschriebene_artikel_tagesvergleich.png")
    plt.show()
    plt.close()

def umsatz_jahr_funktion(filiale_var, umsatz_jahr):
    plt.figure(figsize=(10, 6))
    plt.gca().set_axisbelow(True)
    plt.grid(True)

    umsatz_gesamt = f"{np.sum(umsatz_jahr):,.2f} EUR"
    

    plt.title(
            f"Anteil der Filialen am Jahresumsatz: {umsatz_gesamt} EUR", fontsize=14, fontweight='bold'
        )
    plt.pie(umsatz_jahr, radius=3, frame=True, center=(4, 4), wedgeprops={"linewidth": 1, "edgecolor": "white"})
    
    labels = [
        f"{name} ({wert:,.2f} EUR)"
        for name, wert in zip(filiale_var, umsatz_jahr)
    ]
    
    plt.legend(
        labels,
        title="Jahresumsatz pro Filiale",
        loc="center left",
        bbox_to_anchor=(1, 0.5)
    )
    plt.savefig("jahresumsatz_filialen.png")
    plt.show()
    plt.close()

umsatz_graph(filiale, umsatz_heute, umsatz_durchschnitt)
gestohlene_artikel_graph(filiale, gestohlene_artikel_jahr)
abgeschriebene_artikel_heute_funktion(filiale, abgeschriebene_artikel_heute, abgeschriebene_artikel_durchschnitt)
umsatz_jahr_funktion(filiale, umsatz_jahr)