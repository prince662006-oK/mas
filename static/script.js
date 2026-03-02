async function chargerTaches() {
    try {
        const reponse = await fetch('/api/taches');
        const taches = await reponse.json();
        const liste = document.getElementById('task-list');
        liste.innerHTML = '';

        taches.forEach(t => {
            const card = document.createElement('div');
            card.className = `task-card ${t.priorite === 'Haute' ? 'high' : ''}`;
            
            card.innerHTML = `
                <div class="task-info">
                    <span class="badge">${t.cat_nom}</span>
                    <h3>${t.titre}</h3>
                    <p>${t.description || 'Aucune description'}</p>
                    <div class="task-footer">
                        <span class="date">📅 Pour le : ${t.date_limite}</span>
                        <span class="priority-tag">${t.priorite}</span>
                    </div>
                </div>
                <div class="task-actions">
                    <button onclick="terminerTache(${t.id})" class="btn-done">✓</button>
                </div>
            `;
            liste.appendChild(card);
        });
    } catch (err) {
        console.error("Erreur de chargement:", err);
    }
}
document.getElementById('task-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const nouvelleTache = {
        titre: document.getElementById('titre').value,
        desc: document.getElementById('desc').value,
        date: document.getElementById('date').value,
        priorite: document.getElementById('priorite').value,
        cat_id: parseInt(document.getElementById('cat_id').value)
    };

    const reponse = await fetch('/api/ajouter', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(nouvelleTache)
    });

    if (reponse.ok) {
        document.getElementById('task-form').reset();
        chargerTaches(); 
    }
});
async function terminerTache(id) {
    if (confirm("Bravo ! Tâche terminée ?")) {
        const reponse = await fetch(`/api/supprimer/${id}`, {
            method: 'DELETE'
        });

        if (reponse.ok) {
            chargerTaches(); 
        }
    }
}

chargerTaches();