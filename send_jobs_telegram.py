import requests

BOT_TOKEN = "7487820475:AAHl1heNbkQAoHiTgedn8x2oQuZpKX6aMK0"
CHAT_ID = "968964130"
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
📅 07/12/2026

━━━━━━━━━━━━━━━━━━━━━━━━━━
🟠 POSTE 1 : NÉGOCIATEUR SITE RADIO TELECOM
━━━━━━━━━━━━━━━━━━━━━━━━━━""")

jobs_negociateur = [
    {
        "titre": "Négociateur Radio Télécom F/H",
        "entreprise": "Commercial (H/F)",
        "lieu": "Boulogne-Billancourt (92)",
        "type": "CDI/CDD",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5654081"
    },
    {
        "titre": "Négociateur Télécom Radio (Sites neufs) F/H",
        "entreprise": "Commercial (H/F)",
        "lieu": "Nantes (44)",
        "type": "CDI/CDD",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5228620"
    },
    {
        "titre": "Négociateur de sites télécoms Radio DI F/H",
        "entreprise": "Commercial (H/F)",
        "lieu": "Versailles (78)",
        "type": "CDI/CDD",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5651471"
    },
    {
        "titre": "Négociateur de Site Telecom (H/F)",
        "entreprise": "Diverse",
        "lieu": "Le Mans (72)",
        "type": "CDI/CDD",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5737805"
    },
    {
        "titre": "Négociateur Télécom H/F",
        "entreprise": "Diverse",
        "lieu": "Vénissieux (69)",
        "type": "CDI/CDD",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5783435"
    },
    {
        "titre": "Négociateur Télécoms H/F",
        "entreprise": "Diverse",
        "lieu": "Mantes-la-Jolie (78)",
        "type": "CDI/CDD",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/6244360"
    },
    {
        "titre": "Negociateur Telecom F/H",
        "entreprise": "Commercial (H/F)",
        "lieu": "Toulon (83)",
        "type": "CDI/CDD",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5653668"
    },
    {
        "titre": "Négociateur Télécoms F/H",
        "entreprise": "VINCI",
        "lieu": "Vitrolles (13)",
        "type": "CDI",
        "source": "VINCI Jobs",
        "lien": "https://jobs.vinci.com/en/job/vitrolles/negociateur-telecoms-f-h/1440/30344719424"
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
        "titre": "Chef de Projet Radio H/F",
        "entreprise": "Diverse",
        "lieu": "Paris 01 (75)",
        "type": "CDI/CDD",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/4813995"
    },
    {
        "titre": "Chef de projets Radio (H/F)",
        "entreprise": "Diverse",
        "lieu": "Saint-Denis (93)",
        "type": "CDI/CDD",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/6029651"
    },
    {
        "titre": "Chef/Cheffe de projet GSM (H/F)",
        "entreprise": "Diverse",
        "lieu": "Fontenay-aux-Roses (92)",
        "type": "CDI/CDD",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/6106413"
    },
    {
        "titre": "Chef/Cheffe de projet GSM (H/F)",
        "entreprise": "Diverse",
        "lieu": "Fresnes (94)",
        "type": "CDI/CDD",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/6106634"
    },
    {
        "titre": "Chef de Projet National GSM - R H/F",
        "entreprise": "Diverse",
        "lieu": "Meudon (92)",
        "type": "CDI/CDD",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/191NGRW"
    },
    {
        "titre": "Chef de Projet Déploiements Radio H/F",
        "entreprise": "Diverse",
        "lieu": "Toulouse (31)",
        "type": "CDI/CDD",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/1589732"
    },
    {
        "titre": "Chef de projet Radio F/H",
        "entreprise": "Diverse",
        "lieu": "Auberchicourt (59)",
        "type": "CDI/CDD",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/6000801"
    },
    {
        "titre": "Chef de Projet Radio H/F",
        "entreprise": "Orange (REAM)",
        "lieu": "Vitrolles (13)",
        "type": "CDI/CDD",
        "source": "France Travail",
        "lien": "https://candidat.francetravail.fr/offres/recherche/detail/5661603"
    },
    {
        "titre": "Chef de Projet Télécom Radio",
        "entreprise": "AGH Consulting",
        "lieu": "Clermont-Ferrand (63)",
        "type": "CDI/Freelance",
        "source": "Free-Work",
        "lien": "https://www.free-work.com/fr/tech-it/job-mission/responsable-telecom/chef-de-projet-telecom-radio-1"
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
• 8 annonces Négociateur Site Radio
• 9 annonces Chef de Projet Site Radio
• Sources : France Travail, VINCI Jobs, Free-Work
⚠️ Plusieurs annonces France Travail datent de 2025 : vérifier qu'elles sont toujours actives avant de postuler.

🔄 Relance ce script demain pour de nouvelles annonces.
━━━━━━━━━━━━━━━━━━━━━━━━━━""")

print("✅ Tous les messages envoyés sur Telegram !")
