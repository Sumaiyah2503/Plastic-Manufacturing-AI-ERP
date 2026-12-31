from decimal import Decimal
from django.db import models


class Employee(models.Model):
    employee_id = models.CharField(max_length=20, unique=True)
    full_name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    date_joined = models.DateField()

    def __str__(self):
        return f"{self.employee_id} - {self.full_name}"


class Material(models.Model):

    UNIT_CHOICES = [
        ('kg', 'Kilograms'),
        ('litre', 'Litres'),
        ('pieces', 'Pieces'),
    ]

    CATEGORY_CHOICES = [
        ('Plastic Resin', 'Plastic Resin'),
        ('Colour Masterbatch', 'Colour Masterbatch'),
        ('Additives', 'Additives'),
        ('Recycled Materials', 'Recycled Materials'),
        ('Packaging Materials', 'Packaging Materials'),
        ('Other Materials', 'Other Materials'),
    ]

    material_id = models.CharField(max_length=20, unique=True)
    material_name = models.CharField(max_length=100)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES)
    quantity = models.DecimalField(max_digits=12, decimal_places=2)
    unit = models.CharField(max_length=10, choices=UNIT_CHOICES)
    minimum_stock = models.DecimalField(max_digits=12, decimal_places=2)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.material_id} - {self.material_name}"

    @property
    def stock_status(self):
        if self.quantity == Decimal('0'):
            return "Out of Stock"
        elif self.quantity <= self.minimum_stock * Decimal('0.30'):
            return "Critical Stock"
        elif self.quantity <= self.minimum_stock:
            return "Low Stock"
        else:
            return "In Stock"
class Production(models.Model):

    PRODUCT_CATEGORY_CHOICES = [
        ('Buckets', 'Buckets'),
        ('Containers', 'Containers'),
        ('Pipes', 'Pipes'),
        ('Water Cans', 'Water Cans'),
        ('Plastic Sheets', 'Plastic Sheets'),
        ('Other Products', 'Other Products'),
    ]

    STATUS_CHOICES = [
        ('Planned', 'Planned'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    production_id = models.CharField(max_length=20, unique=True)
    product_name = models.CharField(max_length=100)
    product_category = models.CharField(
        max_length=30,
        choices=PRODUCT_CATEGORY_CHOICES
    )

    raw_material = models.ForeignKey(
        Material,
        on_delete=models.PROTECT,
        related_name='productions'
    )

    material_quantity_used = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    production_quantity = models.PositiveIntegerField()
    production_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Planned'
    )

    remarks = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.production_id} - {self.product_name}"
    
class Inventory(models.Model):

    product_id = models.CharField(
        max_length=20,
        unique=True
    )

    product_name = models.CharField(
        max_length=100
    )

    product_category = models.CharField(
        max_length=30,
        choices=Production.PRODUCT_CATEGORY_CHOICES
    )

    available_quantity = models.PositiveIntegerField(
        default=0
    )

    minimum_stock = models.PositiveIntegerField(
        default=10
    )

    warehouse_location = models.CharField(
        max_length=100
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.product_id} - {self.product_name}"

    @property
    def stock_status(self):
        if self.available_quantity == 0:
            return "Out of Stock"
        elif self.available_quantity <= self.minimum_stock:
            return "Low Stock"
        else:
            return "In Stock"
class InventoryMovement(models.Model):

    MOVEMENT_CHOICES = [
        ('IN', 'Stock Received'),
        ('OUT', 'Stock Issued'),
        ('ADJUSTMENT', 'Stock Adjustment'),
    ]

    inventory = models.ForeignKey(
        Inventory,
        on_delete=models.CASCADE,
        related_name='movements'
    )

    movement_type = models.CharField(
        max_length=20,
        choices=MOVEMENT_CHOICES
    )

    quantity = models.PositiveIntegerField()

    movement_date = models.DateField(
        auto_now_add=True
    )

    remarks = models.TextField(blank=True)

    def __str__(self):
        return f"{self.inventory.product_name} - {self.movement_type}"
# CUSTOMER ORDER MANAGEMENT

class CustomerOrder(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Processing', 'Processing'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    order_id = models.CharField(
        max_length=20,
        unique=True
    )

    customer_name = models.CharField(
        max_length=100
    )

    customer_email = models.EmailField(
        blank=True
    )

    customer_phone = models.CharField(
        max_length=15
    )

    order_date = models.DateField(
        auto_now_add=True
    )

    expected_delivery_date = models.DateField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    remarks = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.order_id} - {self.customer_name}"

    @property
    def order_total(self):
        return sum(
            item.total_price
            for item in self.items.all()
        )


class OrderItem(models.Model):

    order = models.ForeignKey(
        CustomerOrder,
        on_delete=models.CASCADE,
        related_name='items'
    )

    product = models.ForeignKey(
        Inventory,
        on_delete=models.PROTECT
    )

    quantity = models.PositiveIntegerField()

    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    @property
    def total_price(self):
        return self.quantity * self.unit_price

    def __str__(self):
        return f"{self.order.order_id} - {self.product.product_name}"