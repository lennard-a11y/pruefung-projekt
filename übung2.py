einkaufsliste = []

def liste_anzeigen():
    if len(einkaufsliste) == 0:
        print("Die Liste ist leer.")
    else:
        zähler = 1
        for artikel in einkaufsliste:
            print(str(zähler) + ". " + artikel)
            zähler = zähler + 1

print("Willkommen zum Einkaufslisten-Manager!")

auswahl = ""

while auswahl != "3":
    print("Was möchtest du tun?")
    print("1 - Artikel hinzufügen")
    print("2 - Liste anzeigen")
    print("3 - Beenden")
    auswahl = input("Deine Wahl: ")

    if auswahl == "1":
        artikel = input("Welchen Artikel möchtest du hinzufügen? ")
        einkaufsliste.append(artikel)
    elif auswahl == "2":
        liste_anzeigen()
    elif auswahl == "3":
        print("Auf Wiedersehen!")
    else:
        print("Ungültige Eingabe. Bitte 1, 2 oder 3 eingeben.")