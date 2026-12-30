from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from tasks.models import Task


class LocalAuthFallbackTests(TestCase):
    def test_register_and_login_without_external_api(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "localuser",
                "email": "local@example.com",
                "password": "strongpass123",
                "password_confirm": "strongpass123",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(get_user_model().objects.filter(username="localuser").exists())

        login_response = self.client.post(
            reverse("login"),
            {"email": "local@example.com", "password": "strongpass123"},
        )

        self.assertEqual(login_response.status_code, 302)
        self.assertIn("access_token", self.client.session)


class ProfileTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            "maria", "maria@example.com", "senha-antiga"
        )
        self.login("senha-antiga")

    def login(self, password):
        self.client.get(reverse("logout"))
        return self.client.post(
            reverse("login"), {"email": "maria@example.com", "password": password}
        )

    def change_password(self, current, new, confirm=None):
        return self.client.post(
            reverse("change_password"),
            {
                "current_password": current,
                "new_password": new,
                "confirm_password": confirm or new,
            },
            follow=True,
        )

    def test_profile_shows_username_and_email(self):
        response = self.client.get(reverse("profile"))
        self.assertEqual(response.context["user_data"]["username"], "maria")
        self.assertContains(response, "<td>maria@example.com</td>", html=True)

    def test_change_password(self):
        response = self.change_password("senha-antiga", "senha-nova-1")
        self.assertContains(response, "Senha alterada com sucesso!")
        self.assertEqual(self.login("senha-antiga").status_code, 200)
        self.assertRedirects(self.login("senha-nova-1"), reverse("task_list"))

    def test_wrong_current_password_changes_nothing(self):
        response = self.change_password("errada", "senha-nova-1")
        self.assertContains(response, "A senha atual está incorreta")
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password("senha-antiga"))

    def test_invalid_new_password_changes_nothing(self):
        self.change_password("senha-antiga", "curta")
        self.change_password("senha-antiga", "senha-nova-1", "outra-senha")
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password("senha-antiga"))

    def test_delete_account_removes_user_and_tasks(self):
        Task.objects.create(title="Estudar", user_id=self.user.pk)
        self.client.post(
            reverse("delete_account"), {"confirm_email": "maria@example.com"}
        )
        self.assertFalse(get_user_model().objects.exists())
        self.assertFalse(Task.objects.exists())
