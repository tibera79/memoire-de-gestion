# utilisateurs/views.py
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

from rest_framework import viewsets

from utilisateurs.models import Utilisateur
from utilisateurs.serializers import UtilisateurSerializer


class UtilisateurViewSet(viewsets.ModelViewSet):
    queryset = Utilisateur.objects.all()
    serializer_class = UtilisateurSerializer

@csrf_exempt
def login_view(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            email = data.get("email")
            password = data.get("password")


            try:
                # Recherche de l'utilisateur
                user = Utilisateur.objects.get(email=email)

                # Vérification du mot de passe
                if user.motdepasse == password:
                    # Connexion réussie
                    user.authentifie = True
                    user.save()

                    return JsonResponse({
                        "success": True,
                        "message": "Connexion réussie",
                        "user": {
                            "id": user.id,
                            "nom": user.nom,
                            "prenom": user.prenom,
                            "email": user.email,
                            # enleve en com pour ta bd
                            "role": user.role
                        }
                    }, status=200)  # 200 pour succès
                else:
                    # Mot de passe incorrect
                    return JsonResponse({
                        "success": False,
                        "message": "Identifiants invalides"
                    }, status=401)  # 401 pour authentification échouée

            except Utilisateur.DoesNotExist:
                # Utilisateur non trouvé
                return JsonResponse({
                    "success": False,
                    "message": "Identifiants invalides"
                }, status=401)  # 401 pour authentification échouée

        except json.JSONDecodeError:
            # JSON invalide
            return JsonResponse({
                "success": False,
                "message": "Données JSON invalides"
            }, status=400)  # 400 pour mauvaise requête
    # Méthode non autorisée (GET, PUT, etc.)
    return JsonResponse({
        "success": False,
        "message": "Méthode non autorisée"
    }, status=405)  # 405 pour méthode non supportée



