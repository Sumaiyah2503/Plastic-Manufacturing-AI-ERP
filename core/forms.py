from django import forms

from .models import (
    Employee,
    Material,
    Production,
    Inventory,
    InventoryMovement,
    CustomerOrder,
    OrderItem,
)


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = [
            'employee_id',
            'full_name',
            'department',
            'designation',
            'email',
            'phone',
            'date_joined',
        ]

        widgets = {
            'date_joined': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }


class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = [
            'material_id',
            'material_name',
            'category',
            'quantity',
            'unit',
            'minimum_stock',
            'unit_price',
        ]


class ProductionForm(forms.ModelForm):
    class Meta:
        model = Production
        fields = [
            'production_id',
            'product_name',
            'product_category',
            'raw_material',
            'material_quantity_used',
            'production_quantity',
            'production_date',
            'status',
            'remarks',
        ]

        widgets = {
            'production_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }


class InventoryForm(forms.ModelForm):
    class Meta:
        model = Inventory
        fields = [
            'product_id',
            'product_name',
            'product_category',
            'available_quantity',
            'minimum_stock',
            'warehouse_location',
        ]


class InventoryMovementForm(forms.ModelForm):
    class Meta:
        model = InventoryMovement
        fields = [
            'inventory',
            'movement_type',
            'quantity',
            'remarks',
        ]

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')

        if quantity is not None and quantity <= 0:
            raise forms.ValidationError(
                'Quantity must be greater than zero.'
            )

        return quantity


class CustomerOrderForm(forms.ModelForm):
    class Meta:
        model = CustomerOrder
        fields = [
            'order_id',
            'customer_name',
            'customer_email',
            'customer_phone',
            'expected_delivery_date',
            'status',
            'remarks',
        ]

        widgets = {
            'expected_delivery_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }


class OrderItemForm(forms.ModelForm):
    class Meta:
        model = OrderItem
        fields = [
            'product',
            'quantity',
            'unit_price',
        ]

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')

        if quantity is not None and quantity < 1:
            raise forms.ValidationError(
                'Order quantity must be at least 1.'
            )

        return quantity

    def clean_unit_price(self):
        price = self.cleaned_data.get('unit_price')

        if price is not None and price < 0:
            raise forms.ValidationError(
                'Unit price cannot be negative.'
            )

        return price