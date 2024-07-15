# Deep Dive Questions
deepdive_questions = {
    "task1": {
        "questions": [
            {
                "template": "Was bedeutet % (Modulo)?",
                "type": "single_choice",
                "correct_answer": "a) {V1}",
                "wrong_answers": [
                    "b) {V2}",
                    "c) {V3}",
                    "d) {V4}"
                ],
                "variables": {
                    "V1": [
                        "Rest einer Division",
                        "Restwert einer Berechnung",
                        "Ergebnis der Modulo-Operation"
                    ],
                    "V2": [
                        "Division",
                        "Teilung",
                        "Quotient einer Division"
                    ],
                    "V3": [
                        "Multiplikation",
                        "Produkt",
                        "Faktor"
                    ],
                    "V4": [
                        "Potenzierung",
                        "Exponent",
                        "Potenz"
                    ]
                }
            },
            {
                "template": "Angenommen, {V1} in deiner Lösung ist 2. Was passiert, wenn in der ersten if Abfrage (2 % 2 == 1) und in der elif Abfrage (2 % 2 == 0) steht?",
                "type": "freitext",
                "answer": "Der Code bleibt funktional gleich, da die Bedingungen lediglich vertauscht werden. if prüft auf ungerade Zahlen und elif auf gerade Zahlen.",
                "variables": {
                    "V1": ["die Zahl", "die Nummer", "der Wert"]
                }
            },
            {
                "template": "Als was fungiert die Variable `Zahl`?",
                "type": "freitext",
                "answer": "`Zahl` fungiert als Eingabevariable, die überprüft wird, ob sie gerade oder ungerade ist."
            },
            {
                "template": "In welchem Fall könnte der Fehler 'Fehler! Hast du eine Zahl eingegeben?' ausgegeben werden?",
                "type": "single_choice",
                "correct_answer": "d) Sowohl a als auch b sind korrekt.",
                "wrong_answers": [
                    "a) {V1}",
                    "b) {V2}",
                    "c) {V3}"
                ],
                "variables": {
                    "V1": [
                        "Wenn die eingegebene Zahl keine ganze Zahl ist (z.B. eine Kommazahl).",
                        "Wenn die eingegebene Zahl eine Zeichenkette ist.",
                        "Wenn die eingegebene Zahl eine leere Zeichenkette ist."
                    ],
                    "V2": [
                        "Wenn keine Zahl eingegeben wird.",
                        "Wenn die Zahl fehlt.",
                        "Wenn der Benutzer nichts eingibt."
                    ],
                    "V3": [
                        "Wenn die Zahl negativ ist.",
                        "Wenn die Zahl null ist.",
                        "Wenn die Zahl ein großes Format hat."
                    ]
                }
            },
            {
                "template": "Fülle die Lücken im folgenden Text aus, um den Ablauf des Codes zu erklären: Der Code prüft, ob {V1} gerade oder ungerade ist. Wenn die {V1} durch {V2} ohne Rest teilbar ist, wird sie als gerade Zahl erkannt. Andernfalls wird sie als {V3} erkannt.",
                "type": "cloze",
                "answers": {
                    "V1": ["die eingegebene Zahl", "die eingegebene Nummer", "der eingegebene Wert"],
                    "V2": ["2", "zwei"],
                    "V3": ["ungerade", "nicht gerade"]
                }
            }
            # Weitere Feedbackfragen können hier hinzugefügt werden
        ]
    },
    "task2": {
        "questions": [
            {
                "template": "Was macht das Listenverständnis in Python?",
                "type": "single_choice",
                "correct_answer": "a) {V1}",
                "wrong_answers": ["b) {V2}", "c) {V3}", "d) {V4}"],
                "variables": {
                    "V1": [
                        "Erstellt eine neue Liste durch Iteration über ein bestehendes Iterable.",
                        "Erstellt eine neue Liste durch Auswahl bestimmter Elemente aus einem bestehenden Iterable.",
                        "Erstellt eine neue Liste durch Filtern eines bestehenden Iterables."
                    ],
                    "V2": [
                        "Erstellt eine neue Liste durch Hinzufügen von Elementen.",
                        "Erstellt eine neue Liste durch Duplizieren der Elemente.",
                        "Erstellt eine neue Liste durch das Umkehren der Reihenfolge der Elemente."
                    ],
                    "V3": [
                        "Erstellt eine neue Liste durch Sortieren einer bestehenden Liste.",
                        "Erstellt eine neue Liste durch Entfernen von Elementen.",
                        "Erstellt eine neue Liste durch das Zusammenfügen mehrerer Listen."
                    ],
                    "V4": [
                        "Erstellt eine neue Liste durch Löschen von Elementen.",
                        "Erstellt eine neue Liste durch Teilen der Liste in kleinere Teile.",
                        "Erstellt eine neue Liste durch das Ersetzen von Elementen."
                    ]
                }
            },
            {
                "template": "Was passiert, wenn `if x % 2 != 0` anstelle von `if x % 2 == 0` verwendet wird?",
                "type": "freitext",
                "answer": "Die Liste `gerade_zahlen` wird nur die ungeraden Zahlen aus der ursprünglichen Liste `zahlen` enthalten."
            },
            {
                "template": "Wie könnte man die Aufgabe lösen, wenn man kein Listenverständnis verwenden möchte?",
                "type": "freitext",
                "answer": "gerade_zahlen = []\nfor x in zahlen:\n    if x % 2 == 0:\n        gerade_zahlen.append(x)"
            },
            {
                "template": "In welchem Fall könnte die Liste `gerade_zahlen` leer sein?",
                "type": "multiple_choice",
                "correct_answer": ["b) {V2}", "d) {V4}"],
                "wrong_answers": [
                    "a) {V1}",
                    "c) {V3}"
                ],
                "variables": {
                    "V1": [
                        "Wenn `zahlen` nur eine Zahl enthält.",
                        "Wenn alle Zahlen in `zahlen` größer als 10 sind.",
                        "Wenn alle Zahlen in `zahlen` negativ sind."
                    ],
                    "V2": [
                        "Wenn `zahlen` leer ist.",
                        "Wenn alle Zahlen in `zahlen` ungerade sind.",
                        "Wenn `zahlen` nicht definiert ist."
                    ],
                    "V3": [
                        "Wenn alle Zahlen in `zahlen` gerade sind.",
                        "Wenn `zahlen` nur durch 3 teilbare Zahlen enthält.",
                        "Wenn `zahlen` nur durch 5 teilbare Zahlen enthält."
                    ],
                    "V4": [
                        "Wenn alle Zahlen in `zahlen` Primzahlen sind und keine dieser Primzahlen 2 ist.",
                        "Wenn alle Zahlen in `zahlen` durch 7 teilbar sind und keine davon gerade ist.",
                        "Wenn alle Zahlen in `zahlen` von einer anderen Liste stammen, die nur ungerade Zahlen enthält."
                    ]
                }
            },
            {
                "template": "Fülle die Lücken im folgenden Text aus: Der Code verwendet das Listenverständnis, um nur die {V1} Zahlen aus der Liste `zahlen` zu filtern und sie in der Liste `gerade_zahlen` zu speichern. Dies wird erreicht, indem überprüft wird, ob eine Zahl durch {V2} teilbar ist.",
                "type": "cloze",
                "answers": {
                    "V1": ["geraden", "ungeraden"],
                    "V2": ["2", "zwei"]
                }
            }
            # Weitere Feedbackfragen können hier hinzugefügt werden
        ]
    },
    "task3": {
        "questions": [
            {
                "template": "Was macht die `range` Funktion in Python?",
                "type": "single_choice",
                "correct_answer": "d) {V4}",
                "wrong_answers": [
                    "b) {V2}",
                    "c) {V3}",
                    "a) {V1}"
                ],
                "variables": {
                    "V4": [
                        "Generiert ein Iterable von Zahlen.",
                        "Generiert eine Sequenz von Zahlen.",
                        "Generiert eine Folge von Zahlen."
                    ],
                    "V2": [
                        "Generiert eine Liste von Zahlen.",
                        "Generiert eine Reihe von Zahlen.",
                        "Generiert eine Abfolge von Zahlen."
                    ],
                    "V3": [
                        "Generiert einen String von Zahlen.",
                        "Generiert eine Verkettung von Zahlen.",
                        "Generiert eine Zeichenkette von Zahlen."
                    ],
                    "V1": [
                        "Generiert ein Dictionary von Zahlen.",
                        "Generiert ein Wörterbuch von Zahlen.",
                        "Generiert eine Zuordnung von Zahlen."
                    ]
                }
            },
            {
                "template": "Was passiert, wenn `range(1, 101)` anstelle von `range(1, 100)` verwendet wird?",
                "type": "single_choice",
                "correct_answer": "c) Die Summe wird korrekt berechnet, da `range(1, 101)` die Zahlen von 1 bis 100 umfasst.",
                "wrong_answers": [
                    "a) Die Summe wird nicht korrekt berechnet, da `range(1, 101)` die Zahlen von 1 bis 101 umfasst.",
                    "b) Der Code wird einen Fehler werfen, weil `range(1, 101)` eine ungültige Syntax ist.",
                    "d) Die Summe wird korrekt berechnet, da `range(1, 100)` die Zahlen von 1 bis 99 umfasst."
                ]
            },
            {
                "template": "Wie könnte man die Aufgabe mit einer List Comprehension lösen?",
                "type": "freitext",
                "answer": "summe = sum([i for i in range(1, 101)])\nprint(summe)"
            },
            {
                "template": "In welchem Fall könnte die Variable `summe` 0 bleiben?",
                "type": "single_choice",
                "correct_answer": "d) Sowohl a als auch b sind korrekt.",
                "wrong_answers": [
                    "a) {V1}",
                    "b) {V2}",
                    "c) {V3}"
                ],
                "variables": {
                    "V1": [
                        "Wenn der Startwert der `range` Funktion größer ist als der Endwert.",
                        "Wenn die `range` Funktion falsch verwendet wird.",
                        "Wenn keine Schleife verwendet wird.",
                        
                    ],
                    "V2": [
                        "Wenn `range(0, 0)` verwendet wird.",
                        "Wenn die Schleife nicht korrekt iteriert.",
                        "Wenn die `range` Funktion keine Werte enthält."
                    ],
                    "V3": [
                        "Wenn die `range` Funktion negative Werte enthält.",
                        "Wenn die `range` Funktion nur einen Wert enthält.",
                        "Wenn die range Funktion positive Werte enthält."
                    ]
                }
            },
            {
                "template": "Fülle die Lücken im folgenden Text aus, um zu erklären, wie der Code die Summe der Zahlen berechnet: Der Code verwendet eine Schleife, die von {V1} bis {V2} läuft. Innerhalb der Schleife wird jede Zahl zur Variablen {V3} addiert. Am Ende enthält die Variable {V3} die Summe aller Zahlen von {V1} bis {V2} .",
                "type": "cloze",
                "answers": {
                    "V1": ["1", "eins"],
                    "V2": ["100", "einhundert"],
                    "V3": ["summe", "total"]
                }
            }
            # Weitere Feedbackfragen können hier hinzugefügt werden
        ]
    },
    "task4": {
        "questions": [
            {
                "template": "Was macht die `split` Funktion in Python?",
                "type": "single_choice",
                "correct_answer": "c) {V3}",
                "wrong_answers": [
                    "b) {V2}",
                    "a) {V1}",
                    "d) {V4}"
                ],
                "variables": {
                    "V3": [
                        "Trennt einen String in eine Liste von Teilstrings basierend auf einem Trennzeichen.",
                        "Teilt einen String in mehrere Teilstrings auf.",
                        "Zerlegt einen String in einzelne Wörter."
                    ],
                    "V2": [
                        "Fügt mehrere Strings zu einem zusammen.",
                        "Verbindet mehrere Strings zu einem.",
                        "Kombiniert mehrere Strings zu einem."
                    ],
                    "V1": [
                        "Sortiert die Wörter in einem String.",
                        "Ordnet die Wörter in einem String neu an.",
                        "Sortiert die Elemente in einem String."
                    ],
                    "V4": [
                        "Entfernt ein bestimmtes Zeichen aus einem String.",
                        "Löscht ein bestimmtes Zeichen aus einem String.",
                        "Entfernt alle Instanzen eines Zeichens aus einem String."
                    ]
                }
            },
            {
                "template": "Was passiert, wenn `text.split(' ')` anstelle von `text.split()` verwendet wird?",
                "type": "single_choice",
                "correct_answer": "d) {V4}",
                "wrong_answers": [
                    "a) {V1}",
                    "b) {V2}",
                    "c) {V3}"
                ],
                "variables": {
                    "V1": [
                        "Die Funktionalität bleibt gleich, da der Standardwert von `split` ein Leerzeichen ist.",
                        "Die Funktionalität bleibt gleich, da `split` standardmäßig nach Leerzeichen trennt.",
                        "Es gibt keinen Unterschied, da `split()` standardmäßig nach Leerzeichen trennt."
                    ],
                    "V2": [
                        "Der String wird in einzelne Zeichen aufgeteilt.",
                        "Der String wird in einzelne Buchstaben aufgeteilt.",
                        "Der String wird in einzelne Symbole aufgeteilt."
                    ],
                    "V3": [
                        "Der String wird in ganze Sätze aufgeteilt.",
                        "Der String wird in Absätze aufgeteilt.",
                        "Der String wird in Textblöcke aufgeteilt."
                    ],
                    "V4": [
                        "Der String wird in einzelne Wörter aufgeteilt.",
                        "Der String wird in Begriffe aufgeteilt.",
                        "Der String wird in Teile aufgeteilt."
                    ]
                }
            },
            {
                "template": "Wie könnte man die Anzahl der Wörter ohne die `split` Methode zählen?",
                "type": "freitext",
                "answer": "anzahl_woerter = 0\nin_wort = False\nfor char in text:\n    if char.isspace():\n        in_wort = False\n    elif not in_wort:\n        in_wort = True\n        anzahl_woerter += 1\n\nprint(anzahl_woerter)"
            },
            {
                "template": "In welchem Fall könnte `anzahl_woerter` 1 sein, auch wenn der String mehrere Wörter enthält?",
                "type": "multiple_choice",
                "correct_answer": ["a) {V1}","d) {V4}"],
                "wrong_answers": [

                    "b) {V2}",
                    "c) {V3}"
                ],
                "variables": {
                    "V1": [
                        "Wenn der String keine Leerzeichen enthält.",
                        "Wenn der String aus durch Kommata getrennten Wörtern besteht.",
                        "Wenn der String keine Leerzeichen enthält, sondern andere Trennzeichen verwendet."
                    ],
                    "V2": [
                        "Wenn der String nur ein Wort enthält.",
                        "Wenn der String nur Sonderzeichen enthält.",
                        "Wenn der String leer ist."
                    ],
                    "V3": [
                        "Wenn der String aus Zahlen besteht.",
                        "Wenn der String durch Leerzeichen getrennte Sonderzeichen enthält.",
                        "Wenn der String durch Tabs getrennte Wörter enthält."
                    ],
                    "V4": [
                        "Wenn das Trennzeichen falsch gewählt ist.",
                        "Wenn der String durch Semikolons getrennte Wörter enthält.",
                        "Wenn der String durch Bindestriche getrennte Wörter enthält."
                    ]
                }
            },
            {
                "template": "Fülle die Lücken im folgenden Text aus, um zu erklären, wie der Code die Anzahl der Wörter berechnet: Der Code verwendet die `split`-Funktion, um den String in {V1} zu teilen. Anschließend wird die Länge der resultierenden Liste mit `len()` berechnet, um die {V2} zu ermitteln.",
                "type": "cloze",
                "answers": {
                    "V1": ["Wörter", "Teile"],
                    "V2": ["Anzahl der Wörter", "Anzahl der Teile"]
                }
            }
            # Weitere Feedbackfragen können hier hinzugefügt werden
        ]
    },
    "task5": {
        "questions": [
            {
                "template": "Was ist die Fibonacci-Folge?",
                "type": "single_choice",
                "correct_answer": "b) {V2}",
                "wrong_answers": [
                    "a) {V1}",
                    "c) {V3}",
                    "d) {V4}"
                ],
                "variables": {
                    "V2": [
                        "Eine Zahlenfolge, bei der jede Zahl die Summe der beiden vorhergehenden ist.",
                        "Eine Zahlenfolge, bei der jede Zahl die Summe der letzten zwei Zahlen ist."
                    ],
                    "V1": [
                        "Eine Zahlenfolge, bei der jede Zahl das Produkt der beiden vorhergehenden ist.",
                        "Eine Zahlenfolge, bei der jede Zahl das Produkt der letzten drei Zahlen ist.",
                        "Eine Zahlenfolge, bei der jede Zahl das Produkt der vorhergehenden und der nächsten Zahl ist."
                    ],
                    "V3": [
                        "Eine Zahlenfolge, bei der jede Zahl die Differenz der beiden vorhergehenden ist.",
                        "Eine Zahlenfolge, bei der jede Zahl die Differenz der letzten drei Zahlen ist.",
                        "Eine Zahlenfolge, bei der jede Zahl die Differenz der vorhergehenden und der nächsten Zahl ist."
                    ],
                    "V4": [
                        "Eine Zahlenfolge, bei der jede Zahl der Quotient der beiden vorhergehenden ist.",
                        "Eine Zahlenfolge, bei der jede Zahl der Quotient der letzten drei Zahlen ist.",
                        "Eine Zahlenfolge, bei der jede Zahl der Quotient der vorhergehenden und der nächsten Zahl ist."
                    ]
                }
            },
            {
                "template": "Was passiert, wenn `n = 1` gesetzt wird?",
                "type": "freitext",
                "answer": "Die Ausgabe wird `[0]` sein, da nur die erste Zahl der Fibonacci-Folge berechnet wird."
            },
            {
                "template": "Wie könnte man die Aufgabe mit einer rekursiven Funktion lösen?",
                "type": "freitext",
                "answer": "def fibonacci(n):\n    if n <= 0:\n        return []\n    elif n == 1:\n        return [0]\n    elif n == 2:\n        return [0, 1]\n    else:\n        seq = fibonacci(n-1)\n        seq.append(seq[-1] + seq[-2])\n        return seq\n\nprint(fibonacci(10))"
            },
            {
                "template": "In welchem Fall könnte die Fibonacci-Folge endlos weitergehen?",
                "type": "single_choice",
                "correct_answer": "a) {V1}",
                "wrong_answers": [
                    "b) {V2}",
                    "c) {V3}",
                    "d) {V4}"
                ],
                "variables": {
                    "V1": [
                        "Wenn keine Begrenzung für `n` gesetzt wird."
                        "Wenn `n` unendlich ist.",
                        "Wenn `n` nicht gesetzt wird."
                    ],
                    "V2": [
                        "Wenn `n` negativ ist.",
                        "Wenn `n` null ist.",
                        "Wenn `n` eins ist."
                    ],
                    "V3": [
                        "Wenn `n` auf einen sehr hohen Wert gesetzt wird.",
                        "Wenn `n` auf einen sehr kleinen Wert gesetzt wird.",
                        "Wenn `n` auf null gesetzt wird."
                    ],
                    "V4": [
                        "Wenn `n` ein beliebiger Wert ist.",
                        "Wenn n eine gerade Zahl ist.",
                        "Wenn n eine Primzahl ist."
                    ]
                }
            },
            {
                "template": "Fülle die Lücken im folgenden Text aus, um zu erklären, wie der Code die Fibonacci-Folge berechnet: Der Code startet mit den Zahlen {V1} und {V2} . Für jedes weitere Element der Sequenz wird die Summe der beiden vorhergehenden Zahlen berechnet, was durch den Ausdruck {V3} + {V4} erreicht wird.",
                "type": "cloze",
                "answers": {
                    "V1": ["0", "null"],
                    "V2": ["1", "eins"],
                    "V3": ["fibonacci[i-1]", "fibonacci[i-1]"],
                    "V4": ["fibonacci[i-2]", "fibonacci[i-2]"]
                }
            }
            # Weitere Feedbackfragen können hier hinzugefügt werden
        ]
    }
}
