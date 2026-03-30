punkte = [30, 50, 80]
labels = [0, 1, 1]
gewicht = 3.0
bias = -20

fehler_gefunden = True 

runde = 0

while fehler_gefunden == True:
    runde = runde + 1
    print("Rundenanzahl: ", runde)
    fehler_gefunden = False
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
         if fehler != 0:
             fehler_gefunden = True
         
        
         print("Aktueller Punkt ", punkt)
         print("Altes Gewicht: ", altes_gewicht)
         print("Aktuelles Gewicht: ", gewicht)
