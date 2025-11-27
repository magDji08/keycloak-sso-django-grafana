# TaskManager - Gestion des Tâches avec Keycloak SSO

## Description

Mini-application Django de gestion des tâches avec authentification SSO via Keycloak (OpenID Connect).

## Fonctionnalités

- ✅ Authentification via Keycloak (SSO)
- ✅ Liste des tâches personnelles
- ✅ Ajout de nouvelles tâches
- ✅ Marquage des tâches comme terminées
- ✅ Suppression de tâches
- ✅ Logout global (Keycloak + Django)

## Prérequis

- Python 3.10+
- Docker & Docker Compose
- Keycloak 22+

## Installation rapide

```powershell
# 1. Démarrer Keycloak
cd "v:\Master 2\Web Avance DEVOIR\Keycloak"
docker compose up -d

# 2. Configurer l'environnement Python
cd TaskManager
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt

# 3. Initialiser la base de données
python manage.py makemigrations
python manage.py migrate

# 4. Configurer Keycloak (voir README.md)
# 5. Mettre à jour le client secret dans settings.py

# 6. Lancer l'application
python manage.py runserver
```

## Configuration Keycloak

Voir `README.md` pour les instructions détaillées.

## URLs

- Application Django: http://localhost:8000
- Admin Keycloak: http://localhost:8080

## Structure du projet

```
Keycloak/
├── docker-compose.yml
├── README.md
├── ARCHITECTURE.md
└── TaskManager/
    ├── manage.py
    ├── requirements.txt
    ├── taskmanager/
    │   ├── settings.py
    │   └── urls.py
    ├── tasks/
    │   ├── models.py
    │   ├── views.py
    │   └── oidc.py
    └── templates/
        └── ...
```

## Auteur

Projet réalisé dans le cadre du cours de Web Avancé - Master 2
