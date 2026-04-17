
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import sys, os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from indexation.indexeur import charger_index
from modeles.booleen_classique import recherche_booleenne
from modeles.booleen_etendu import recherche_booleenne_etendue
from modeles.flou import recherche_floue
from modeles.vect import recherche_vectorielle


class AppSRI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Système de Recherche d'Information")
        self.geometry("800x600")
        self.configure(bg="#1e1e2e")
        self.resizable(True, True)

        self.index_inverse = {}
        self.tf_brut = {}
        self.idf = {}
        self.documents = []

        self._build_ui()
        self._charger()

    def _build_ui(self):
        tk.Label(self, text="🔍 SRI - Recherche d'Information",
                 bg="#1e1e2e", fg="#cdd6f4",
                 font=("Courier", 16, "bold")).pack(pady=12)

        frame_top = tk.Frame(self, bg="#1e1e2e")
        frame_top.pack(fill='x', padx=20)

        tk.Label(frame_top, text="Modèle :", bg="#1e1e2e",
                 fg="#a6e3a1", font=("Courier", 10)).pack(side='left')

        self.modele_var = tk.StringVar(value="Vectoriel")
        modeles = ["Booléen Classique", "Booléen Étendu", "Flou", "Vectoriel"]
        self.combo = ttk.Combobox(frame_top, textvariable=self.modele_var,
                                  values=modeles, state='readonly', width=20)
        self.combo.pack(side='left', padx=8)
        frame_req = tk.Frame(self, bg="#1e1e2e")
        frame_req.pack(fill='x', padx=20, pady=8)

        tk.Label(frame_req, text="Requête :", bg="#1e1e2e",
                 fg="#a6e3a1", font=("Courier", 10)).pack(side='left')

        self.entry_req = tk.Entry(frame_req, width=50,
                                  bg="#313244", fg="#cdd6f4",
                                  insertbackground="white",
                                  font=("Courier", 11))
        self.entry_req.pack(side='left', padx=8)
        self.entry_req.bind('<Return>', lambda e: self._rechercher())

        btn = tk.Button(frame_req, text="Rechercher",
                        bg="#89b4fa", fg="#1e1e2e",
                        font=("Courier", 10, "bold"),
                        command=self._rechercher, relief='flat',
                        padx=10)
        btn.pack(side='left', padx=4)

        btn_idx = tk.Button(frame_req, text="Ré-indexer",
                             bg="#f38ba8", fg="#1e1e2e",
                             font=("Courier", 9),
                             command=self._reindexer, relief='flat',
                             padx=6)
        btn_idx.pack(side='left', padx=4)

        tk.Label(self, text="Résultats :", bg="#1e1e2e",
                 fg="#fab387", font=("Courier", 10)).pack(anchor='w', padx=20)

        self.zone = scrolledtext.ScrolledText(
            self, bg="#181825", fg="#cdd6f4",
            font=("Courier", 10), wrap=tk.WORD,
            relief='flat', borderwidth=8
        )
        self.zone.pack(fill='both', expand=True, padx=20, pady=(4, 16))

        self.status = tk.Label(self, text="Chargement...",
                               bg="#313244", fg="#a6adc8",
                               font=("Courier", 9), anchor='w')
        self.status.pack(fill='x', side='bottom')

    def _charger(self):
        try:
            self.index_inverse, self.tf_brut, self.idf, self.documents = charger_index()
            self.status.config(
                text=f"✓ {len(self.documents)} documents | {len(self.index_inverse)} termes indexés"
            )
        except Exception as e:
            messagebox.showerror("Erreur d'indexation", str(e))
            self.status.config(text="✗ Erreur d'indexation")

    def _reindexer(self):
        from indexation.indexeur import construire_index
        import os
        idx_path = os.path.join(os.path.dirname(__file__), '..', 'index.json')
        if os.path.exists(idx_path):
            os.remove(idx_path)
        self._charger()

    def _rechercher(self):
        requete = self.entry_req.get().strip()
        if not requete:
            return

        modele = self.modele_var.get()
        self.zone.delete('1.0', tk.END)
        self.zone.insert(tk.END, f"Requête : « {requete} »\nModèle  : {modele}\n")
        self.zone.insert(tk.END, "─" * 60 + "\n")

        try:
            if modele == "Booléen Classique":
                docs = recherche_booleenne(requete, self.index_inverse, self.documents)
                if not docs:
                    self.zone.insert(tk.END, "  Aucun document trouvé.\n")
                else:
                    for d in docs:
                        self.zone.insert(tk.END, f"  ✓  {d}\n")

            elif modele == "Booléen Étendu":
                resultats = recherche_booleenne_etendue(requete, self.index_inverse, self.documents)
                self._afficher_scores(resultats)

            elif modele == "Flou":
                resultats = recherche_floue(requete, self.index_inverse, self.documents)
                self._afficher_scores(resultats)

            elif modele == "Vectoriel":
                resultats = recherche_vectorielle(
                    requete, self.index_inverse, self.tf_brut, self.idf, self.documents
                )
                self._afficher_scores(resultats)

        except Exception as e:
            self.zone.insert(tk.END, f"  Erreur : {e}\n")

    def _afficher_scores(self, resultats):
        if not resultats:
            self.zone.insert(tk.END, "  Aucun document pertinent trouvé.\n")
            return
        for rang, (doc, score) in enumerate(resultats, 1):
            barre = "█" * int(score * 20)
            self.zone.insert(tk.END, f"  {rang:2}.  {doc:<40}  score={score:.4f}  {barre}\n")


if __name__ == '__main__':
    app = AppSRI()
    app.mainloop()