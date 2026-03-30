punkte = [30, 50, 80]
labels = [0, 1, 1]
gewicht = 3.0
bias = -20

# while würde auch gehen, ist aber eine Zeile mehr, da man dann erstmal Runde initialisieren müsste 
for runde in range(5):                  # geht von 0 bis 4
    print("Rundenanzahl: ", runde)
    for punkt, label in zip(punkte, labels):
         altes_gewicht = gewicht
         score = gewicht * punkt + bias 
         if score >= 0: 
            vorhersage = 1 
         else: 
            vorhersage = 0  
         fehler = label - vorhersage
         neues_gewicht = gewicht + fehler * 0.1
         gewicht = neues_gewicht
         print("Aktueller Punkt ", punkt)
         print("Aktuelles Gewicht: ", gewicht)
    
    # Variablen behalten immer den letzten Wert nach einer Schleife
    # wenn man also print nicht innerhalb der inneren Schleife setzt bekommt, man nur das Gewicht für den letzten Wert
    