from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def accueil():
    return render_template('accueil.html')

@app.route('/formulaire')
def index():
    return render_template('index.html')

@app.route('/diagnostic', methods=['POST'])
def diagnostic():
    data = request.form
    total_minutes = 0
    activities = {}

    # Liste des activités à traiter
    options = ['etude', 'telephone', 'social', 'sommeil', 'sport', 'detente', 'fan sport' , 'series', 'jeux', 'travail', 'menage']
    
    for opt in options:
        h = int(data.get(f'{opt}_h', 0) or 0)
        m = int(data.get(f'{opt}_m', 0) or 0)
        importance = data.get(f'{opt}_imp', 'Normal')
        duration = h * 60 + m
        total_minutes += duration
        activities[opt] = {'duration': duration, 'importance': importance}

    note = float(data.get('grade', 0))
    
    # Vérification de la marge de temps (18h à 30h)
    total_heures = total_minutes / 60
    if total_heures < 18 or total_heures > 30:
        return f"Erreur : Ton emploi du temps totalise {total_heures:.1f}h. Il doit être compris entre 18h et 30h pour être réaliste."

    # Moteur de diagnostic émotionnel
    conseils = []
    
    if activities['etude']['duration'] < 120 and note < 12:
        conseils.append("On sent que tu as du potentiel, mais tes cours s'ennuient de toi. Pour transformer tes résultats, essaie de leur accorder un peu plus de place chaque jour.")
    
    if activities['series']['duration'] > 120 or activities['jeux']['duration'] > 120:
        conseils.append("C'est génial de s'évader dans d'autres mondes, mais n'oublie pas que ton propre succès est la plus belle des aventures à construire.")
    
    if activities['sport']['duration'] > 0 and activities['sport']['importance'] == 'Indispensable':
        conseils.append("Ah, la passion du sport ! C'est ce qui forge un mental de gagnant. Comment ne pas aimer cette adrénaline ? Assure-toi juste que tes révisions soient terminées pour savourer ton match sans aucune culpabilité.")

    if activities['sommeil']['duration'] < 420:
        conseils.append("Ton cerveau est ton meilleur allié, mais il a besoin de repos pour enregistrer tes efforts. Prends soin de ton sommeil, c'est ton chargeur de batterie.")

    return render_template('resultat.html', conseils=conseils, note=note)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
