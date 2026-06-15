from django.test import TestCase
from django.urls import reverse


class CoreViewsTests(TestCase):
    def test_home_page_contains_links(self):
        response = self.client.get(reverse('home'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Cadastro')
        self.assertContains(response, 'Login')

    def test_cadastro_saves_data_and_shows_success_page(self):
        response = self.client.post(
            reverse('cadastro'),
            {
                'nome': 'Ana Silva',
                'cpf': '12345678900',
                'data_nascimento': '2000-01-15',
                'ocupacao': ['Discente', 'Docente'],
            },
            follow=True,
        )

        self.assertRedirects(response, reverse('sucesso'))
        self.assertContains(response, 'Ana Silva')
        self.assertContains(response, '12345678900')
        self.assertContains(response, 'Discente')
        self.assertContains(response, 'Docente')

    def test_login_with_valid_credentials_redirects_to_profile(self):
        response = self.client.post(
            reverse('login'),
            {'email': 'admin@email.com', 'senha': '123'},
        )

        self.assertRedirects(response, reverse('perfil'))

    def test_login_with_invalid_credentials_redirects_to_login(self):
        response = self.client.post(
            reverse('login'),
            {'email': 'wrong@email.com', 'senha': 'wrong'},
        )

        self.assertRedirects(response, reverse('login'))
