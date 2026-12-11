import requests

BOT_TOKEN = "7487820475:AAHl1heNbkQAoHiTgedn8x2oQuZpKX6aMK0"
CHAT_ID = "968964130"
BASE_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

def send(text):
    r = requests.post(BASE_URL, json={
        "chat_id": CHAT_ID,
        "text": text,
        "parse_mode": "HTML",
        "disable_web_page_preview": True
    })
    if not r.ok:
        print("ERREUR TELEGRAM:", r.status_code, r.text)

# ─── NÉGOCIATEUR SITE RADIO TELECOM ───────────────────────────────────────────

send("""🔍 <b>RECHERCHE EMPLOI — RÉSULTATS DU JOUR</b>
📅 11/12/2026

━━━━━━━━━━━━━━━━━━━━━━━━━━
🟠 POSTE 1 : NÉGOCIATEUR SITE RADIO TELECOM
━━━━━━━━━━━━━━━━━━━━━━━━━━""")

jobs_negociateur = [
    {
        "titre": "Négociateur Radio Télécom F/H",
        "entreprise": "Commercial (H/F)",
        "lieu": "Boulogne-Billancourt (92)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5654081"
    },
    {
        "titre": "Négociateur de sites télécoms Radio DI F/H",
        "entreprise": "Commercial (H/F)",
        "lieu": "Versailles (78)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5651471"
    },
    {
        "titre": "Négociateur Télécom Radio (Sites neufs) F/H",
        "entreprise": "Commercial (H/F)",
        "lieu": "Nantes (44)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5228620"
    },
    {
        "titre": "Négociateur de Sites Radio F/H",
        "entreprise": "Commercial (H/F)",
        "lieu": "Lyon 01 (69)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5700239"
    },
    {
        "titre": "Négociateur Télécoms F/H",
        "entreprise": "Commercial (H/F)",
        "lieu": "Nantes (44)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/6240449"
    },
    {
        "titre": "Négociateur Télécoms H/F",
        "entreprise": "Commercial (H/F)",
        "lieu": "Mantes-la-Jolie (78)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/6244360"
    },
    {
        "titre": "Négociateur Terrain - Recherche de Sites Telecom H/F",
        "entreprise": "Commercial (H/F)",
        "lieu": "Bagnolet (93)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/191HSXV"
    },
    {
        "titre": "Toutes offres Négociateur Site Radio / Telecom",
        "entreprise": "Multiples entreprises",
        "lieu": "France",
        "type": "Divers",
        "source": "APEC",
        "lien": "https://www.apec.fr/candidat/recherche-emploi.html/emploi?motsCles=N%C3%A9gociateur+T%C3%A9l%C3%A9com"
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
        "titre": "Chef de Projet Télécom 4G/5G - Indoor - Ferroviaire F/H",
        "entreprise": "Système, réseaux, données (H/F)",
        "lieu": "Saint-Mandé (94)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5885726"
    },
    {
        "titre": "Chef de Projet Télécom Radio",
        "entreprise": "AGH Consulting",
        "lieu": "Clermont-Ferrand (63)",
        "type": "CDI",
        "source": "Free-Work",
        "lien": "https://www.free-work.com/fr/tech-it/job-mission/responsable-telecom/chef-de-projet-telecom-radio-1"
    },
    {
        "titre": "Chef de Projet Radio Indoor 4G/5G - Travaux Déploiement",
        "entreprise": "AGH Consulting",
        "lieu": "Toulouse (31)",
        "type": "CDI",
        "source": "Free-Work",
        "lien": "https://www.free-work.com/fr/tech-it/job-mission/assistant-chef-de-projet/chef-fe-de-projet-radio-indoor-4g-5g-travaux-deploiement"
    },
    {
        "titre": "Chef de Projet Télécoms F/H",
        "entreprise": "Système, réseaux, données (H/F)",
        "lieu": "Saint-Mandé (94)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5885811"
    },
    {
        "titre": "Chef de Projet Télécom Confirmé",
        "entreprise": "Entreprise télécom",
        "lieu": "Boulogne-Billancourt (92)",
        "type": "CDI",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5842716"
    },
    {
        "titre": "Chef de Projet Déploiement Réseaux Mobiles Indoor",
        "entreprise": "Sofrecom",
        "lieu": "Lyon (69)",
        "type": "CDD",
        "source": "Indeed",
        "lien": "https://fr.indeed.com/q-sofrecom-emplois.html"
    },
    {
        "titre": "Chef de Projet MOE - Réseau Communication Industriel",
        "entreprise": "LGM",
        "lieu": "Vélizy-Villacoublay (78)",
        "type": "CDI",
        "source": "HelloWork",
        "lien": "https://www.hellowork.com/fr-fr/emplois/55800927.html"
    },
    {
        "titre": "Chef de Projet PMO - Migration Téléphonie IP",
        "entreprise": "Sofrat",
        "lieu": "Lyon (69)",
        "type": "CDI",
        "source": "HelloWork",
        "lien": "https://www.hellowork.com/fr-fr/emplois/82092592.html"
    },
    {
        "titre": "Toutes offres Chef de Projet Déploiement Radio/Telecom",
        "entreprise": "Multiples entreprises",
        "lieu": "France",
        "type": "Divers",
        "source": "APEC",
        "lien": "https://www.apec.fr/candidat/recherche-emploi.html/emploi?motsCles=Chef+de+projet+Radio+T%C3%A9l%C3%A9com"
    },
]

for i, job in enumerate(jobs_cdp, 1):
    send(f"""📌 <b>{i}. {job['titre']}</b>
🏢 {job['entreprise']}
📍 {job['lieu']}
📄 {job['type']} — {job['source']}
🔗 <a href="{job['lien']}">Voir l'offre</a>""")

# ─── MESSAGE DE FIN ────────────────────────────────────────────────────────────

send(f"""━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ <b>Envoi terminé !</b>

📊 <b>Récapitulatif :</b>
• {len(jobs_negociateur)} annonces Négociateur Site Radio
• {len(jobs_cdp)} annonces Chef de Projet Site Radio
• Sources : France Travail, Indeed, APEC, HelloWork, Free-Work

🔄 Relance ce script demain pour de nouvelles annonces.
━━━━━━━━━━━━━━━━━━━━━━━━━━""")

print("✅ Tous les messages envoyés sur Telegram !")
