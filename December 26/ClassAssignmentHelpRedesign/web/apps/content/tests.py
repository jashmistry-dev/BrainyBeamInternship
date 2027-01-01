from django.test import TestCase

# Create your tests here.


class ContentSetupTests(TestCase):

    def test_homepage_loads_successfully(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'home.html')