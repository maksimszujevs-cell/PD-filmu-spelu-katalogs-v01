# ==============================================================================
# TKINTER ŠPIKERIS — INTERAKTĪVS PARAUGS (bez klasēm / class)
# ==============================================================================
# Palaid šo failu VS Code, lai redzētu, kā katrs elements darbojas dzīvē!
# Vari droši skatīties kodu un izmantot atsevišķus fragmentus savā katalogs_gui.py.
# ==============================================================================

import tkinter as tk
from tkinter import messagebox, ttk  # messagebox -> paziņojumi, ttk -> modernāki elementi
import tkinter.font as tkfont

# --- 1. SĀKOTNĒJIE TESTA DATI ---
piemera_dati = [
    {"nosaukums": "Interstellar", "tips": "Filma", "statuss": "Pabeigts"},
    {"nosaukums": "Hollow Knight", "tips": "Spēle", "statuss": "Plānots"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "statuss": "Plānots"},
]


# --- 2. FUNKCIJAS (vienmēr definējam pirms pogu izveides!) ---

def atjaunot_sarakstu():
    """Notīra Listbox un ielādē aktuālos datus (ņemot vērā Checkbutton filtru)."""
    saraksta_logs.delete(0, tk.END)  # Izdzēš visu no 0. rindas līdz beigām
    tikai_planoti = filtra_var.get()  # Nolasa Checkbutton vērtību (True vai False)

    for nr, ieraksts in enumerate(piemera_dati, start=1):
        if tikai_planoti and ieraksts["statuss"] != "Plānots":
            continue  # Izlaižam, ja ieslēgts filtrs un statuss nav "Plānots"

        rinda = f"{nr}. {ieraksts['nosaukums']} ({ieraksts['tips']}) — [{ieraksts['statuss']}]"
        saraksta_logs.insert(tk.END, rinda)


def pievienot_ierakstu():
    """Parāda, kā nolasīt Entry, OptionMenu, Combobox un pārbaudīt ievadi."""
    nosaukums = ievade_nosaukums.get().strip()  # .strip() noņem liekās atstarpes
    tips = tips_var.get()                       # Nolasa OptionMenu (StringVar)
    statuss = statuss_combobox.get()            # Nolasa ttk.Combobox

    # Validācija ar messagebox.showerror
    if nosaukums == "":
        messagebox.showerror("Kļūda", "Nosaukums nedrīkst būt tukšs!")
        return  # Pārtrauc funkciju, lai nepievienotu tukšu ierakstu

    piemera_dati.append({
        "nosaukums": nosaukums,
        "tips": tips,
        "statuss": statuss
    })

    # Notīra ievades lauku un atiestata izvēlnes
    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    statuss_combobox.set("Plānots")

    atjaunot_sarakstu()
    messagebox.showinfo("Veiksmīgi", f"Pievienots: {nosaukums}")


def dzest_izveleto():
    """Parāda, kā atrast iezīmēto rindu Listbox un pajautāt apstiprinājumu."""
    iezimetais = saraksta_logs.curselection()  # Atgriež piem. (0,) vai () ja nekas nav izvēlēts

    if not iezimetais:
        messagebox.showwarning("Uzmanību", "Vispirms noklikšķini uz kāda ieraksta sarakstā!")
        return

    # Ja ieslēgts filtrs, indekss sarakstā var nesakrist ar piemera_dati indeksu
    if filtra_var.get():
        messagebox.showinfo("Padoms", "Lai dzēstu, vispirms izslēdz filtru 'Rādīt tikai plānotos'.")
        return

    indekss = iezimetais[0]
    nosaukums = piemera_dati[indekss]["nosaukums"]

    # Jā / Nē apstiprinājuma logs (atgriež True vai False)
    if messagebox.askyesno("Apstiprinājums", f"Vai tiešām vēlies izdzēst '{nosaukums}'?"):
        piemera_dati.pop(indekss)
        atjaunot_sarakstu()


def mainit_statusu():
    """Pārslēdz izvēlētā ieraksta statusu starp 'Plānots' un 'Pabeigts'."""
    iezimetais = saraksta_logs.curselection()

    if not iezimetais:
        messagebox.showwarning("Uzmanību", "Vispirms noklikšķini uz kāda ieraksta sarakstā!")
        return

    rindas_indekss = iezimetais[0]

    if filtra_var.get():
        redzamo_indeksi = [
            indekss
            for indekss, ieraksts in enumerate(piemera_dati)
            if ieraksts["statuss"] == "Plānots"
        ]
        indekss = redzamo_indeksi[rindas_indekss]
    else:
        indekss = rindas_indekss

    ieraksts = piemera_dati[indekss]
    if ieraksts["statuss"] == "Plānots":
        ieraksts["statuss"] = "Pabeigts"
    else:
        ieraksts["statuss"] = "Plānots"

    atjaunot_sarakstu()


def paradit_statistiku():
    """Parāda kopējo filmu, spēļu un statusu skaitu katalogā."""
    kopā_filmas = sum(1 for ieraksts in piemera_dati if ieraksts["tips"] == "Filma")
    kopā_speles = sum(1 for ieraksts in piemera_dati if ieraksts["tips"] == "Spēle")
    kopā_pabeigtas = sum(1 for ieraksts in piemera_dati if ieraksts["statuss"] == "Pabeigts")
    kopā_planotas = sum(1 for ieraksts in piemera_dati if ieraksts["statuss"] == "Plānots")

    pabeigtas_filmas = sum(
        1 for ieraksts in piemera_dati
        if ieraksts["tips"] == "Filma" and ieraksts["statuss"] == "Pabeigts"
    )
    planotas_filmas = sum(
        1 for ieraksts in piemera_dati
        if ieraksts["tips"] == "Filma" and ieraksts["statuss"] == "Plānots"
    )
    pabeigtas_speles = sum(
        1 for ieraksts in piemera_dati
        if ieraksts["tips"] == "Spēle" and ieraksts["statuss"] == "Pabeigts"
    )
    planotas_speles = sum(
        1 for ieraksts in piemera_dati
        if ieraksts["tips"] == "Spēle" and ieraksts["statuss"] == "Plānots"
    )

    teksts = (
        f"Kopā ierakstu: {len(piemera_dati)}\n\n"
        f"Filmas: {kopā_filmas}\n"
        f"  Pabeigtas: {pabeigtas_filmas}\n"
        f"  Plānotas: {planotas_filmas}\n\n"
        f"Spēles: {kopā_speles}\n"
        f"  Pabeigtas: {pabeigtas_speles}\n"
        f"  Plānotas: {planotas_speles}\n\n"
        f"Pabeigtas kopā: {kopā_pabeigtas}\n"
        f"Plānotas kopā: {kopā_planotas}"
    )
    messagebox.showinfo("Kataloga statistika", teksts)


def paradit_zinojumu(teksts):
    """Piemērs funkcijai ar parametru — šādu funkciju pogai piesaista ar lambda."""
    messagebox.showinfo("Lambda piemērs", teksts)


# --- 3. GALVENĀ LOGA IESTATĪJUMI ---
logs = tk.Tk()
logs.title("Tkinter špikeris (interaktīvs paraugs)")
ekrana_platums = logs.winfo_screenwidth()
ekrana_augstums = logs.winfo_screenheight()
loga_platums = min(560, ekrana_platums - 40)
loga_augstums = min(500, ekrana_augstums - 80)
loga_x = max(0, (ekrana_platums - loga_platums) // 2)
loga_y = max(0, (ekrana_augstums - loga_augstums) // 2)
logs.geometry(f"{loga_platums}x{loga_augstums}+{loga_x}+{loga_y}")
logs.configure(bg="#f0f4f8")      # Fona krāsa HEX formātā
logs.resizable(False, False)      # Neļauj mainīt loga izmēru


# --- 4. VIRSRAKSTS (Label + pack) ---
virsraksts = tk.Label(
    logs,
    text="Tkinter elementu špikeris",
    font=("Arial", 15, "bold"),
    bg="#2b579a",
    fg="white",
    pady=10
)
virsraksts.pack(fill=tk.X)  # fill=tk.X izstiepj pa visu loga platumu


# --- 5. IEVADES FORMA (Frame + .grid()) ---
# SVARĪGI: Pašu Frame logā liekam ar .pack(), bet iekšā Frame izmantojam .grid()!
# Vienā un tajā pašā rāmī nekad nedrīkst jaukt .pack() un .grid().
formas_ramis = tk.Frame(logs, bg="#f0f4f8")
formas_ramis.pack(pady=12)

# 0. rinda: Entry (teksta ievade)
tk.Label(formas_ramis, text="Nosaukums (Entry):", bg="#f0f4f8", font=("Arial", 10, "bold")).grid(
    row=0, column=0, sticky="w", padx=8, pady=4
)
# SVARĪGI: Entry izveide un .grid() vienmēr 2 atsevišķās rindās!
ievade_nosaukums = tk.Entry(formas_ramis, width=28, font=("Arial", 10))
ievade_nosaukums.grid(row=0, column=1, sticky="w", padx=8, pady=4)

# 1. rinda: OptionMenu (izkrītošā izvēlne ar StringVar)
tk.Label(formas_ramis, text="Tips (OptionMenu):", bg="#f0f4f8", font=("Arial", 10, "bold")).grid(
    row=1, column=0, sticky="w", padx=8, pady=4
)
tips_var = tk.StringVar(value="Filma")  # Noklusējuma vērtība
tips_izvelne = tk.OptionMenu(formas_ramis, tips_var, "Filma", "Spēle")
tips_izvelne.config(width=12)
tips_izvelne.grid(row=1, column=1, sticky="w", padx=8, pady=4)

# 2. rinda: ttk.Combobox (modernāka izkrītošā izvēlne)
tk.Label(formas_ramis, text="Statuss (Combobox):", bg="#f0f4f8", font=("Arial", 10, "bold")).grid(
    row=2, column=0, sticky="w", padx=8, pady=4
)
statuss_combobox = ttk.Combobox(
    formas_ramis,
    values=["Plānots", "Pabeigts"],
    state="readonly",  # Neļauj lietotājam ierakstīt brīvu tekstu
    width=25
)
statuss_combobox.set("Plānots")
statuss_combobox.grid(row=2, column=1, sticky="w", padx=8, pady=4)


# --- 6. ĶEKSĪTIS (Checkbutton) ---
filtra_var = tk.BooleanVar(value=False)
filtra_keksis = tk.Checkbutton(
    logs,
    text="Rādīt tikai 'Plānots' (Checkbutton piemērs)",
    variable=filtra_var,
    bg="#f0f4f8",
    font=("Arial", 10),
    command=atjaunot_sarakstu  # Bez iekavām! Izsaucas katru reizi, kad ieķeksē
)
filtra_keksis.pack(pady=4)


# --- 7. SARAKSTS (Listbox) ---
monospace_fonts = tkfont.Font(family="Courier New", size=10)
saraksta_platums = max(30, min(62, (loga_platums - 24) // monospace_fonts.measure("0")))
saraksta_augstums = max(2, min(9, (loga_augstums - 300) // 17))
saraksta_logs = tk.Listbox(
    logs,
    width=saraksta_platums,
    height=saraksta_augstums,
    font=monospace_fonts,
    selectbackground="#2b579a"
)
saraksta_logs.pack(pady=6)


# --- 8. POGU RINDA (Frame + .grid() blakus viena otrai) ---
pogu_ramis = tk.Frame(logs, bg="#f0f4f8")
pogu_ramis.pack(pady=10)

# Poga BEZ argumentiem -> command=funkcijas_nosaukums (BEZ iekavām!)
tk.Button(
    pogu_ramis,
    text="Pievienot",
    bg="#2e7d32",
    fg="white",
    font=("Arial", 10, "bold"),
    width=12,
    command=pievienot_ierakstu
).grid(row=0, column=0, padx=6, pady=3)

tk.Button(
    pogu_ramis,
    text="Dzēst izvēlēto",
    bg="#c62828",
    fg="white",
    font=("Arial", 10, "bold"),
    width=14,
    command=dzest_izveleto
).grid(row=0, column=1, padx=6, pady=3)

tk.Button(
    pogu_ramis,
    text="Mainīt statusu",
    bg="#ef6c00",
    fg="white",
    font=("Arial", 10, "bold"),
    width=15,
    command=mainit_statusu
).grid(row=0, column=2, padx=6, pady=3)

tk.Button(
    pogu_ramis,
    text="Statistika",
    bg="#6a1b9a",
    fg="white",
    font=("Arial", 10, "bold"),
    width=12,
    command=paradit_statistiku
).grid(row=1, column=0, padx=6, pady=3)

# Poga AR argumentu -> izmanto lambda!
tk.Button(
    pogu_ramis,
    text="Lambda poga",
    bg="#1565c0",
    fg="white",
    font=("Arial", 10, "bold"),
    width=13,
    command=lambda: paradit_zinojumu("Šis teksts tika nodots funkcijai ar lambda!")
).grid(row=1, column=1, padx=6, pady=3)


# --- 9. SĀKUMA IELĀDE UN LOGA PALAIŠANA ---
atjaunot_sarakstu()
logs.mainloop()  # Vienmēr pati pēdējā koda rinda!


# ==============================================================================
# 4 BIEŽĀKĀS KĻŪDAS AR TKINTER (ko vērts pārbaudīt, ja kaut kas nestrādā):
# 1. command=pievienot()  --> NEPAREIZI! Iekavas izsauc funkciju uzreiz.
#    command=pievienot    --> PAREIZI!
# 2. x = tk.Entry(logs).pack() --> NEPAREIZI! x būs None, un x.get() metīs kļūdu.
#    x = tk.Entry(logs); x.pack() --> PAREIZI (divās rindās).
# 3. .pack() un .grid() vienā logā/rāmī --> programma "sasalst". Lieto Frame!
# 4. print(tips_var) --> izvada "PY_VAR0". Vienmēr lieto tips_var.get()!
# ==============================================================================
