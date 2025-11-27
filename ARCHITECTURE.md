# 🏗️ Architecture du Système SSO Multi-Applications

## Vue d'ensemble

```
┌──────────────────────────────────────────────────────────────────────────────────────┐
│                           ARCHITECTURE SSO MULTI-APPLICATIONS                         │
│                    TaskManager (Django) + Grafana + Keycloak (OIDC)                  │
└──────────────────────────────────────────────────────────────────────────────────────┘


                                    ┌─────────────────┐
                                    │   Navigateur    │
                                    │   (Utilisateur) │
                                    └────────┬────────┘
                                             │
              ┌──────────────────────────────┼──────────────────────────────┐
              │                              │                              │
              ▼                              ▼                              ▼
   ┌──────────────────┐           ┌──────────────────┐           ┌──────────────────┐
   │                  │           │                  │           │                  │
   │  Django App      │           │    Keycloak      │           │    Grafana       │
   │  TaskManager     │           │   (IdP Central)  │           │   Dashboard      │
   │  (Port 8000)     │           │   (Port 8080)    │           │   (Port 3000)    │
   │                  │           │                  │           │                  │
   │  ┌────────────┐  │           │  ┌────────────┐  │           │  ┌────────────┐  │
   │  │   Tasks    │  │  ◄──────► │  │  Realm:    │  │ ◄───────► │  │ Dashboards │  │
   │  │   App      │  │   OIDC    │  │ taskmanager│  │   OAuth2  │  │  Metrics   │  │
   │  └────────────┘  │           │  └────────────┘  │           │  └────────────┘  │
   │                  │           │                  │           │                  │
   │  ┌────────────┐  │           │  ┌────────────┐  │           │  ┌────────────┐  │
   │  │  mozilla-  │  │           │  │   SSO      │  │           │  │  Generic   │  │
   │  │  django-   │  │           │  │  Session   │  │           │  │   OAuth    │  │
   │  │  oidc      │  │           │  │  Partagée  │  │           │  │  Provider  │  │
   │  └────────────┘  │           │  └────────────┘  │           │  └────────────┘  │
   │                  │           │                  │           │                  │
   │  Client:         │           │  Clients:        │           │  Client:         │
   │  django-         │           │  - django-       │           │  grafana         │
   │  taskmanager     │           │    taskmanager   │           │                  │
   │                  │           │  - grafana       │           │                  │
   └────────┬─────────┘           └──────────────────┘           └──────────────────┘
            │                                                              
            ▼                                                              
   ┌──────────────────┐                                                    
   │    SQLite DB     │                                                    
   │   (db.sqlite3)   │                                                    
   │                  │                                                    
   │  ┌────────────┐  │                                                    
   │  │   Users    │  │  ◄─── Auto-provisioning depuis Keycloak            
   │  │Categories  │  │                                                    
   │  │   Tasks    │  │                                                    
   │  └────────────┘  │                                                    
   └──────────────────┘                                                    
```

## 🔄 Flux SSO (Single Sign-On)

```
┌──────────────────────────────────────────────────────────────────────────────────────┐
│                         DÉMONSTRATION SSO ENTRE 2 APPLICATIONS                        │
└──────────────────────────────────────────────────────────────────────────────────────┘

                    1ère Application (Django)           2ème Application (Grafana)
                    
 Utilisateur              Django          Keycloak              Grafana
     │                       │                │                     │
     │ 1. Accès Django       │                │                     │
     │ ─────────────────────>│                │                     │
     │                       │                │                     │
     │ 2. Redirect Keycloak  │                │                     │
     │ <─────────────────────│                │                     │
     │                       │                │                     │
     │ 3. Page Login         │                │                     │
     │ ────────────────────────────────────►  │                     │
     │                       │                │                     │
     │ 4. Saisie credentials │                │                     │
     │ ────────────────────────────────────►  │                     │
     │                       │                │                     │
     │         ★ Session SSO créée ★          │                     │
     │                       │                │                     │
     │ 5. Redirect + Token   │                │                     │
     │ <──────────────────────────────────────│                     │
     │                       │                │                     │
     │ 6. Auth Django OK     │                │                     │
     │ <─────────────────────│                │                     │
     │                       │                │                     │
     │                       │                │                     │
     │ ═══════════════════════════════════════════════════════════════
     │                    SSO EN ACTION (pas de re-login)           │
     │ ═══════════════════════════════════════════════════════════════
     │                       │                │                     │
     │ 7. Accès Grafana      │                │                     │
     │ ──────────────────────────────────────────────────────────► │
     │                       │                │                     │
     │ 8. Redirect Keycloak  │                │                     │
     │ <──────────────────────────────────────────────────────────  │
     │                       │                │                     │
     │ 9. Session détectée!  │                │                     │
     │    (PAS de login)     │                │                     │
     │ ────────────────────────────────────►  │                     │
     │                       │                │                     │
     │ 10. Auto-Redirect     │                │                     │
     │     + Token Grafana   │                │                     │
     │ <──────────────────────────────────────│                     │
     │                       │                │                     │
     │ 11. Auth Grafana OK   │                │                     │
     │     (SANS RE-LOGIN!)  │                │                     │
     │ <──────────────────────────────────────────────────────────  │
     │                       │                │                     │

              ★ L'utilisateur est connecté aux 2 apps avec 1 seul login! ★
```

## Composants

### 1. Navigateur (Client)
- Interface utilisateur
- Stocke les cookies de session
- Suit les redirections HTTP

### 2. Django Application - TaskManager (Relying Party #1)
- **Port** : 8000
- **Framework** : Django 4.2+
- **Rôle** : Application métier (gestion des tâches)
- **Protocole** : OIDC (mozilla-django-oidc)
- **Client Keycloak** : `django-taskmanager`
- **Fonctionnalités** : Tâches, Catégories, Filtres

### 3. Grafana Dashboard (Relying Party #2)
- **Port** : 3000
- **Version** : 10.2.0
- **Rôle** : Plateforme de visualisation/monitoring
- **Protocole** : OAuth2/OIDC (Generic OAuth)
- **Client Keycloak** : `grafana`
- **Fonctionnalités** : Dashboards, Métriques, Alerting

### 4. Keycloak (OpenID Provider - IdP Central)
- **Port** : 8080
- **Version** : 22+
- **Rôle** : Serveur d'identité centralisé (SSO)
- **Protocole** : OpenID Connect
- **Realm** : `taskmanager`
- **Clients gérés** : `django-taskmanager`, `grafana`

### 5. Base de données SQLite
- Stocke les utilisateurs Django (synchronisés depuis Keycloak)
- Stocke les tâches et catégories des utilisateurs

---

## Flux d'authentification détaillé

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│                         FLUX AUTHORIZATION CODE                                   │
└──────────────────────────────────────────────────────────────────────────────────┘

 Utilisateur              Django                    Keycloak
     │                       │                          │
     │ 1. GET /tasks/        │                          │
     │ ─────────────────────>│                          │
     │                       │                          │
     │ 2. 302 Redirect       │                          │
     │    /oidc/authenticate │                          │
     │ <─────────────────────│                          │
     │                       │                          │
     │ 3. GET /oidc/authenticate                        │
     │ ─────────────────────>│                          │
     │                       │                          │
     │ 4. 302 Redirect to Keycloak                      │
     │    /realms/taskmanager/protocol/openid-connect/auth
     │    ?response_type=code                           │
     │    &client_id=django-taskmanager                 │
     │    &redirect_uri=http://localhost:8000/oidc/callback/
     │    &scope=openid email profile                   │
     │    &state=random_state                           │
     │ <─────────────────────│                          │
     │                       │                          │
     │ 5. GET /auth (Keycloak)                          │
     │ ────────────────────────────────────────────────>│
     │                       │                          │
     │ 6. 200 OK (Login Page)                           │
     │ <────────────────────────────────────────────────│
     │                       │                          │
     │ 7. POST credentials                              │
     │ ────────────────────────────────────────────────>│
     │                       │                          │
     │ 8. 302 Redirect to Django                        │
     │    /oidc/callback/?code=AUTH_CODE&state=...      │
     │ <────────────────────────────────────────────────│
     │                       │                          │
     │ 9. GET /oidc/callback/?code=...                  │
     │ ─────────────────────>│                          │
     │                       │                          │
     │                       │ 10. POST /token          │
     │                       │     code=AUTH_CODE       │
     │                       │     client_id=...        │
     │                       │     client_secret=...    │
     │                       │ ────────────────────────>│
     │                       │                          │
     │                       │ 11. 200 OK               │
     │                       │     { access_token,      │
     │                       │       id_token,          │
     │                       │       refresh_token }    │
     │                       │ <────────────────────────│
     │                       │                          │
     │                       │ 12. GET /userinfo        │
     │                       │     Bearer: access_token │
     │                       │ ────────────────────────>│
     │                       │                          │
     │                       │ 13. 200 OK               │
     │                       │     { sub, email,        │
     │                       │       name, ... }        │
     │                       │ <────────────────────────│
     │                       │                          │
     │                       │ 14. Créer/MAJ User       │
     │                       │     Créer Session        │
     │                       │                          │
     │ 15. 302 Redirect      │                          │
     │     /tasks/           │                          │
     │     Set-Cookie: session                          │
     │ <─────────────────────│                          │
     │                       │                          │
     │ 16. GET /tasks/       │                          │
     │     Cookie: session   │                          │
     │ ─────────────────────>│                          │
     │                       │                          │
     │ 17. 200 OK            │                          │
     │     (Liste des tâches)│                          │
     │ <─────────────────────│                          │
     │                       │                          │
```

---

## Flux de déconnexion (Logout global)

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│                              FLUX LOGOUT SSO                                      │
└──────────────────────────────────────────────────────────────────────────────────┘

 Utilisateur              Django                    Keycloak
     │                       │                          │
     │ 1. GET /oidc/logout   │                          │
     │ ─────────────────────>│                          │
     │                       │                          │
     │                       │ 2. Détruit session       │
     │                       │    Django locale         │
     │                       │                          │
     │ 3. 302 Redirect to Keycloak                      │
     │    /realms/taskmanager/protocol/openid-connect/logout
     │    ?id_token_hint=...                            │
     │    &post_logout_redirect_uri=http://localhost:8000/
     │    &client_id=django-taskmanager                 │
     │ <─────────────────────│                          │
     │                       │                          │
     │ 4. GET /logout (Keycloak)                        │
     │ ────────────────────────────────────────────────>│
     │                       │                          │
     │                       │ 5. Détruit session       │
     │                       │    SSO globale           │
     │                       │                          │
     │ 6. 302 Redirect to Django                        │
     │    / (page d'accueil)                            │
     │ <────────────────────────────────────────────────│
     │                       │                          │
     │ 7. GET /              │                          │
     │ ─────────────────────>│                          │
     │                       │                          │
     │ 8. 200 OK             │                          │
     │    (Page d'accueil)   │                          │
     │ <─────────────────────│                          │
```

---

## Structure des Tokens JWT

### ID Token (Exemple)

```json
{
  "header": {
    "alg": "RS256",
    "typ": "JWT",
    "kid": "key-id"
  },
  "payload": {
    "exp": 1700003599,
    "iat": 1699999999,
    "auth_time": 1699999990,
    "jti": "unique-token-id",
    "iss": "http://localhost:8080/realms/taskmanager",
    "aud": "django-taskmanager",
    "sub": "user-uuid",
    "typ": "ID",
    "azp": "django-taskmanager",
    "session_state": "session-uuid",
    "acr": "1",
    "email_verified": true,
    "name": "Test User",
    "preferred_username": "testuser",
    "given_name": "Test",
    "family_name": "User",
    "email": "testuser@example.com"
  },
  "signature": "..."
}
```

---

## Configuration des URLs OIDC

| Endpoint | URL Keycloak |
|----------|--------------|
| Authorization | `http://localhost:8080/realms/taskmanager/protocol/openid-connect/auth` |
| Token | `http://localhost:8080/realms/taskmanager/protocol/openid-connect/token` |
| UserInfo | `http://localhost:8080/realms/taskmanager/protocol/openid-connect/userinfo` |
| JWKS | `http://localhost:8080/realms/taskmanager/protocol/openid-connect/certs` |
| Logout | `http://localhost:8080/realms/taskmanager/protocol/openid-connect/logout` |

---

## Configuration des Clients Keycloak

### Client Django (django-taskmanager)

| Paramètre | Valeur |
|-----------|--------|
| Client ID | `django-taskmanager` |
| Client Protocol | `openid-connect` |
| Access Type | `confidential` |
| Valid Redirect URIs | `http://localhost:8000/*` |
| Web Origins | `http://localhost:8000` |

### Client Grafana (grafana)

| Paramètre | Valeur |
|-----------|--------|
| Client ID | `grafana` |
| Client Protocol | `openid-connect` |
| Access Type | `confidential` |
| Valid Redirect URIs | `http://localhost:3000/*` |
| Web Origins | `http://localhost:3000` |

---

## Modèle de données

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│                              MODÈLE DE DONNÉES                                    │
└──────────────────────────────────────────────────────────────────────────────────┘

                         ┌─────────────────────────┐
                         │   Keycloak User         │
                         │   (Realm: taskmanager)  │
                         ├─────────────────────────┤
                         │ id          : UUID      │
                         │ username    : String    │
                         │ email       : String    │
                         │ firstName   : String    │
                         │ lastName    : String    │
                         │ enabled     : Boolean   │
                         │ credentials : [...]     │
                         └───────────┬─────────────┘
                                     │
                     Auto-provisioning (1er login OIDC)
                                     │
                                     ▼
 ┌─────────────────────────┐         ┌─────────────────────────┐
 │        User             │         │       Category          │
 │   (Django auth_user)    │         │   (tasks_category)      │
 ├─────────────────────────┤         ├─────────────────────────┤
 │ id          : Integer   │◄────────│ id          : Integer   │
 │ username    : String    │    1:N  │ name        : String    │
 │ email       : String    │         │ color       : String    │
 │ first_name  : String    │         │ icon        : String    │
 │ last_name   : String    │         │ user_id     : FK(User)  │
 │ is_active   : Boolean   │         └─────────────────────────┘
 │ date_joined : DateTime  │                      │
 └───────────┬─────────────┘                      │
             │                                    │
             │ 1:N                                │ 1:N (optionnel)
             ▼                                    ▼
 ┌──────────────────────────────────────────────────────────────┐
 │                           Task                                │
 │                       (tasks_task)                            │
 ├──────────────────────────────────────────────────────────────┤
 │ id          : Integer      │  priority    : String           │
 │ title       : String       │  description : Text             │
 │ done        : Boolean      │  due_date    : Date (nullable)  │
 │ user_id     : FK(User)     │  category_id : FK(Category)     │
 │ created_at  : DateTime     │                                 │
 │ updated_at  : DateTime     │                                 │
 └──────────────────────────────────────────────────────────────┘
```

---

## Ports et URLs

| Service | URL | Description |
|---------|-----|-------------|
| **Django** | http://localhost:8000 | Application TaskManager |
| Django Tasks | http://localhost:8000/tasks/ | Liste des tâches |
| Django Catégories | http://localhost:8000/categories/ | Gestion des catégories |
| Django Login | http://localhost:8000/oidc/authenticate/ | Initie l'auth OIDC |
| Django Logout | http://localhost:8000/oidc/logout/ | Déconnexion globale |
| **Grafana** | http://localhost:3000 | Dashboard & Monitoring |
| Grafana Login | http://localhost:3000/login | Login (OAuth Keycloak) |
| **Keycloak** | http://localhost:8080 | Console d'administration |
| Keycloak Account | http://localhost:8080/realms/taskmanager/account/ | Compte utilisateur |

---

## Sécurité

### Mesures de sécurité implémentées

1. **HTTPS** (à configurer en production)
2. **CSRF Protection** (Django)
3. **Session sécurisée** (cookies HttpOnly)
4. **Tokens signés** (RS256)
5. **Client confidential** (secret requis)
6. **Validation des redirect URIs**

### Recommandations pour la production

- [ ] Activer HTTPS sur Django et Keycloak
- [ ] Utiliser des secrets forts
- [ ] Configurer les CORS correctement
- [ ] Limiter les redirect URIs exactes
- [ ] Activer la vérification SSL (`OIDC_VERIFY_SSL = True`)
- [ ] Configurer le refresh token rotation

---

## 🐳 Docker Compose - Services

```yaml
Services:
  ┌─────────────────────────────────────────────────────────────┐
  │                     sso-network (bridge)                    │
  ├──────────────────┬────────────────────┬─────────────────────┤
  │    keycloak      │                    │      grafana        │
  │   Port: 8080     │                    │    Port: 3000       │
  │   Image:         │                    │    Image:           │
  │   keycloak:22    │                    │    grafana:10.2     │
  │                  │                    │                     │
  │   Volume:        │                    │    Volume:          │
  │   keycloak-data  │                    │    grafana-data     │
  └──────────────────┴────────────────────┴─────────────────────┘
                              │
                              │ Connexion OIDC
                              ▼
                    ┌──────────────────┐
                    │  Django (local)  │
                    │   Port: 8000     │
                    │   (hors Docker)  │
                    └──────────────────┘
```

---

*Document mis à jour pour le mini-projet Web Avancé - SSO Multi-Applications*
*Groupe 1 – Gestion centralisée des identités avec Keycloak*
