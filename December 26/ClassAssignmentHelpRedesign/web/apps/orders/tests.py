from django.test import TestCase

# Create your tests here.


class OrdersSetupTests(TestCase):

    def test_orders_home_page_loads(self):
        response = self.client.get('/orders/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Assignment Orders')