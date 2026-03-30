punkte = [30, 50, 80]
labels = [0, 1, 1]
gewicht = 3.0
bias = -20


for punkt, label in zip(punkte, labels):            # damit gehe ich Sachen wirklich gleichzeitig durch, also perfekt für Vergleiche
    altes_gewicht = gewicht
    score = gewicht * punkt + bias 
    if score >= 0: 
        vorhersage = 1 
    else: 
        vorhersage = 0  
    fehler = label - vorhersage
    neues_gewicht = gewicht + fehler * 0.1
    gewicht = neues_gewicht
    print("Punktzahl: ", punkt)
    print("Vorhersage: ", vorhersage)
    print("Richtige Antwort: ", label)
    print("Fehler: ", fehler)
    print("altes Gewicht: ", altes_gewicht)
    print("aktualisiertes Gewicht: ", gewicht)