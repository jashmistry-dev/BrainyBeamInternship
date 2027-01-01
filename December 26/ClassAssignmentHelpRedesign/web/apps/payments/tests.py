from django.test import TestCase

# Create your tests here.


class PaymentsSetupTests(TestCase):

    def test_payments_home_loads(self):
        response = self.client.get('/payments/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Payments Module')