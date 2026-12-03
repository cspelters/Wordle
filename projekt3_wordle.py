import tkinter as tk
# from tkinter import messagebox # für kleine Pop-Up-Meldung
import random
# import urllib.request # für die URL später
import os


##### GUI erstellen #####
fenster = tk.Tk()
fenster.title("Wordle")
fenster.geometry("500x700")
fenster.configure(bg="black")


##### Überschrift erstellen #####
ueberschrift = tk.Label(
    fenster, 
    text="Wordle", 
    font=("Bahnschrift", 20), 
    bg="black", 
    fg="white")
ueberschrift.pack(pady=6)


##### Nachrichtenfeld im Fenster (statt messagebox) #####
nachricht_label = tk.Label(
    fenster,
    text="Gib ein Wort mit 5 Buchstaben ein",
    font=("Bahnschrift", 16, "bold"),
    bg="black",
    fg="white",
    height=1,
    width=50
)
nachricht_label.pack(pady=2)


##### Frame für Kästchen erstellen #####
spielfeld = tk.Frame(fenster, bg="#3A3A3c")
spielfeld.pack(pady=2)
spielfeld.pack_configure(anchor="center")

# Liste für alle Kästchen speichern
kaestchen_liste = []


##### 6 Zeilen & 5 Spalten von Kästchen erstellen #####
for zeile in range(6):
    zeilen_kaestchen = []
    for spalte in range(5):
        kaestchen = tk.Label(
        spielfeld,
        text="",
        font=("Bahnschrift", 14, "bold"),
        bg="black",
        fg="white",
        relief="flat",
        borderwidth=0,
        width=4,  # Breite in Zeichen
        height=2,  # Höhe in Zeilen
        highlightthickness=1, # 1 Pixel Rahmen
        highlightbackground="#696969", # normalerweise schwarz (unsichtbar)
        cursor="hand2" # zeigt Hand beim drüberfahren
        )
        kaestchen.grid(row=zeile, column=spalte, padx=1, pady=1)
        # Klick-Event an Kästchen binden
        kaestchen.bind("<Button-1>", lambda event, z=zeile, s=spalte: kaestchen_klick(z, s))
        zeilen_kaestchen.append(kaestchen)
    kaestchen_liste.append(zeilen_kaestchen)
    

##### Wörterliste aus Textdatei laden #####
wortliste_datei = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "woerterliste.txt"
)
try:
    with open(wortliste_datei, 'r', encoding='utf-8') as f:
        woerterliste = [w.strip().upper() for w in f.readlines() if len(w.strip()) == 5]
except FileNotFoundError:
    print("Datei nicht gefunden, nutze Standardliste.")
    woerterliste = ["APFEL", "BETON", "DATEN", "FAHNE", "GABEL", "HABEN", "INSEL", "KARTE",
    "LAMPE", "MAUER", "NACHT", "OFFEN", "RATEN", "SONNE", "TASSE", "UNTER",
    "VOGEL", "WAGEN", "ZANGE", "BLUME", "COUCH", "DELTA", "EIMER", "FEUER",
    "GRILL", "HAUBE", "IDEEN", "JUNGE", "KREIS", "LICHT", "MITTE", "NEBEL",
    "ORDEN", "PFERD", "QUARK", "REGEN", "STEIN", "TRAUM", "ULTRA", "VATER",
    "WELLE", "XENON", "YACHT", "ZUTAT", "BODEN", "DECKE", "EISEN", "FRAGE",
    "GEBOT", "HIMMEL", "IGEL", "JACKE", "KAMEL", "LEUTE", "MUSIK", "NATUR"]

zielwort = random.choice(woerterliste)
print("Psst.. das Zielwort ist :", zielwort) # nur zum Testen


##### Spielvariablen #####
aktuelle_zeile = 0 # in welcher Zeile bin ich gerade?
aktuelle_spalte = 0 # welche Spalte in der Zeile?
aktuelles_wort = "" # Was habe ich bisher getippt?
spiel_vorbei = False
# Dictionary für Buchstaben-Status (Färbung)
buchstaben_status = {}


##### ALLE FUNKTIONEN #####
def kaestchen_hervorheben():
    # erst alle zurücksetzen
    for zeile in kaestchen_liste:
        for k in zeile:
            k.config(highlightbackground="black", highlightthickness=1)
    # nur das aktuelle Kästchen hervorheben, wenn möglich
    if 0 <= aktuelle_zeile < 6 and 0 <= aktuelle_spalte < 5:
        kaestchen_liste[aktuelle_zeile][aktuelle_spalte].config(
            highlightbackground="white", # Rahmenfarbe
            highlightthickness=1 # Rahmendicke
        )
        
# Funktion wenn Tastatur-Button geklickt wird
def taste_klick(buchstabe):
    global aktuelle_spalte, aktuelles_wort, spiel_vorbei

    if spiel_vorbei or aktuelle_spalte >= 5:
        return
    kaestchen_liste[aktuelle_zeile][aktuelle_spalte].config(text=buchstabe)

# Funktion für Enter-Button auf Tastatur
def enter_klick():
    # prüfe ob alle 5 Kästchen gefüllt sind
    if len(aktuelles_wort) == 5:
        wort_pruefen()

# Funktion für Backspace-Button auf Tastatur
def backspace_klick():
    global aktuelle_spalte, aktuelles_wort
    # Fall 1: Aktuelles Kästchen hat Inhalt -> lösche diesen
    if aktuelle_spalte < 5 and kaestchen_liste[aktuelle_zeile][aktuelle_spalte].cget("text") != "":
        kaestchen_liste[aktuelle_zeile][aktuelle_spalte].config(text="")

    # Fall 2: Aktuelles Kästchen ist leer -> gehe eins zurück und lösche
    elif aktuelle_spalte > 0:
        aktuelle_spalte -= 1
        kaestchen_liste[aktuelle_zeile][aktuelle_spalte].config(text="")

    # Wort immer neu aus den Kästchen zusammenbauen
    aktuelles_wort = "" 
    for spalte in range(5):
        aktuelles_wort += kaestchen_liste[aktuelle_zeile][spalte].cget("text")        
    
    kaestchen_hervorheben()

# Funktion um Kästchen auswählbar zu machen
def kaestchen_klick(zeile, spalte):
    global aktuelle_spalte, aktuelle_zeile
    # Nur in aktueller Spalte darf geklickt werden
    if zeile == aktuelle_zeile and not spiel_vorbei:
        aktuelle_spalte = spalte 
        kaestchen_hervorheben()

### Ist das Wort richtig? ###
def wort_pruefen():
    global aktuelle_zeile, aktuelle_spalte, aktuelles_wort, spiel_vorbei

    if len(aktuelles_wort) != 5:
        nachricht_label.config(text="Bitte 5 Buchstaben eingeben!", fg="red")
        return

    # Ist das Wort in der Liste?
    if aktuelles_wort not in woerterliste:
        nachricht_label.config(text=f"Sorry, dieses Wort kenne ich leider nicht.", fg="red")
        return
    
    # zähle wie oft jeder Buchstabe im Zielwort vorkommt
    zielwort_buchstaben = {}
    for buchstabe in zielwort:
        zielwort_buchstaben[buchstabe] = zielwort_buchstaben.get(buchstabe, 0) +1
    
    # erst alle grünen Buchstaben markieren
    for i in range(5):
        buchstabe = aktuelles_wort[i]
        kaestchen = kaestchen_liste[aktuelle_zeile][i]

        if buchstabe == zielwort[i]:
            # Richtig -> Grün
            kaestchen.config(bg="#6aaa64")
            buchstaben_status[buchstabe] = "#6aaa64"
            tasten_buttons[buchstabe].config(bg="#6aaa64")
            zielwort_buchstaben[buchstabe] -= 1 # Buchstabe verbraucht

    # dann gelbe & graue
    for i in range(5):
        buchstabe = aktuelles_wort[i]
        kaestchen = kaestchen_liste[aktuelle_zeile][i]

        # überspringe, wenn schon grün
        if buchstabe == zielwort[i]:
            continue

        # gelb, wenn Buchstabe noch verfügbar ist
        if buchstabe in zielwort_buchstaben and zielwort_buchstaben[buchstabe] > 0:
            kaestchen.config(bg="yellow", fg="black")
            if buchstaben_status.get(buchstabe) != "#6aaa64":
                buchstaben_status[buchstabe] = "yellow"
                tasten_buttons[buchstabe].config(bg="yellow", fg="black")
            zielwort_buchstaben[buchstabe] -= 1

        else:
            # grau, wenn nicht im Wort oder schon verbraucht
            kaestchen.config(bg="darkgray")
            if buchstabe not in buchstaben_status:
                tasten_buttons[buchstabe].config(bg="#3a3a3c")


    # Hast du gewonnen?
    if aktuelles_wort == zielwort:
        nachricht_label.config(text=f"Gewonnen! \nSuper, das Wort war: {zielwort}!", fg="#6aaa64")
        spiel_vorbei = True
        return
    
    # Hast du verloren? (alle 6 Versuche aufgebraucht)
    if aktuelle_zeile == 5:
        nachricht_label.config(text=f"Verloren! \nSchade, das Wort war: {zielwort}", fg="red")
        spiel_vorbei = True
        return
    else:
        nachricht_label.config(text=f"Versuch {aktuelle_zeile + 1} von 6", fg="white")

    # Nächste Zeile
    aktuelle_zeile += 1
    aktuelle_spalte = 0 # wieder an den Anfang der Zeile
    aktuelles_wort = ""
    kaestchen_hervorheben()

def taste_gedrueckt(event):

    global aktuelle_zeile, aktuelle_spalte, aktuelles_wort, spiel_vorbei

    if spiel_vorbei:
        return # keine Eingaben mehr, wenn Spiel vorbei ist
    
    taste = event.keysym.upper()
    # Für Umlaute und ß: event.char verwenden
    char = event.char.upper()

    erlaubte_buchstaben = "ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÜß"


    # Fall 1: Buchstabe wurde gedrückt
    if len(char) == 1 and char in erlaubte_buchstaben and aktuelle_spalte < 5:
        # Verwende char, falls taste nicht erkannt wird (für Umlaute)
        buchstabe = char
        
        kaestchen_liste[aktuelle_zeile][aktuelle_spalte].config(text=buchstabe)
        
        # Wort aus allen Kästchen der aktuellen Zeile neu zusammenbauen
        aktuelles_wort = ""
        for spalte in range(5):
            aktuelles_wort += kaestchen_liste[aktuelle_zeile][spalte].cget("text")

        # nur weiter, wenn nicht schon am Ende
        if aktuelle_spalte < 4:
            aktuelle_spalte += 1

        nachricht_label.config(text="", fg="white") # Nachricht löschen
        kaestchen_hervorheben()

    # Fall 2: Backspace = löschen
    elif event.keysym == "BackSpace":
        # Unterfall 1: aktuelles Kästchen hat Inhalt -> lösche es
        if aktuelle_spalte < 5 and kaestchen_liste[aktuelle_zeile][aktuelle_spalte].cget("text") != "":
            kaestchen_liste[aktuelle_zeile][aktuelle_spalte].config(text="")
        # Unterfall 2: aktuelles Kästchen ist leer -> gehe eins zurück
        elif aktuelle_spalte > 0:
            aktuelle_spalte -= 1
            kaestchen_liste[aktuelle_zeile][aktuelle_spalte].config(text="")

        # Wort immer neu aus Kästchen zusammenbauen
        aktuelles_wort = ""
        for spalte in range(5):
            aktuelles_wort += kaestchen_liste[aktuelle_zeile][spalte].cget("text")
    
        kaestchen_hervorheben()

    # Fall 3: Enter = Wort prüfen
    elif event.keysym == "Return" and len(aktuelles_wort) == 5:
        wort_pruefen()

    # Fall 4: Pfeiltaste links
    elif event.keysym == "Left":
        if aktuelle_spalte > 0:
            aktuelle_spalte -= 1
        kaestchen_hervorheben()


    # Fall 5: Pfeiltaste rechts
    elif event.keysym == "Right":
        if aktuelle_spalte < 4:
            aktuelle_spalte += 1
            kaestchen_hervorheben()


# Frame für Tastatur
tastatur_frame = tk.Frame(fenster, bg="black")
tastatur_frame.pack(pady=20)

def spiel_neustarten():
    global zielwort, aktuelle_zeile, aktuelle_spalte, aktuelles_wort, spiel_vorbei, buchstaben_status
    zielwort = random.choice(woerterliste)
    print("Neues Zielwort:", zielwort)

    aktuelle_zeile = 0
    aktuelle_spalte = 0
    aktuelles_wort = ""
    spiel_vorbei = False
    buchstaben_status = {}
    kaestchen_hervorheben()

    nachricht_label.config(text="Gib ein Wort mit 5 Buchstaben ein", fg="white")

    # Kästchen zurücksetzen
    for zeile in kaestchen_liste:
        for k in zeile:
            k.config(text="", bg="black", fg="white", highlightthickness=1)

    # Tasten zurücksetzen
    for taste in tasten_buttons.values():
        taste.config(bg="gray", fg="white")

    kaestchen_hervorheben()

# Neustart-Button
neustart_btn = tk.Button(
    fenster,
    text="🔄 Neues Spiel",
    font=("Bahnschrift", 14, "bold"),
    bg="#3A3A3c",
    fg="white",
    command=spiel_neustarten,
    cursor="hand2"
)
neustart_btn.pack(pady=15)

# Tastatur-Layout (wie echt Tastatur)
tastatur_zeilen = [
    ['Q', 'W', 'E', 'R', 'T', 'Z', 'U', 'I', 'O', 'P', 'Ü'],
    ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L', 'Ö', 'Ä'],
    ['Y', 'X', 'C', 'V', 'B', 'N', 'M', 'ß']]

# Dictionary um Tasten-Buttons zu speichern
tasten_buttons = {}

# Tastatur erstellen
for zeilen_index, zeile in enumerate(tastatur_zeilen):
    zeilen_frame = tk.Frame(tastatur_frame, bg="black")
    zeilen_frame.pack()

    # Backspace-Button nur in erster Zeile
    if zeilen_index == 0:
        backspace_btn = tk.Button(
            zeilen_frame,
            text="⌫",
            width=2,
            height=1,
            font=("Bahnschrift", 12, "bold"),
            bg="#3A3A3c",
            fg="white",
            command=backspace_klick,
            cursor="hand2" # zeigt Hand beim drüberfahren
        )
        backspace_btn.pack(side=tk.RIGHT, padx=2, pady=2)

    for buchstabe in zeile:
        taste = tk.Button(
            zeilen_frame,
            text=buchstabe,
            width=2,
            height=1,
            font=("Bahnschrift", 12, "bold"),
            bg="gray",
            fg="white",
            command=lambda b=buchstabe: taste_klick(b), # Wichtig: lambda mit b=buchstabe!
            cursor="hand2"
        )
        taste.pack(side=tk.LEFT, padx=2, pady=2)
        tasten_buttons[buchstabe] = taste

    # Enter-Button nur in letzter Zeile
    if zeilen_index == 2:
        enter_btn = tk.Button(
            zeilen_frame,
            text="ENTER",
            width=5,
            height=1,
            font=("Bahnschrift", 12, "bold"),
            bg="#3A3A3c",
            fg="white",
            command=enter_klick,
            cursor="hand2"
        )
        enter_btn.pack(side=tk.LEFT, padx=2, pady=2)

# Tastatur aktivieren
fenster.bind("<Key>", taste_gedrueckt)

# Programm starten
fenster.mainloop()