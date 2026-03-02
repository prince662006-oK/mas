from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS categories (id INTEGER PRIMARY KEY, nom TEXT)')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS taches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titre TEXT NOT NULL,
            description TEXT,
            date_limite TEXT,
            priorite TEXT,
            categorie_id INTEGER,
            statut TEXT DEFAULT 'En cours',
            FOREIGN KEY (categorie_id) REFERENCES categories (id)
        )
    ''')
    cursor.execute('SELECT COUNT(*) FROM categories')
    if cursor.fetchone()[0] == 0:
        cursor.executemany('INSERT INTO categories (nom) VALUES (?)', [('Travail',), ('Personnel',), ('Études',)])
    
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/taches', methods=['GET'])
def get_taches():
    conn = sqlite3.connect('tasks.db')
    conn.row_factory = sqlite3.Row 
    cursor = conn.cursor()
    cursor.execute('''
        SELECT taches.*, categories.nom as cat_nom 
        FROM taches 
        JOIN categories ON taches.categorie_id = categories.id
        ORDER BY date_limite ASC
    ''')
    taches = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(taches)

@app.route('/api/ajouter', methods=['POST'])
def ajouter():
    data = request.json
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO taches (titre, description, date_limite, priorite, categorie_id)
        VALUES (?, ?, ?, ?, ?)
    ''', (data['titre'], data['desc'], data['date'], data['priorite'], data['cat_id']))
    conn.commit()
    conn.close()
    return jsonify({"status": "success"})

@app.route('/api/supprimer/<int:id>', methods=['DELETE'])
def supprimer(id):
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM taches WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return jsonify({"status": "supprimé"})

if __name__ == '__main__':
    init_db()
    app.run(debug=True)