# utilisateurs/tests.py
import json
from django.test import TestCase, Client
from django.urls import reverse
from .models import Utilisateur


class LoginViewTests(TestCase):

    def setUp(self):
        self.client = Client()
        self.login_url = reverse('login')  # Assurez-vous que 'login' est le nom de votre URL

        # Créez un utilisateur avec votre modèle personnalisé
        self.user = Utilisateur.objects.create(
            nom="Doe",
            prenom="John",
            email="test@example.com",
            motdepasse="testpassword123",  # Mot de passe en clair
            role="etudiant",
            authentifie=False
        )

    # Ajoutez cette méthode à votre classe de test
    def test_user_creation_verification(self):
        """Vérifie spécifiquement que l'utilisateur est bien créé"""
        print("=== TEST: Vérification création utilisateur ===")

        # Comptez le nombre d'utilisateurs
        count_before = Utilisateur.objects.count()
        print(f"Utilisateurs avant setUp: {count_before}")

        # Vérifiez que l'utilisateur de setUp existe
        try:
            user = Utilisateur.objects.get(email='test@example.com')
            print(f"✅ Utilisateur trouvé: {user.email}")
            print(f"   Nom: {user.nom}")
            print(f"   Prénom: {user.prenom}")
            print(f"   Rôle: {user.role}")
            print(f"   Mot de passe: {user.motdepasse}")

            # Vérifications
            self.assertEqual(user.nom, "Doe")
            self.assertEqual(user.prenom, "John")
            self.assertEqual(user.role, "etudiant")
            self.assertEqual(user.motdepasse, "testpassword123")

        except Utilisateur.DoesNotExist:
            print("❌ ERREUR: Utilisateur non trouvé dans la base!")
            self.fail("L'utilisateur de test n'a pas été créé")
    def test_login_successful(self):
        """Test de connexion réussie avec les bons identifiants"""
        data = {
            'email': 'test@example.com',
            'motdepasse': 'testpassword123'  # Doit correspondre à motdepasse
        }

        response = self.client.post(
            self.login_url,
            data=json.dumps(data),
            content_type='application/json'
        )

        print(f"Status: {response.status_code}")
        print(f"Content: {response.content}")

        self.assertEqual(response.status_code, 200)

        response_data = response.json()
        self.assertTrue(response_data['success'])
        self.assertEqual(response_data['user']['email'], 'test@example.com')
        self.assertEqual(response_data['user']['role'], 'etudiant')

