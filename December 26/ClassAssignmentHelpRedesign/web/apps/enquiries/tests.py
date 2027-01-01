
from django.test import TestCase


class EnquiriesSetupTests(TestCase):

    def test_enquiries_home_loads(self):
        response = self.client.get('/enquiries/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Customer Enquiries')