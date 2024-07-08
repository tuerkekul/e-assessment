# Deep Dive Questions
deepdive_questions = {
    "task1": {
        "questions": [
            {
                "template": "Was bedeutet % (Modulo)?",
                "type": "single_choice",
                "correct_answer": "{V1}",
                "wrong_answers": [
                    "{V2}",
                    "{V3}",
                    "{V4}"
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
                "template": "Was passiert, wenn in der ersten if Abfrage ({V1} % 2 == 1) und in der elif Abfrage ({V1} % 2 == 0) steht?",
                "type": "freitext",
                "answer": "Der Code bleibt funktional gleich, da die Bedingungen lediglich vertauscht werden. if prüft auf ungerade Zahlen und elif auf gerade Zahlen.",
                "variables": {
                    "V1": ["Zahl", "Nummer", "Wert"]
                }
            },
            {
                "template": "Als was fungiert die Variable `Zahl`?",
                "type": "freitext",
                "answer": "`Zahl` fungiert als Eingabevariable, die überprüft wird, ob sie gerade oder ungerade ist."
            },
            {
                "template": "In welchem Fall könnte der Fehler 'Fehler! Hast du eine Zahl eingegeben?' ausgegeben werden?",
                "type": "multiple_choice",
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
            # Weitere Feedbackfragen
        ]
    },
    "task2": {
        "questions": [
            {
                "template": "Was macht die Listenverständnis in Python?",
                "type": "single_choice",
                "correct_answer": "{V1}",
                "wrong_answers": ["{V2}", "{V3}", "{V4}"],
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
                "template": "Wie könnte man die Aufgabe lösen, wenn man keine Listenverständnis verwenden möchte?",
                "type": "freitext",
                "answer": "gerade_zahlen = []\nfor x in zahlen:\n    if x % 2 == 0:\n        gerade_zahlen.append(x)"
            },
            {
                "template": "In welchem Fall könnte die Liste `gerade_zahlen` leer sein?",
                "type": "multiple_choice",
                "correct_answer": "d) Sowohl a als auch b sind korrekt.",
                "wrong_answers": [
                    "a) {V1}",
                    "b) {V2}",
                    "c) {V3}"
                ],
                "variables": {
                    "V1": [
                        "Wenn alle Zahlen in `zahlen` ungerade sind.",
                        "Wenn alle Zahlen in `zahlen` größer als 10 sind.",
                        "Wenn alle Zahlen in `zahlen` negativ sind."
                    ],
                    "V2": [
                        "Wenn `zahlen` leer ist.",
                        "Wenn `zahlen` nur eine Zahl enthält.",
                        "Wenn `zahlen` nicht definiert ist."
                    ],
                    "V3": [
                        "Wenn alle Zahlen in `zahlen` gerade sind.",
                        "Wenn `zahlen` nur durch 3 teilbare Zahlen enthält.",
                        "Wenn `zahlen` nur durch 5 teilbare Zahlen enthält."
                    ]
                }
            },
            # Weitere Feedbackfragen
        ]
    },
    "task3": {
        "questions": [
            {
                "template": "Was macht die `range` Funktion in Python?",
                "type": "single_choice",
                "correct_answer": "{V1}",
                "wrong_answers": [
                    "{V2}",
                    "{V3}",
                    "{V4}"
                ],
                "variables": {
                    "V1": [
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
                    "V4": [
                        "Generiert ein Dictionary von Zahlen.",
                        "Generiert ein Wörterbuch von Zahlen.",
                        "Generiert eine Zuordnung von Zahlen."
                    ]
                }
            },
            {
                "template": "Was passiert, wenn `range(1, 101)` anstelle von `range(1, 100)` verwendet wird?",
                "type": "freitext",
                "answer": "Die Summe wird korrekt berechnet, da `range(1, 101)` die Zahlen von 1 bis 100 umfasst."
            },
            {
                "template": "Wie könnte man die Aufgabe mit einer List Comprehension lösen?",
                "type": "freitext",
                "answer": "summe = sum([i for i in range(1, 101)])\nprint(summe)"
            },
            {
                "template": "In welchem Fall könnte die Variable `summe` 0 bleiben?",
                "type": "multiple_choice",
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
                        "Wenn die `range` Funktion negative Werte enthält."
                    ],
                    "V2": [
                        "Wenn `range(0, 0)` verwendet wird.",
                        "Wenn die `range` Funktion nur einen Wert enthält.",
                        "Wenn die `range` Funktion keine Werte enthält."
                    ],
                    "V3": [
                        "Wenn keine Schleife verwendet wird.",
                        "Wenn die Schleife nicht korrekt iteriert.",
                        "Wenn die Schleife keine Werte hinzufügt."
                    ]
                }
            },
            # Weitere Feedbackfragen
        ]
    },
    "task4": {
        "questions": [
            {
                "template": "Was macht die `split` Funktion in Python?",
                "type": "single_choice",
                "correct_answer": "Trennt einen String in eine Liste von Teilstrings basierend auf einem Trennzeichen.",
                "wrong_answers": [
                    "Fügt mehrere Strings zu einem zusammen.",
                    "Sortiert die Wörter in einem String.",
                    "Entfernt ein bestimmtes Zeichen aus einem String."
                ],
                "variables": {
                    "V1": [
                        "Trennt einen String in eine Liste von Teilstrings basierend auf einem Trennzeichen.",
                        "Teilt einen String in mehrere Teilstrings auf.",
                        "Zerlegt einen String in einzelne Wörter."
                    ],
                    "V2": [
                        "Fügt mehrere Strings zu einem zusammen.",
                        "Verbindet mehrere Strings zu einem.",
                        "Kombiniert mehrere Strings zu einem."
                    ],
                    "V3": [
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
                "type": "freitext",
                "answer": "Die Funktionalität bleibt gleich, da der Standardwert von `split` ein Leerzeichen ist."
            },
            {
                "template": "Wie könnte man die Anzahl der Wörter ohne die `split` Methode zählen?",
                "type": "freitext",
                "answer": "anzahl_woerter = 0\nin_wort = False\nfor char in text:\n    if char.isspace():\n        in_wort = False\n    elif not in_wort:\n        in_wort = True\n        anzahl_woerter += 1\n\nprint(anzahl_woerter)"
            },
            {
                "template": "In welchem Fall könnte `anzahl_woerter` 1 sein, auch wenn der String mehrere Wörter enthält?",
                "type": "multiple_choice",
                "correct_answer": "d) Sowohl a als auch c sind korrekt.",
                "wrong_answers": [
                    "a) {V1}",
                    "b) {V2}",
                    "c) {V3}"
                ],
                "variables": {
                    "V1": [
                        "Wenn der String keine Leerzeichen enthält.",
                        "Wenn der String nur ein Wort enthält.",
                        "Wenn der String aus nur einem Buchstaben besteht."
                    ],
                    "V2": [
                        "Wenn der String nur ein Wort enthält.",
                        "Wenn der String nur Sonderzeichen enthält.",
                        "Wenn der String leer ist."
                    ],
                    "V3": [
                        "Wenn das Trennzeichen falsch gewählt ist.",
                        "Wenn der String nur Zahlen enthält.",
                        "Wenn der String nur Großbuchstaben enthält."
                    ]
                }
            },
            # Weitere Feedbackfragen
        ]
    },
    "task5": {
        "questions": [
            {
                "template": "Was ist die Fibonacci-Folge?",
                "type": "single_choice",
                "correct_answer": "{V1}",
                "wrong_answers": [
                    "{V2}",
                    "{V3}",
                    "{V4}"
                ],
                "variables": {
                    "V1": [
                        "Eine Zahlenfolge, bei der jede Zahl die Summe der beiden vorhergehenden ist.",
                        "Eine Zahlenfolge, bei der jede Zahl die Summe der letzten drei Zahlen ist.",
                        "Eine Zahlenfolge, bei der jede Zahl die Summe der vorhergehenden und der nächsten Zahl ist."
                    ],
                    "V2": [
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
                "type": "multiple_choice",
                "correct_answer": "d) Sowohl b als auch c sind korrekt.",
                "wrong_answers": [
                    "a) {V1}",
                    "b) {V2}",
                    "c) {V3}"
                ],
                "variables": {
                    "V1": [
                        "Wenn `n` negativ ist.",
                        "Wenn `n` null ist.",
                        "Wenn `n` eins ist."
                    ],
                    "V2": [
                        "Wenn keine Begrenzung für `n` gesetzt wird.",
                        "Wenn `n` unendlich ist.",
                        "Wenn `n` nicht gesetzt wird."
                    ],
                    "V3": [
                        "Wenn `n` auf einen sehr hohen Wert gesetzt wird.",
                        "Wenn `n` auf einen sehr kleinen Wert gesetzt wird.",
                        "Wenn `n` auf null gesetzt wird."
                    ]
                }
            },
            # Weitere Feedbackfragen
        ]
    },
}