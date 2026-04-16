import flet as ft
import sqlite3

def connect_db():
    return sqlite3.connect("database.db")

# ========================
# FONCTIONS DATABASE
# ========================

def ajouter_membre(nom, prenom):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO membres (nom, prenom, date_inscription)
    VALUES (?, ?, DATE('now'))
    """, (nom, prenom))
    conn.commit()
    conn.close()

def ajouter_activite(nom, date, lieu):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO activites (nom, date, lieu)
    VALUES (?, ?, ?)
    """, (nom, date, lieu))
    conn.commit()
    conn.close()

def ajouter_participation(membre_id, activite_id, presence):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO participations (membre_id, activite_id, presence)
    VALUES (?, ?, ?)
    """, (membre_id, activite_id, presence))
    conn.commit()
    conn.close()

def get_membres():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT nom, prenom FROM membres")
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_activites():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nom, date, lieu FROM activites")
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_participations():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
    SELECT membres.nom, membres.prenom, activites.nom, participations.presence
    FROM participations
    JOIN membres ON participations.membre_id = membres.id
    JOIN activites ON participations.activite_id = activites.id
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows

# ========================
# INTERFACE
# ========================

def main(page: ft.Page):
    page.title = "Gestion Église"
    page.scroll = "auto"
    page.padding = 20

    # Champs
    nom = ft.TextField(label="Nom")
    prenom = ft.TextField(label="Prénom")

    nom_act = ft.TextField(label="Nom activité")
    date_act = ft.TextField(label="Date")
    lieu_act = ft.TextField(label="Lieu")

    membre_id = ft.TextField(label="ID Membre")
    activite_id = ft.TextField(label="ID Activité")
    presence = ft.Checkbox(label="Présent")

    # Listes
    liste = ft.Column()
    liste_activites = ft.Column()
    liste_participations = ft.Column()

    # Rafraîchir
    def rafraichir_membres():
        liste.controls.clear()
        for m in get_membres():
            liste.controls.append(ft.Text(f"{m[0]} {m[1]}"))
        page.update()

    def rafraichir_activites():
        liste_activites.controls.clear()
        for a in get_activites():
            liste_activites.controls.append(
                ft.Text(f"ID {a[0]} - {a[1]} | {a[2]} | {a[3]}")
            )
        page.update()

    def rafraichir_participations():
        liste_participations.controls.clear()
        for p in get_participations():
            statut = "Présent" if p[3] == 1 else "Absent"
            liste_participations.controls.append(
                ft.Text(f"{p[0]} {p[1]} - {p[2]} - {statut}")
            )
        page.update()

    # Actions
    def add_membre(e):
        ajouter_membre(nom.value, prenom.value)
        nom.value = ""
        prenom.value = ""
        rafraichir_membres()

    def add_act(e):
        ajouter_activite(nom_act.value, date_act.value, lieu_act.value)
        rafraichir_activites()

    def add_part(e):
        ajouter_participation(
            int(membre_id.value),
            int(activite_id.value),
            1 if presence.value else 0
        )
        rafraichir_participations()

    # Interface
    page.add(
        ft.Text("Ajouter un membre", size=20),
        nom, prenom,
        ft.ElevatedButton("Ajouter", on_click=add_membre),

        ft.Divider(),
        ft.Text("Membres"),
        liste,

        ft.Divider(),
        ft.Text("Ajouter activité"),
        nom_act, date_act, lieu_act,
        ft.ElevatedButton("Ajouter", on_click=add_act),

        ft.Divider(),
        ft.Text("Activités"),
        liste_activites,

        ft.Divider(),
        ft.Text("Participation"),
        membre_id, activite_id, presence,
        ft.ElevatedButton("Enregistrer", on_click=add_part),

        ft.Divider(),
        ft.Text("Participations"),
        liste_participations,
    )

    rafraichir_membres()
    rafraichir_activites()
    rafraichir_participations()

ft.app(target=main)
