def trim(s: str) -> str:
    """Heq hapesirat ne fillim/fund: s.strip()."""
    return s.strip()

def normalizo_hapesirat(s: str) -> str:
    """Zevendeson blloqet e shumta te hapesirave me nje te vetme duke ecur char më char."""
    rezultat = ""
    ne_hapesire = False
    for c in s:
        if c == " ":
            if not ne_hapesire:
                rezultat += " "
                ne_hapesire = True
        else:
            rezultat += c
            ne_hapesire = False
    return rezultat

def format_card_title(s: str) -> str:
    """Perdor trim → normalizo_hapesirat → kthe titull me shkronje te madhe në fjalen e pare."""
    s = trim(s)
    s = normalizo_hapesirat(s)
    if s == "":
        return ""
    return s[0].upper() + s[1:]

def main():
    tekst = input("Teksti: ")
    titulli = format_card_title(tekst)
    print(f"Titulli: {titulli}")

if __name__ == "__main__":
    main()
