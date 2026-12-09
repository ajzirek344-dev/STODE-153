from django.test import TestCase
from django.urls import reverse


class ProductPageTests(TestCase):
    def test_homepage_product_links_use_products_route(self):
        response = self.client.get(reverse('index'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'href="/products/"', count=2)

    def test_products_route_renders_catalog(self):
        response = self.client.get(reverse('products'))

        self.assertEqual(response.status_code, 200)
