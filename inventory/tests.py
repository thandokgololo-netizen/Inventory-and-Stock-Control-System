from datetime import date
from decimal import Decimal
from django.test import TestCase
from django.contrib.auth.models import User
from .models import Category, Product, Supplier, Purchase, StockMovement

class ModelTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Snacks')
        self.product = Product.objects.create(
            name='Stasoft',
            category=self.category,
            barcode='12345',
            cost_price=Decimal('5.00'),
            selling_price=Decimal('8.00'),
            stock_quantity=3,
            reorder_level=5,
        )
        self.supplier = Supplier.objects.create(name='Test Supplier')

    def test_category_str(self):
        self.assertEqual(str(self.category), 'Snacks')

    def test_product_is_low_stock(self):
        self.assertTrue(self.product.is_low_stock)

    def test_product_not_low_stock(self):
        self.product.stock_quantity = 20
        self.assertFalse(self.product.is_low_stock)

    def test_purchase_total_cost(self):
        purchase = Purchase.objects.create(
            supplier=self.supplier,
            product=self.product,
            quantity=10,
            unit_cost=Decimal('5.00'),
            purchase_date=date.today(),
        )
        self.assertEqual(purchase.total_cost, Decimal('50.00'))

    def test_stock_movement_created(self):
        movement = StockMovement.objects.create(
            product=self.product,
            movement_type='IN',
            quantity=10,
            reason='Delivery',
        )
        self.assertEqual(movement.quantity, 10)
        self.assertIn('Stock In', str(movement))

class ViewTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='tester', password='testpass123')
        self.client.login(username='tester', password='testpass123')
        category = Category.objects.create(name='Snacks')
        Product.objects.create(
            name='Stasoft', category=category, barcode='12345',
            cost_price=Decimal('5.00'), selling_price=Decimal('8.00'),
            stock_quantity=15, reorder_level=5,
        )

    def test_dashboard_loads(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_reports_loads(self):
        response = self.client.get('/reports/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Stasoft')

    def test_pdf_export(self):
        response = self.client.get('/reports/pdf/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'application/pdf')