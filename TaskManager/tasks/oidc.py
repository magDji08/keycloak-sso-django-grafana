"""
Configuration personnalisée pour le logout OIDC avec Keycloak.
Ce module gère la déconnexion globale (SSO logout).
"""
from django.conf import settings
from urllib.parse import urlencode


def provider_logout(request):
    """
    Génère l'URL de déconnexion Keycloak pour un logout global.
    
    Cette fonction est appelée par mozilla-django-oidc lors du logout.
    Elle construit l'URL de déconnexion Keycloak avec les paramètres
    nécessaires pour rediriger l'utilisateur après la déconnexion.
    
    Le flux est le suivant:
    1. L'utilisateur clique sur "Déconnexion"
    2. Django détruit la session locale
    3. Django redirige vers Keycloak avec cette URL
    4. Keycloak détruit la session SSO globale
    5. Keycloak redirige vers notre application (page d'accueil)
    
    Returns:
        str: URL de déconnexion Keycloak complète
    """
    # URL de base pour le logout Keycloak
    logout_url = settings.OIDC_OP_LOGOUT_ENDPOINT
    
    # URL de redirection après déconnexion de Keycloak
    redirect_url = request.build_absolute_uri(settings.LOGOUT_REDIRECT_URL)
    
    # Récupérer le token ID de la session (pour le logout hint)
    id_token = request.session.get('oidc_id_token', '')
    
    # Construire les paramètres de logout
    params = {
        'client_id': settings.OIDC_RP_CLIENT_ID,
        'post_logout_redirect_uri': redirect_url,
    }
    
    # Ajouter le token ID si disponible (recommandé pour identifier la session)
    if id_token:
        params['id_token_hint'] = id_token
    
    return f"{logout_url}?{urlencode(params)}"
