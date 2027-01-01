
# Create your tests here.
from django.test import TestCase


class AdminDashboardSetupTests(TestCase):

    def test_dashboard_home_loads(self):
        response = self.client.get('/dashboard/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Admin Dashboard')