zahlen = [30, 50, 80]
gewichte = [0.5, 1.0, 1.5]
bias = -50

#for zahl in zahlen: 
#   for gewicht in gewichte: 
#        score = zahl * gewicht + bias 
#        if score >= 0:
#            print("Du hast bestanden! Dein Score ist: ", score, " Dein Gewicht ist: ", gewicht)
#        else:
#            print("Du hast nicht bestanden! Dein Score ist: ", score, " Dein Gewicht ist: ", gewicht)

# war gut man kann es aber besser strukturieren, also erst for schleife gewichte, innere zahlen da man dann sofort erstmal alle Gewichte in einer Reihenfolge sieht

for gewicht in gewichte: 
    print("Teste Gewicht:", gewicht)
    for zahl in zahlen: 
        score = zahl * gewicht + bias 
        if score >= 0:
            print("Du hast bestanden! Dein Score ist: ", score, " Dein Gewicht ist: ", gewicht)
        else:
            print("Du hast nicht bestanden! Dein Score ist: ", score, " Dein Gewicht ist: ", gewicht)
