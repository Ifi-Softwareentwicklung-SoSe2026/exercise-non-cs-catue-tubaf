import matplotlib
matplotlib.use('Agg') 
# matplotlib ist im nicht interactiven Modus, um Probleme mit der Anzeige zu vermeiden

############################################
# hier weitere imports:
############################################


############################################
# hier könnten weitere Funktionen definiert werden, z.B. für die interaktive 
# Abfrage der Dichte
############################################
def read_data():
    #ID, Name, Dichte (g/cm3), Tiefe (m)
    data = [
    (101, "Granit_A1", 2.7, 150.5),
    (102, "Kalkstein_B2", 2.4, 80.2),
    (103, "Basalt_C3", 3.0, 200.0),
    (104, "Sandstein_D4", 2.2, 50.0),
    (105, "Schiefer_E5", 2.8, 120.3),
    (106, "Gneis_F6", 2.9, 180.7),
    (107, "Quarzit_G7", 2.6, 90.1),
    (108, "Tonstein_H8", 2.1, 40.5),
    (109, "Marmor_I9", 2.5, 110.0),
    (110, "Konglomerat_J10", 2.3, 70.2)
]
    return data

def main():
    print("Willkommen zum Dichteanalyse-Programm!")
    # Schritt 1: Dateninitialisierung
    proben = read_data()

    # Schritt 2: Durchschnittliche Dichte berechnen
    import numpy as np
    dichten = []
    for datensatz_dichten in proben:
        dichte_werte = datensatz_dichten[2]
        dichten.append(dichte_werte)
    durchschnitt_dichten = np.mean(dichten)
    print(f"Durschnitt der Dichten: {durchschnitt_dichten:.2f} g/cm3")

    # Schritt 3: Bubble Sort anwenden
   # n = len(proben)
    #for i in range(n):      #äußere Schleife, wie oft liste durchlaufen
     #   for j in range(0, n - i - 1):       #innere schleife, wandert von links nach rechts durch list
      #      if proben[j][2] + [1][2]:       # Vergleich der Dichten von zwei Nachbarn
       #         proben[j], proben[j + 1] = proben[j + 1], proben[j]

    # Schritt 4: Sortierte Proben ausgeben

    # Schritt 5: Visualisierung der Dichteverteilung

    # Schritt 6: Interaktive Abfrage der Dichte

if __name__ == "__main__":
    main()

