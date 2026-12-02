import os
import requests

BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]
BASE_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

def send(text):
    requests.post(BASE_URL, json={
        "chat_id": CHAT_ID,
        "text": text,
        "parse_mode": "HTML",
        "disable_web_page_preview": True
    })

# ─── NÉGOCIATEUR SITE RADIO TELECOM ───────────────────────────────────────────

send("""🔍 <b>RECHERCHE EMPLOI — RÉSULTATS DU JOUR</b>
📅 02/12/2026

━━━━━━━━━━━━━━━━━━━━━━━━━━
🟠 POSTE 1 : NÉGOCIATEUR SITE RADIO TELECOM
━━━━━━━━━━━━━━━━━━━━━━━━━━""")

jobs_negociateur = [
    {
        "titre": "Négociateur Terrain Recherche de Sites Télécom H/F",
        "entreprise": "France Travail",
        "lieu": "Bagnolet (93)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/191HSXV"
    },
    {
        "titre": "Négociateur de sites télécoms en téléphonie mobile H/F",
        "entreprise": "France Travail",
        "lieu": "Vénissieux (69)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/191HLTH"
    },
    {
        "titre": "Négociateur Télécoms F/H",
        "entreprise": "France Travail",
        "lieu": "Mantes-la-Jolie (78)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/6244360"
    },
    {
        "titre": "Négociateur Télécoms F/H",
        "entreprise": "France Travail",
        "lieu": "Lieusaint (77)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/6239587"
    },
    {
        "titre": "Négociateur Télécoms F/H",
        "entreprise": "France Travail",
        "lieu": "Nantes (44)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/6240449"
    },
    {
        "titre": "Négociateur Radio Télécom F/H",
        "entreprise": "France Travail",
        "lieu": "Boulogne-Billancourt (92)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5654081"
    },
    {
        "titre": "Négociateur de Sites Radio F/H",
        "entreprise": "France Travail",
        "lieu": "Lyon 01 (69)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5700239"
    },
    {
        "titre": "Négociateur de Site Telecom H/F",
        "entreprise": "France Travail",
        "lieu": "Angers (49)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5737636"
    },
    {
        "titre": "Toutes les offres — Négociateur Télécom",
        "entreprise": "Multiples entreprises",
        "lieu": "France",
        "type": "Divers",
        "source": "Indeed",
        "lien": "https://fr.indeed.com/q-negociateur-sites-telecom-mobile-emplois.html"
    },
    {
        "titre": "Toutes les offres — Négociateur Télécom",
        "entreprise": "Multiples entreprises",
        "lieu": "France",
        "type": "Divers",
        "source": "APEC",
        "lien": "https://www.apec.fr/candidat/recherche-emploi.html/emploi?motsCles=N%C3%A9gociateur+T%C3%A9l%C3%A9com"
    },
    {
        "titre": "Toutes les offres — Négociateur Télécom",
        "entreprise": "Multiples entreprises",
        "lieu": "France",
        "type": "Divers",
        "source": "HelloWork",
        "lien": "https://www.hellowork.com/fr-fr/emploi/metier_negociateur-telecom.html"
    },
]

for i, job in enumerate(jobs_negociateur, 1):
    send(f"""📌 <b>{i}. {job['titre']}</b>
🏢 {job['entreprise']}
📍 {job['lieu']}
📄 {job['type']} — {job['source']}
🔗 <a href="{job['lien']}">Voir l'offre</a>""")

# ─── CHEF DE PROJET SITE RADIO TELECOM ────────────────────────────────────────

send("""━━━━━━━━━━━━━━━━━━━━━━━━━━
🔵 POSTE 2 : CHEF DE PROJET SITE RADIO TELECOM
━━━━━━━━━━━━━━━━━━━━━━━━━━""")

jobs_cdp = [
    {
        "titre": "Chef/Cheffe de projet GSM H/F",
        "entreprise": "France Travail",
        "lieu": "Juvisy-sur-Orge (91)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/6105608"
    },
    {
        "titre": "Chef/Cheffe de projet GSM H/F",
        "entreprise": "France Travail",
        "lieu": "Fontenay-aux-Roses (92)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/6106413"
    },
    {
        "titre": "Chef/Cheffe de projet GSM H/F",
        "entreprise": "France Travail",
        "lieu": "Fresnes (94)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/6106634"
    },
    {
        "titre": "Chef de Projet National GSM - R H/F",
        "entreprise": "France Travail",
        "lieu": "Meudon (92)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/191NGRW"
    },
    {
        "titre": "Ingénieur Télécom Radio H/F",
        "entreprise": "France Travail",
        "lieu": "France",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/211YGLN"
    },
    {
        "titre": "Responsable de Projet Télécoms H/F",
        "entreprise": "France Travail",
        "lieu": "St Mandé (94)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5890483"
    },
    {
        "titre": "Chef de Projet Télécom 4G/5G Indoor Ferroviaire F/H",
        "entreprise": "France Travail",
        "lieu": "St Mandé (94)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5885726"
    },
    {
        "titre": "Chef de projet Radio F/H",
        "entreprise": "France Travail",
        "lieu": "Cuincy (59)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5647665"
    },
    {
        "titre": "Toutes les offres — Chef de Projet Déploiement Radio",
        "entreprise": "Multiples entreprises",
        "lieu": "France",
        "type": "Divers",
        "source": "LinkedIn",
        "lien": "https://fr.linkedin.com/jobs/chef-de-projet-deploiement-radio-emplois/"
    },
    {
        "titre": "Toutes les offres — Chef de Projet Telecom F/H",
        "entreprise": "Multiples entreprises",
        "lieu": "France",
        "type": "Divers",
        "source": "LinkedIn",
        "lien": "https://fr.linkedin.com/jobs/chef-de-projet-telecom-f-h-emplois"
    },
    {
        "titre": "Toutes les offres — Chef de projet télécom",
        "entreprise": "Multiples entreprises",
        "lieu": "France",
        "type": "CDI/CDD/Intérim",
        "source": "HelloWork",
        "lien": "https://www.hellowork.com/fr-fr/emploi/metier_chef-de-projet-telecoms.html"
    },
]

for i, job in enumerate(jobs_cdp, 1):
    send(f"""📌 <b>{i}. {job['titre']}</b>
🏢 {job['entreprise']}
📍 {job['lieu']}
📄 {job['type']} — {job['source']}
🔗 <a href="{job['lien']}">Voir l'offre</a>""")

# ─── MESSAGE DE FIN ────────────────────────────────────────────────────────────

send("""━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ <b>Envoi terminé !</b>

📊 <b>Récapitulatif :</b>
• 8 annonces + 3 liens recherche globale — Négociateur Site Radio
• 8 annonces + 3 liens recherche globale — Chef de Projet Site Radio
• Sources : France Travail, Indeed, LinkedIn, APEC, HelloWork

⚠️ Beaucoup d'offres issues des moteurs de recherche datent de 2025 : vérifie la date de publication sur chaque fiche avant de postuler.

🔄 Relance ce script demain pour de nouvelles annonces.
━━━━━━━━━━━━━━━━━━━━━━━━━━""")

print("✅ Tous les messages envoyés sur Telegram !")
