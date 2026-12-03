"""
Recomendador de canciones — versión con ventana (aplicación)
============================================================

Misma idea que recomendador.py, pero con una ventana que se usa con el ratón:
  1. Escribes parte del nombre de una canción y pulsas "Buscar" (o Enter).
  2. Aparecen las coincidencias; haces clic en la que te gusta.
  3. Abajo aparecen las 5 canciones más parecidas.

Para ejecutar:  python app_recomendador.py

No necesita instalar nada extra: tkinter viene incluido con Python.
"""

import tkinter as tk
from pathlib import Path
from tkinter import ttk

import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import MinMaxScaler


ARCHIVO = Path(__file__).resolve().parent / "data" / "dataset.csv"

COLUMNAS_AUDIO = (
    "danceability",
    "energy",
    "loudness",
    "speechiness",
    "acousticness",
    "instrumentalness",
    "liveness",
    "valence",
    "tempo",
)

MAX_COINCIDENCIAS = 30
TOP_PARECIDAS = 5


def cargar_datos():
    """Carga y limpia las columnas necesarias del dataset."""
    df = pd.read_csv(
        ARCHIVO,
        usecols=[
            "track_id",
            "track_name",
            "artists",
            "track_genre",
            "popularity",
            *COLUMNAS_AUDIO,
        ],
    )

    df = df.dropna(subset=["track_id", "track_name", "artists"])
    df = df.drop_duplicates(subset=["track_id"])
    df = df.sort_values("popularity", ascending=False)
    df = df.reset_index(drop=True)

    return df


class App:
    def __init__(self, ventana):
        self.ventana = ventana
        self.df = None
        self.matriz = None
        self.indices_mostrados = []

        self.ventana.title("Recomendador de canciones")
        self.ventana.geometry("780x640")
        self.ventana.minsize(620, 520)

        marco = ttk.Frame(self.ventana, padding=12)
        marco.pack(fill="both", expand=True)

        fila_busqueda = ttk.Frame(marco)
        fila_busqueda.pack(fill="x")

        ttk.Label(
            fila_busqueda,
            text="Canción:",
            font=("Segoe UI", 11),
        ).pack(side="left")

        self.entrada = ttk.Entry(fila_busqueda, font=("Segoe UI", 11))
        self.entrada.pack(side="left", fill="x", expand=True, padx=10)
        self.entrada.bind("<Return>", self.buscar)

        ttk.Button(
            fila_busqueda,
            text="Buscar",
            command=self.buscar,
        ).pack(side="left")

        ttk.Label(
            marco,
            text="Coincidencias (haz clic en una canción):",
            font=("Segoe UI", 10),
        ).pack(anchor="w", pady=(12, 4))

        marco_coinc = ttk.Frame(marco)
        marco_coinc.pack(fill="both", expand=True)

        scroll1 = ttk.Scrollbar(marco_coinc, orient="vertical")
        scroll1.pack(side="right", fill="y")

        self.lista_coincidencias = tk.Listbox(
            marco_coinc,
            yscrollcommand=scroll1.set,
            font=("Segoe UI", 10),
        )
        self.lista_coincidencias.pack(side="left", fill="both", expand=True)
        scroll1.config(command=self.lista_coincidencias.yview)
        self.lista_coincidencias.bind(
            "<<ListboxSelect>>",
            self.mostrar_parecidas,
        )

        ttk.Label(
            marco,
            text=f"Las {TOP_PARECIDAS} canciones más parecidas:",
            font=("Segoe UI", 10),
        ).pack(anchor="w", pady=(12, 4))

        marco_parec = ttk.Frame(marco)
        marco_parec.pack(fill="both", expand=True)

        scroll2 = ttk.Scrollbar(marco_parec, orient="vertical")
        scroll2.pack(side="right", fill="y")

        self.lista_parecidas = tk.Listbox(
            marco_parec,
            yscrollcommand=scroll2.set,
            font=("Segoe UI", 10),
        )
        self.lista_parecidas.pack(side="left", fill="both", expand=True)
        scroll2.config(command=self.lista_parecidas.yview)

        self.estado = ttk.Label(marco, text="Cargando el dataset... (puede tardar unos segundos)")
        self.estado.pack(fill="x", pady=(10, 0))

        self.ventana.after(100, self.cargar)

    def cargar(self):
        try:
            if not ARCHIVO.exists():
                raise FileNotFoundError(
                    "No encontré data/dataset.csv junto al programa."
                )

            self.df = cargar_datos()

            escalador = MinMaxScaler()
            self.matriz = escalador.fit_transform(self.df[list(COLUMNAS_AUDIO)])

            self.estado.config(
                text=f"Listo: {len(self.df):,} canciones cargadas. "
                     "Escribe un nombre y pulsa Buscar (o Enter)."
            )

        except FileNotFoundError as error:
            self.estado.config(text=str(error))
        except Exception as error:
            self.estado.config(text=f"Error al cargar los datos: {error}")

    def buscar(self, evento=None):
        if self.df is None:
            self.estado.config(
                text="Todavía estoy cargando el dataset, espera un momento..."
            )
            return

        texto = self.entrada.get().replace(chr(65279), "").strip()

        self.lista_coincidencias.delete(0, tk.END)
        self.lista_parecidas.delete(0, tk.END)
        self.indices_mostrados = []

        if not texto:
            self.estado.config(text="Escribe parte del nombre de una canción.")
            return

        coincidencias = self.df[
            self.df["track_name"].str.contains(
                texto,
                case=False,
                na=False,
                regex=False,
            )
        ]

        coincidencias = coincidencias.sort_values(
            "popularity",
            ascending=False,
        )

        if coincidencias.empty:
            self.estado.config(
                text=f'No encontré canciones con «{texto}».'
            )
            return

        total = len(coincidencias)
        mostradas = coincidencias.head(MAX_COINCIDENCIAS)

        for indice, fila in mostradas.iterrows():
            self.indices_mostrados.append(indice)
            nota = f" — {fila['artists']}"
            self.lista_coincidencias.insert(
                tk.END,
                f"{fila['track_name']}{nota}",
            )

        if total > MAX_COINCIDENCIAS:
            self.estado.config(
                text=f"Mostrando las {MAX_COINCIDENCIAS} más populares "
                     f"de {total:,} coincidencia(s). Haz clic en una canción."
            )
        else:
            self.estado.config(
                text=f"{total:,} coincidencia(s). Haz clic en una canción."
            )

    def mostrar_parecidas(self, evento=None):
        seleccion = self.lista_coincidencias.curselection()
        if not seleccion:
            return

        posicion = seleccion[0]
        indice = self.indices_mostrados[posicion]
        cancion = self.df.iloc[indice]

        puntajes = cosine_similarity(
            self.matriz[indice].reshape(1, -1),
            self.matriz,
        )[0]

        ordenadas = sorted(
            zip(range(len(puntajes)), puntajes),
            key=lambda par: par[1],
            reverse=True,
        )

        mostradas = 0
        self.lista_parecidas.delete(0, tk.END)

        for indice, puntaje in ordenadas:
            if indice == cancion.name:
                continue

            fila = self.df.iloc[indice]
            self.lista_parecidas.insert(
                tk.END,
                f"{fila['track_name']} — {fila['artists']}  "
                f"({puntaje * 100:.0f}% parecida)",
            )

            mostradas += 1
            if mostradas == TOP_PARECIDAS:
                break

        self.estado.config(
            text=f"Elegiste: {cancion['track_name']} "
                 f"(género: {cancion['track_genre']})"
        )


if __name__ == "__main__":
    ventana = tk.Tk()
    app = App(ventana)
    ventana.mainloop()
