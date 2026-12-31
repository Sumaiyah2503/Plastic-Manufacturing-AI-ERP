from datetime import timedelta
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from core.models import (
    Employee,
    Material,
    Production,
    Inventory,
    InventoryMovement,
    CustomerOrder,
    OrderItem,
)


class Command(BaseCommand):
    help = "Load 30-day simulated plastic manufacturing ERP data"

    @transaction.atomic
    def handle(self, *args, **options):

        today = timezone.localdate()
        # REMOVE TWO ACCIDENTALLY ADDED MATERIALS

        accidental_ids = ["1234", "RM002"]

        for material_id in accidental_ids:
            material = Material.objects.filter(
                material_id=material_id
            ).first()

            if material:
                if Production.objects.filter(
                    raw_material=material
                ).exists():
                    self.stdout.write(
                        self.style.WARNING(
                            f"{material_id} is linked to production. "
                            "Not deleted."
                        )
                    )
                else:
                    material.delete()
                    self.stdout.write(
                        self.style.SUCCESS(
                            f"Deleted accidental material: {material_id}"
                        )
                    )

        # ------------------------------------------------
        # 1. EMPLOYEES - 30 RECORDS
        # ------------------------------------------------

        departments = [
            "Production", "Quality Control", "Inventory",
            "Sales", "Accounts", "Maintenance", "HR",
        ]

        designations = [
            "Production Supervisor", "Machine Operator",
            "Quality Inspector", "Store Manager",
            "Sales Executive", "Accountant",
            "Maintenance Technician", "HR Executive",
        ]

        for i in range(1, 31):
            Employee.objects.get_or_create(
                employee_id=f"DEMOEMP{i:03d}",
                defaults={
                    "full_name": f"Demo Employee {i:02d}",
                    "department": departments[(i - 1) % len(departments)],
                    "designation": designations[(i - 1) % len(designations)],
                    "email": f"demo.employee{i:03d}@example.com",
                    "phone": f"900000{i:04d}",
                    "date_joined": today - timedelta(days=365 + i),
                }
            )

        # ------------------------------------------------
        # 2. RAW MATERIALS - 30 RECORDS
        # ------------------------------------------------

        material_types = [
            ("PP Granules", "Plastic Resin", "kg"),
            ("HDPE Granules", "Plastic Resin", "kg"),
            ("LDPE Granules", "Plastic Resin", "kg"),
            ("PVC Resin", "Plastic Resin", "kg"),
            ("Black Masterbatch", "Colour Masterbatch", "kg"),
            ("Blue Masterbatch", "Colour Masterbatch", "kg"),
            ("Red Masterbatch", "Colour Masterbatch", "kg"),
            ("UV Stabilizer", "Additives", "kg"),
            ("Processing Aid", "Additives", "kg"),
            ("Recycled PP", "Recycled Materials", "kg"),
            ("Recycled HDPE", "Recycled Materials", "kg"),
            ("Packaging Bags", "Packaging Materials", "pieces"),
        ]
        stock_quantities = [
    0, 0, 0,
    10, 15, 20, 25,
    40, 50, 60, 70, 80, 90, 95,
    150, 160, 170, 180, 190, 200,
    210, 220, 230, 240, 250,
    260, 270, 280, 300, 320,
]
            
        

        for i in range(1, 31):
            name, category, unit = material_types[(i - 1) % len(material_types)]

            Material.objects.update_or_create(
                material_id=f"DEMORM{i:03d}",
                defaults={
                    "material_name": f"{name} Batch {i:02d}",
                    "category": category,
                    "quantity": Decimal(str(stock_quantities[i-1])),
                    "unit": unit,
                    "minimum_stock": Decimal("100.00"),
                    "unit_price": Decimal("110.00") + Decimal(i),
                }
            )

        # ------------------------------------------------
        # 3. FINISHED PRODUCTS - 30 RECORDS
        # ------------------------------------------------

        product_types = [
            ("Plastic Bucket", "Buckets"),
            ("Plastic Storage Bucket", "Buckets"),
            ("Plastic Paint Bucket", "Buckets"),
            ("Plastic Water Bucket", "Buckets"),
            ("Plastic Food Container", "Containers"),
            ("Plastic Storage Box", "Containers"),
            ("Plastic Lunch Box", "Containers"),
            ("Plastic Utility Container", "Containers"),
            ("PVC Water Pipe", "Pipes"),
            ("HDPE Water Pipe", "Pipes"),
            ("Plastic Drainage Pipe", "Pipes"),
            ("Plastic Garden Pipe", "Pipes"),
            ("Plastic Water Can", "Water Cans"),
            ("Large Water Can", "Water Cans"),
            ("Small Water Can", "Water Cans"),
            ("Plastic Drinking Can", "Water Cans"),
            ("Plastic Sheet", "Plastic Sheets"),
            ("Flexible Plastic Sheet", "Plastic Sheets"),
            ("Industrial Plastic Sheet", "Plastic Sheets"),
            ("Packaging Plastic Sheet", "Plastic Sheets"),
            ("Plastic Mug", "Other Products"),
            ("Plastic Chair", "Other Products"),
            ("Plastic Stool", "Other Products"),
            ("Plastic Tray", "Other Products"),
            ("Plastic Dustbin", "Other Products"),
            ("Plastic Flower Pot", "Other Products"),
            ("Plastic Basket", "Other Products"),
            ("Plastic Plate", "Other Products"),
            ("Plastic Hanger", "Other Products"),
            ("Plastic Crate", "Other Products"),
        ]

        products = []

        for i, (name, category) in enumerate(product_types, start=1):

            product, created = Inventory.objects.get_or_create(
                product_id=f"DEMOFG{i:03d}",
                defaults={
                    "product_name": name,
                    "product_category": category,
                    "available_quantity": 150 + (i * 5),
                    "minimum_stock": 40,
                    "warehouse_location": f"Demo Warehouse {(i - 1) % 3 + 1}",
                }
            )

            products.append(product)

        # ------------------------------------------------
        # 4. PRODUCTION - 30 RECORDS
        # ------------------------------------------------

        materials = list(
            Material.objects.filter(material_id__startswith="DEMORM")
            .order_by("material_id")
        )

        for i, product in enumerate(products, start=1):

            production_date = today - timedelta(days=30 - i)

            Production.objects.get_or_create(
                production_id=f"DEMOPR{i:03d}",
                defaults={
                    "product_name": product.product_name,
                    "product_category": product.product_category,
                    "raw_material": materials[i - 1],
                    "material_quantity_used": Decimal("15.00") + Decimal(i % 10),
                    "production_quantity": 35 + (i % 7) * 5,
                    "production_date": production_date,
                    "status": "Completed",
                    "remarks": "DEMO DATA - Simulated production record",
                }
            )

        # ------------------------------------------------
        # 5. CUSTOMER ORDERS - 30 RECORDS
        # ------------------------------------------------

        for i, product in enumerate(products, start=1):

            order_date = today - timedelta(days=30 - i)

            order, created = CustomerOrder.objects.get_or_create(
                order_id=f"DEMOORD{i:03d}",
                defaults={
                    "customer_name": f"Demo Customer {i:02d}",
                    "customer_email": f"customer{i:03d}@example.com",
                    "customer_phone": f"910000{i:04d}",
                    "expected_delivery_date": order_date + timedelta(days=7),
                    "status": "Processing",
                    "remarks": "DEMO DATA - Simulated customer order",
                }
            )

            # Backdate the automatically generated order date.
            CustomerOrder.objects.filter(pk=order.pk).update(
                order_date=order_date
            )

            OrderItem.objects.get_or_create(
                order=order,
                product=product,
                defaults={
                    "quantity": 20 + (i % 6) * 5,
                    "unit_price": Decimal("100.00") + Decimal(i * 5),
                }
            )

        # ------------------------------------------------
        # 6. INVENTORY MOVEMENTS - 30 RECORDS
        # ------------------------------------------------

        for i, product in enumerate(products, start=1):

            movement_date = today - timedelta(days=30 - i)
            remark = f"DEMO DATA - Historical stock usage {i:03d}"

            movement = InventoryMovement.objects.filter(
                inventory=product,
                movement_type="OUT",
                remarks=remark,
            ).first()

            if movement is None:
                movement = InventoryMovement.objects.create(
                    inventory=product,
                    movement_type="OUT",
                    quantity=8 + (i % 8),
                    remarks=remark,
                )

            # Backdate the automatically generated movement date.
            InventoryMovement.objects.filter(pk=movement.pk).update(
                movement_date=movement_date,
                quantity=8 + (i % 8),
            )

        # ------------------------------------------------
        # COMPLETION MESSAGE
        # ------------------------------------------------

        self.stdout.write(
            self.style.SUCCESS(
                "SUCCESS! Demo data loading completed."
            )
        )

        self.stdout.write("30 Employees")
        self.stdout.write("30 Raw Materials")
        self.stdout.write("30 Finished Products")
        self.stdout.write("30 Production Records")
        self.stdout.write("30 Customer Orders")
        self.stdout.write("30 Inventory Movements")