zahlen = []

eingabe = ""

while eingabe != "stop":
    eingabe = input("Nenne mir eine Zahl (oder stop:)")
    if eingabe != "stop":
        zahlen.append(int(eingabe))

print(zahlen)
print("Die Liste hat " + str(len(zahlen)) + " Einträge")
