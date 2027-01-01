from django.test import TestCase

# Create your tests here.


class CustomerSetupTests(TestCase):

    def test_login_page_loads(self):
        response = self.client.get('/accounts/login/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Customer Login Page')

    def test_register_page_loads(self):
        response = self.client.get('/accounts/register/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Customer Registration Page')