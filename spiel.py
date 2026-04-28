geheimzahl = 7
tipp = int(input("Rate eine Zahl zwsichen 1 und 10"))
if tipp == geheimzahl:
    print("Du hast gewonnen")
elif tipp < geheimzahl:
    print("zu niedrig")
else:
    print("zu hoch")