def scitani(a, b):
    """Funkce pro sčítání dvou čísel"""
    return a + b

def odcitani(a, b):
    """Funkce pro odčítání dvou čísel"""
    return a - b

def nasobeni(a, b):
    """Funkce pro násobení dvou čísel"""
    return a * b

def deleni(a, b):
    """Funkce pro dělení dvou čísel"""
    if b == 0:
        raise ValueError("Nelze dělit nulou!")
    return a / b

def main():
    print("=== Kalkulačka ===")
    print(f"Sčítání 5 + 3 = {scitani(5, 3)}")
    print(f"Odčítání 10 - 4 = {odcitani(10, 4)}")
    print(f"Násobení 6 * 7 = {nasobeni(6, 7)}")
    print(f"Dělení 15 / 3 = {deleni(15, 3)}")

if __name__ == "__main__":
    main()