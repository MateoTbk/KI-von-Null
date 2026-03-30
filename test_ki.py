zahlen = [30, 50, 80]
gewicht = 1.0
bias = -50

for zahl in zahlen:
    score = gewicht * zahl + bias
    if score >= 0:
        print("Du hast bestanden! Dein Score ist: ", score)
    else:
        print("Du hast nicht bestanden! Dein Score ist: ", score)
        
