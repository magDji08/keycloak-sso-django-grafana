# 📘 Guide Complet - TaskManager avec Keycloak SSO

## Table des matières
1. [Introduction](#introduction)
2. [Prérequis](#prérequis)
3. [Installation de Keycloak](#installation-de-keycloak)
4. [Configuration de Keycloak](#configuration-de-keycloak)
5. [Installation de Django](#installation-de-django)
6. [Explication du Flux OIDC](#explication-du-flux-oidc)
7. [Tests et Démonstration](#tests-et-démonstration)
8. [Dépannage](#dépannage)

---

## Introduction

### Qu'est-ce que le SSO (Single Sign-On) ?

Le **SSO** (Single Sign-On) est une méthode d'authentification qui permet à un utilisateur de se connecter une seule fois et d'accéder à plusieurs applications sans avoir à se reconnecter.

**Avantages :**
- ✅ Une seule paire identifiant/mot de passe
- ✅ Expérience utilisateur améliorée
- ✅ Gestion centralisée des utilisateurs
- ✅ Sécurité renforcée

### Qu'est-ce que Keycloak ?

**Keycloak** est une solution open-source de gestion d'identité et d'accès (IAM) développée par Red Hat. Il supporte :
- OpenID Connect (OIDC)
- SAML 2.0
- OAuth 2.0
- LDAP/Active Directory

### Qu'est-ce qu'OpenID Connect (OIDC) ?

**OIDC** est un protocole d'authentification basé sur OAuth 2.0. Il permet :
- D'authentifier les utilisateurs
- De récupérer leurs informations (claims)
- D'utiliser des tokens JWT sécurisés

---

## Prérequis

### Logiciels requis

| Logiciel | Version | Usage |
|----------|---------|-------|
| Python | 3.10+ | Backend Django |
| Docker | 20+ | Conteneur Keycloak |
| Docker Compose | 2.0+ | Orchestration |

### Vérification des prérequis

```powershell
# Vérifier Python
python --version

# Vérifier Docker
docker --version

# Vérifier Docker Compose
docker compose version
```

---

## Installation de Keycloak

### Étape 1 : Lancer Keycloak avec Docker

```powershell
# Se placer dans le dossier du projet
cd "v:\Master 2\Web Avance DEVOIR\Keycloak"

# Lancer Keycloak
docker compose up -d

# Vérifier que le conteneur tourne
docker ps
```

### Étape 2 : Accéder à la console Keycloak

1. Ouvrir le navigateur : **http://localhost:8080**
2. Cliquer sur **Administration Console**
3. Se connecter avec :
   - **Username** : `admin`
   - **Password** : `admin`

---

## Configuration de Keycloak

### Étape 1 : Créer un Realm

1. Cliquer sur le menu déroulant **master** (en haut à gauche)
2. Cliquer sur **Create Realm**
3. Remplir :
   - **Realm name** : `taskmanager`
4. Cliquer sur **Create**

> 💡 Un **Realm** est un espace isolé qui contient ses propres utilisateurs, clients et configurations.

### Étape 2 : Créer un Utilisateur

1. Menu gauche → **Users**
2. Cliquer sur **Add user**
3. Remplir :
   - **Username** : `testuser`
   - **Email** : `testuser@example.com`
   - **First name** : `Test`
   - **Last name** : `User`
   - **Email verified** : ✅ ON
4. Cliquer sur **Create**

#### Définir le mot de passe :

1. Aller dans l'onglet **Credentials**
2. Cliquer sur **Set password**
3. Entrer :
   - **Password** : `password123`
   - **Password confirmation** : `password123`
   - **Temporary** : ❌ OFF (désactivé)
4. Cliquer sur **Save** puis **Save password**

### Étape 3 : Créer un Client OIDC

1. Menu gauche → **Clients**
2. Cliquer sur **Create client**
3. **General Settings** :
   - **Client type** : OpenID Connect
   - **Client ID** : `django-taskmanager`
4. Cliquer sur **Next**
5. **Capability config** :
   - **Client authentication** : ✅ ON
   - **Authorization** : ❌ OFF
   - **Authentication flow** : ✅ Standard flow
6. Cliquer sur **Next**
7. **Login settings** :
   - **Root URL** : `http://localhost:8000`
   - **Home URL** : `http://localhost:8000`
   - **Valid redirect URIs** : `http://localhost:8000/*`
   - **Valid post logout redirect URIs** : `http://localhost:8000/*`
   - **Web origins** : `http://localhost:8000`
8. Cliquer sur **Save**

### Étape 4 : Récupérer le Client Secret

1. Aller dans l'onglet **Credentials** du client
2. Copier la valeur de **Client secret**
3. **IMPORTANT** : Mettre à jour le fichier `settings.py` :

```python
OIDC_RP_CLIENT_SECRET = 'votre-client-secret-copié-ici'
```

### Capture d'écran de la configuration

```
┌─────────────────────────────────────────────────────────────┐
│ Keycloak Admin Console                                       │
├─────────────────────────────────────────────────────────────┤
│ Realm: taskmanager                                           │
│                                                              │
│ Client: django-taskmanager                                   │
│   ├─ Client ID: django-taskmanager                          │
│   ├─ Client Protocol: openid-connect                         │
│   ├─ Access Type: confidential                               │
│   ├─ Valid Redirect URIs: http://localhost:8000/*           │
│   └─ Web Origins: http://localhost:8000                      │
│                                                              │
│ User: testuser                                               │
│   ├─ Email: testuser@example.com                            │
│   └─ Password: password123                                   │
└─────────────────────────────────────────────────────────────┘
```

---

## Installation de Django

### Étape 1 : Créer l'environnement virtuel

```powershell
# Se placer dans le dossier TaskManager
cd "v:\Master 2\Web Avance DEVOIR\Keycloak\TaskManager"

# Créer l'environnement virtuel
python -m venv venv

# Activer l'environnement
.\venv\Scripts\Activate.ps1

# Installer les dépendances
pip install -r requirements.txt
```

### Étape 2 : Configurer le Client Secret

Éditer `taskmanager/settings.py` et remplacer :

```python
OIDC_RP_CLIENT_SECRET = 'votre-client-secret-ici'
```

### Étape 3 : Initialiser la base de données

```powershell
# Créer les migrations
python manage.py makemigrations

# Appliquer les migrations
python manage.py migrate

# (Optionnel) Créer un superuser Django
python manage.py createsuperuser
```

### Étape 4 : Lancer le serveur

```powershell
python manage.py runserver
```

L'application est accessible sur : **http://localhost:8000**

---

## Explication du Flux OIDC

### Schéma du flux d'authentification

```
┌──────────────────────────────────────────────────────────────────────────┐
│                    FLUX OPENID CONNECT (Authorization Code Flow)          │
└──────────────────────────────────────────────────────────────────────────┘

     ┌─────────┐                ┌─────────────┐              ┌───────────┐
     │         │                │             │              │           │
     │  User   │                │   Django    │              │ Keycloak  │
     │         │                │   (RP)      │              │   (OP)    │
     └────┬────┘                └──────┬──────┘              └─────┬─────┘
          │                            │                           │
          │  1. Accède à /tasks/       │                           │
          │ ──────────────────────────>│                           │
          │                            │                           │
          │  2. Redirect vers          │                           │
          │     /oidc/authenticate/    │                           │
          │ <──────────────────────────│                           │
          │                            │                           │
          │  3. Redirect vers Keycloak │                           │
          │ ───────────────────────────────────────────────────────>
          │                            │                           │
          │  4. Affiche page de login  │                           │
          │ <───────────────────────────────────────────────────────
          │                            │                           │
          │  5. Saisit credentials     │                           │
          │ ───────────────────────────────────────────────────────>
          │                            │                           │
          │  6. Redirect avec code     │                           │
          │ <───────────────────────────────────────────────────────
          │                            │                           │
          │  7. Suit la redirection    │                           │
          │ ──────────────────────────>│                           │
          │                            │                           │
          │                            │  8. Échange code → token  │
          │                            │ ─────────────────────────>│
          │                            │                           │
          │                            │  9. Retourne tokens JWT   │
          │                            │ <─────────────────────────│
          │                            │                           │
          │                            │  10. Récupère user info   │
          │                            │ ─────────────────────────>│
          │                            │                           │
          │                            │  11. Retourne claims      │
          │                            │ <─────────────────────────│
          │                            │                           │
          │  12. Crée session Django   │                           │
          │      Redirect vers /tasks/ │                           │
          │ <──────────────────────────│                           │
          │                            │                           │
          │  13. Affiche les tâches    │                           │
          │ <──────────────────────────│                           │
          │                            │                           │
     ┌────┴────┐                ┌──────┴──────┐              ┌─────┴─────┐
     │  User   │                │   Django    │              │ Keycloak  │
     └─────────┘                └─────────────┘              └───────────┘
```

### Explication détaillée des étapes

| Étape | Action | Description |
|-------|--------|-------------|
| 1 | Accès page protégée | L'utilisateur accède à `/tasks/` |
| 2 | Redirection login | Django détecte que l'utilisateur n'est pas connecté |
| 3 | Redirect Keycloak | Django redirige vers l'endpoint d'autorisation Keycloak |
| 4 | Page de login | Keycloak affiche sa page de connexion |
| 5 | Authentification | L'utilisateur saisit son username/password |
| 6 | Authorization Code | Keycloak renvoie un code d'autorisation |
| 7-8 | Échange de code | Django échange le code contre des tokens |
| 9 | Tokens JWT | Keycloak renvoie access_token, id_token, refresh_token |
| 10-11 | User Info | Django récupère les informations utilisateur |
| 12 | Session créée | Django crée une session locale |
| 13 | Accès autorisé | L'utilisateur voit ses tâches |

### Les Tokens JWT

Un **JWT** (JSON Web Token) contient 3 parties :

```
eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IlRlc3QgVXNlciJ9.signature
└──────────── Header ────────────┘└────────── Payload ──────────┘└─ Signature ─┘
```

**Contenu du payload (claims) :**
```json
{
  "sub": "user-id-unique",
  "name": "Test User",
  "email": "testuser@example.com",
  "preferred_username": "testuser",
  "iat": 1699999999,
  "exp": 1700003599
}
```

---

## Tests et Démonstration

### Test 1 : Connexion SSO

1. Ouvrir http://localhost:8000
2. Cliquer sur **Se connecter avec Keycloak**
3. Saisir `testuser` / `password123`
4. Vérifier la redirection vers `/tasks/`

### Test 2 : Accès protégé

1. Ouvrir une nouvelle fenêtre de navigation privée
2. Accéder directement à http://localhost:8000/tasks/
3. Vérifier la redirection automatique vers Keycloak

### Test 3 : Création de tâche

1. Se connecter
2. Cliquer sur **Nouvelle Tâche**
3. Entrer un titre et sauvegarder
4. Vérifier l'affichage dans la liste

### Test 4 : Logout global

1. Se connecter sur Django
2. Cliquer sur **Déconnexion**
3. Vérifier la redirection vers Keycloak puis retour sur Django
4. Tenter d'accéder à `/tasks/` → doit rediriger vers login

### Test 5 : SSO entre applications

1. Se connecter sur Django
2. Ouvrir http://localhost:8080/realms/taskmanager/account/ (console utilisateur Keycloak)
3. Vérifier que vous êtes déjà connecté (même session SSO)

---

## Dépannage

### Erreur : "Invalid redirect URI"

**Solution** : Vérifier que `http://localhost:8000/*` est bien configuré dans les Valid Redirect URIs du client Keycloak.

### Erreur : "Client not found"

**Solution** : Vérifier que le `OIDC_RP_CLIENT_ID` dans Django correspond exactement au Client ID dans Keycloak.

### Erreur : "Invalid client secret"

**Solution** : Copier à nouveau le secret depuis Keycloak → Clients → django-taskmanager → Credentials.

### La déconnexion ne fonctionne pas

**Solution** : Vérifier que `http://localhost:8000/*` est dans Valid Post Logout Redirect URIs.

### L'utilisateur n'est pas créé dans Django

**Solution** : Vérifier que `OIDC_CREATE_USER = True` dans settings.py.

---

## Résumé des concepts clés

| Concept | Définition |
|---------|------------|
| **Realm** | Espace de gestion isolé dans Keycloak |
| **Client** | Application qui utilise Keycloak pour l'authentification |
| **OIDC** | Protocole d'authentification basé sur OAuth 2.0 |
| **SSO** | Authentification unique pour plusieurs applications |
| **JWT** | Token signé contenant les informations utilisateur |
| **Claims** | Informations sur l'utilisateur dans le token |
| **Authorization Code Flow** | Flux sécurisé pour les applications web |

---

## Fichiers du projet

```
Keycloak/
├── docker-compose.yml          # Configuration Docker pour Keycloak
├── README.md                   # Ce fichier
├── ARCHITECTURE.md             # Schéma d'architecture
│
└── TaskManager/
    ├── manage.py               # Script Django
    ├── requirements.txt        # Dépendances Python
    ├── db.sqlite3              # Base de données SQLite
    │
    ├── taskmanager/            # Configuration Django
    │   ├── settings.py         # Paramètres (OIDC config)
    │   ├── urls.py             # Routes principales
    │   └── wsgi.py
    │
    ├── tasks/                  # Application des tâches
    │   ├── models.py           # Modèle Task
    │   ├── views.py            # Vues protégées
    │   ├── forms.py            # Formulaires
    │   ├── urls.py             # Routes tâches
    │   ├── oidc.py             # Logout personnalisé
    │   └── admin.py
    │
    ├── templates/              # Templates HTML
    │   ├── base.html
    │   ├── home.html
    │   └── tasks/
    │       ├── task_list.html
    │       └── task_form.html
    │
    └── static/                 # Fichiers statiques
        └── css/
            └── style.css
```

---

## Auteur et crédits

**Mini-projet réalisé dans le cadre du cours de Web Avancé**

Technologies utilisées :
- Django 4.2
- Keycloak 22
- mozilla-django-oidc
- Bootstrap 5

---

*Dernière mise à jour : Novembre 2024*
