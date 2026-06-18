from django.test import TestCase
from django.urls import reverse

from .models import Product


class AuthFormTests(TestCase):
    def test_login_page_uses_auth_field_names(self):
        response = self.client.get(reverse('user_login'))

        self.assertContains(response, 'name="username"')
        self.assertContains(response, 'name="password"')

    def test_register_page_uses_auth_field_names(self):
        response = self.client.get(reverse('register'))

        self.assertContains(response, 'name="username"')
        self.assertContains(response, 'name="password"')


class ProductCartTests(TestCase):
    def setUp(self):
        self.product = Product.objects.create(name='Laptop', price=999.99)

    def test_product_list_page_renders_products(self):
        response = self.client.get(reverse('product_list'))

        self.assertContains(response, 'Laptop')
        self.assertContains(response, '999.99')

    def test_add_to_cart_stores_product_in_cookie(self):
        response = self.client.get(reverse('add_to_cart', args=[self.product.id]))

        self.assertEqual(response.status_code, 302)
        self.assertIn('cart', response.cookies)
        self.assertIn(str(self.product.id), response.cookies['cart'].value)
