# analiza-biblioteca — starter

Proiect de exersat, pe datele unei biblioteci. Exercițiile sunt în `resurse/exercitii-analiza-biblioteca.pdf`. Cele 16 funcții din fișă sunt în `analiza.py`, în ordinea ei, cu semnăturile tipate și corpul `pass`; `main.py` le importă deja pe toate.

Datele: `carti.csv` (10 cărți, catalogul) și `imprumuturi.csv` (30 de împrumuturi). Un împrumut are doar `carte_id`; titlul și genul cărții se află din `carti.csv`.

**Windows (Git Bash, în terminalul din VS Code)**
```
py -3 -m venv .venv
source .venv/Scripts/activate
python main.py
```

Mediul virtual ține proiectul separat de restul calculatorului. Verificare: `which python` arată `.venv`; `python main.py` nu afișează nimic până nu scrii `print`-uri în `main()`.
