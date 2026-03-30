Gewicht = 1.0
Bias = -50
Punkte = int(input("Gebe deine Punktzahl ein: "))
Score = Gewicht * Punkte + Bias

if Score >= 0:
    print("Du hast bestanden!")
else:
    print("Du hast nicht bestanden!")

print("Score:", Score)