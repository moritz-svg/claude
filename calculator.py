#!/usr/bin/env python3
"""
Einfacher Taschenrechner für Addition und Subtraktion
Simple Calculator for Addition and Subtraction
"""


def addition(a, b):
    """Addiert zwei Zahlen"""
    return a + b


def subtraktion(a, b):
    """Subtrahiert b von a"""
    return a - b


def main():
    """Hauptprogramm für den Taschenrechner"""
    print("=== Taschenrechner ===")
    print("Operationen: + (Addition), - (Subtraktion)")
    print("Zum Beenden 'q' eingeben\n")

    while True:
        # Eingabe der ersten Zahl
        eingabe = input("Erste Zahl (oder 'q' zum Beenden): ")
        if eingabe.lower() == 'q':
            print("Auf Wiedersehen!")
            break

        try:
            zahl1 = float(eingabe)
        except ValueError:
            print("Fehler: Bitte eine gültige Zahl eingeben!\n")
            continue

        # Eingabe der Operation
        operation = input("Operation (+ oder -): ")
        if operation not in ['+', '-']:
            print("Fehler: Bitte + oder - eingeben!\n")
            continue

        # Eingabe der zweiten Zahl
        try:
            zahl2 = float(input("Zweite Zahl: "))
        except ValueError:
            print("Fehler: Bitte eine gültige Zahl eingeben!\n")
            continue

        # Berechnung durchführen
        if operation == '+':
            ergebnis = addition(zahl1, zahl2)
            print(f"\nErgebnis: {zahl1} + {zahl2} = {ergebnis}\n")
        else:  # operation == '-'
            ergebnis = subtraktion(zahl1, zahl2)
            print(f"\nErgebnis: {zahl1} - {zahl2} = {ergebnis}\n")


if __name__ == "__main__":
    main()
