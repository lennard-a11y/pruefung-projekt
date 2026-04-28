name = input(" Wie heisst du")
alter = int(input("Wie alt bist du?"))

# Ausgabe
if alter < 18:
    print("Hallo" + name + " , du bist noch ein Kind")
elif alter >= 18 and alter <= 65:
    print("Hallo " + name + ", du bist im Erwachsenenalter")
else:
    print("Hallo " + name + " du bist im Rentenalter")
