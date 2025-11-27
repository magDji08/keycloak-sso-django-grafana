# 🔐 Guide SSO Complet - Keycloak + Django + Grafana

## 📋 Architecture du Projet

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        ARCHITECTURE SSO                                  │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│                         ┌──────────────────┐                            │
│                         │   UTILISATEUR    │                            │
│                         │    (Browser)     │                            │
│                         └────────┬─────────┘                            │
│                                  │                                       │
│              ┌───────────────────┼───────────────────┐                  │
│              │                   │                   │                  │
│              ▼                   ▼                   ▼                  │
│    ┌─────────────────┐  ┌──────────────┐  ┌─────────────────┐          │
│    │   DJANGO APP    │  │   KEYCLOAK   │  │    GRAFANA      │          │
│    │  TaskManager    │  │    (SSO)     │  │   Dashboard     │          │
│    │                 │  │              │  │                 │          │
│    │  Port: 8000     │  │  Port: 8080  │  │   Port: 3000    │          │
│    │                 │  │              │  │                 │          │
│    │  Client OIDC:   │  │  Realm:      │  │  Client OIDC:   │          │
│    │  django-task    │◄─┤  taskmanager ├─►│  grafana        │          │
│    │  manager        │  │              │  │                 │          │
│    └─────────────────┘  └──────────────┘  └─────────────────┘          │
│                                                                          │
│    ════════════════════════════════════════════════════════════════     │
│                                                                          │
│    FLUX SSO:                                                            │
│    1. User accède à Django → Redirigé vers Keycloak                    │
│    2. User se connecte sur Keycloak                                     │
│    3. Session SSO créée dans Keycloak                                   │
│    4. User accède à Grafana → Session SSO déjà active                  │
│    5. Grafana authentifie automatiquement (pas de re-login!)           │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 🚀 Étape 1 : Démarrer les services

```powershell
# Dans le dossier du projet
cd "V:\Master 2\Web Avance DEVOIR\Keycloak"

# Démarrer Keycloak + Grafana
docker-compose up -d

# Vérifier que les containers tournent
docker ps
```

**Services disponibles :**
| Service | URL | Credentials |
|---------|-----|-------------|
| Keycloak | http://localhost:8080 | admin / admin |
| Grafana | http://localhost:3000 | (via SSO) |
| Django | http://localhost:8000 | (via SSO) |

---

## 🔧 Étape 2 : Configuration Keycloak

### 2.1 Accéder à Keycloak Admin

1. Ouvrir http://localhost:8080
2. Cliquer sur "Administration Console"
3. Se connecter avec `admin` / `admin`

### 2.2 Créer le Realm (si pas déjà fait)

1. Cliquer sur le dropdown "master" en haut à gauche
2. Cliquer "Create Realm"
3. Nom : `taskmanager`
4. Cliquer "Create"

### 2.3 Créer le Client Django (si pas déjà fait)

1. Aller dans **Clients** → **Create client**
2. Configuration :
   - **Client ID** : `django-taskmanager`
   - **Client Protocol** : `openid-connect`
   - **Root URL** : `http://localhost:8000`

3. Cliquer **Next**, puis activer :
   - ✅ Client authentication : ON
   - ✅ Authorization : OFF
   - ✅ Standard flow : ON
   - ✅ Direct access grants : ON

4. Cliquer **Next**, puis configurer :
   - **Valid redirect URIs** : `http://localhost:8000/*`
   - **Valid post logout redirect URIs** : `http://localhost:8000/*`
   - **Web origins** : `http://localhost:8000`

5. Cliquer **Save**

6. Aller dans l'onglet **Credentials** et copier le **Client Secret**
   - Mettre à jour `OIDC_RP_CLIENT_SECRET` dans Django settings.py

### 2.4 ⭐ Créer le Client Grafana (NOUVEAU)

1. Aller dans **Clients** → **Create client**
2. Configuration :
   - **Client ID** : `grafana`
   - **Client Protocol** : `openid-connect`
   - **Root URL** : `http://localhost:3000`

3. Cliquer **Next**, puis activer :
   - ✅ Client authentication : ON
   - ✅ Standard flow : ON

4. Cliquer **Next**, puis configurer :
   - **Valid redirect URIs** : 
     ```
     http://localhost:3000/*
     http://localhost:3000/login/generic_oauth
     ```
   - **Valid post logout redirect URIs** : 
     ```
     http://localhost:3000/*
     http://localhost:3000/login
     ```
   - **Web origins** : `http://localhost:3000`

5. Cliquer **Save**

6. Aller dans l'onglet **Credentials** :
   - Copier le **Client Secret**
   - **IMPORTANT** : Mettre à jour le `docker-compose.yml` avec ce secret :
     ```yaml
     - GF_AUTH_GENERIC_OAUTH_CLIENT_SECRET=<votre_secret_ici>
     ```

### 2.5 Créer un Utilisateur de Test

1. Aller dans **Users** → **Add user**
2. Configuration :
   - **Username** : `testuser`
   - **Email** : `test@example.com`
   - **First Name** : `Test`
   - **Last Name** : `User`
   - **Email verified** : ON

3. Cliquer **Create**

4. Aller dans l'onglet **Credentials** :
   - Cliquer **Set password**
   - Password : `test123`
   - Temporary : OFF
   - Cliquer **Save**

---

## 🐍 Étape 3 : Démarrer Django

```powershell
# Dans un autre terminal
cd "V:\Master 2\Web Avance DEVOIR\Keycloak\TaskManager"
.\venv\Scripts\activate
python manage.py runserver
```

---

## ✅ Étape 4 : Tester le SSO

### Test 1 : Connexion via Django

1. Ouvrir http://localhost:8000
2. Cliquer "Se connecter avec Keycloak"
3. Se connecter avec `testuser` / `test123`
4. ✅ Vous êtes connecté à Django !

### Test 2 : SSO vers Grafana (SANS re-login!)

1. **Sans vous déconnecter de Django**
2. Ouvrir http://localhost:3000 dans le même navigateur
3. Cliquer "Sign in with Keycloak"
4. ✅ **Vous êtes automatiquement connecté** (pas de formulaire de login!)

C'est ça le SSO ! Une seule authentification, plusieurs applications.

### Test 3 : Single Logout

1. Se déconnecter de Django (cliquer Déconnexion)
2. Retourner sur Grafana et rafraîchir
3. ✅ Session terminée sur les deux applications

---

## 📊 Tableau de bord Grafana

Une fois connecté à Grafana, vous pouvez :

1. **Créer un Dashboard** : Home → Dashboards → New Dashboard
2. **Vérifier votre profil SSO** : Icône profil → Profile
   - Vous verrez que votre compte vient de Keycloak

---

## 🔍 Vérification du SSO

### Dans Keycloak Admin Console

1. Aller dans **Sessions** (menu de gauche)
2. Vous verrez les sessions actives pour :
   - `django-taskmanager`
   - `grafana`
3. Les deux clients partagent la même session Keycloak !

### Tokens JWT

Les tokens contiennent :
```json
{
  "iss": "http://localhost:8080/realms/taskmanager",
  "aud": ["django-taskmanager", "grafana"],
  "sub": "user-uuid",
  "preferred_username": "testuser",
  "email": "test@example.com"
}
```

---

## 🛠️ Dépannage

### Erreur "Invalid redirect URI"
- Vérifier que les URLs dans Keycloak correspondent exactement
- Attention aux `/` finaux

### Grafana ne se connecte pas
1. Vérifier le secret client dans docker-compose.yml
2. Redémarrer Grafana : `docker-compose restart grafana`
3. Vérifier les logs : `docker logs grafana`

### Session non partagée
- Utiliser le même navigateur pour les deux apps
- Vider le cache/cookies et réessayer

---

## 📁 Structure du Projet

```
Keycloak/
├── docker-compose.yml      # Keycloak + Grafana
├── GUIDE_SSO_COMPLET.md   # Ce guide
├── ARCHITECTURE.md         # Schéma d'architecture
├── CAHIER_DES_CHARGES.md  # Documentation complète
├── README.md              # Instructions rapides
└── TaskManager/           # Application Django
    ├── manage.py
    ├── taskmanager/       # Configuration Django
    │   ├── settings.py    # Config OIDC
    │   ├── urls.py
    │   └── oidc.py        # Logout Keycloak
    ├── tasks/             # App de gestion des tâches
    └── templates/         # Interface moderne
```

---

## 🎯 Résumé pour la Démo

1. **Montrer l'architecture** : 3 services (Keycloak, Django, Grafana)
2. **Démo SSO** :
   - Se connecter sur Django → Keycloak
   - Aller sur Grafana → Connecté automatiquement !
3. **Expliquer le flux OIDC** :
   - Authorization Code Flow
   - Tokens JWT
   - Session partagée dans Keycloak
4. **Montrer les sessions** dans Keycloak Admin

**C'est exactement ce que demande le sujet !** ✅
