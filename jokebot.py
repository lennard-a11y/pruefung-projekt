witze = [
    "Warum können Geister so schlecht lügen? Weil man durch sie hindruch sieht!",
    "Was sagt ein Bauer wenn er seinen Traktor verliert? Wo ist mein Traktor?",
    "Warum nehmen Vampire kein Aspirin? Weil sie keine Schmerzmittel vertrafen - nur Aderlass!"
]

def zeige_witz(nummer):
    print(witze[nummer])

nummer = 0
antwort = "ja"

while antwort == "ja":
    zeige_witz(nummer)
    nummer = (nummer + 1) %len(witze)
    antwort = input("Willst du noch einen Witz hören? (ja/nein) ")