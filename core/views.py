from django.shortcuts import render, redirect, get_object_or_404
from django.db import models, transaction

from .models import (
    Employee,
    Material,
    Production,
    Inventory,
    InventoryMovement,
    CustomerOrder,
    OrderItem,
)

from .forms import (
    EmployeeForm,
    MaterialForm,
    ProductionForm,
    InventoryForm,
    InventoryMovementForm,
    CustomerOrderForm,
    OrderItemForm,
)

from .inventory_analytics import analyse_inventory
from .ai_engine.inventory_ai import predict_inventory
from .ai_engine.demand_ai import predict_demand
from .ai_engine.production_ai import predict_production
from .ai_engine.business_ai import generate_business_insights

# =====================================================
# DASHBOARD
# =====================================================

def dashboard(request):
    context = {
        'total_employees': Employee.objects.count(),
        'total_materials': Material.objects.count(),
        'total_production': Production.objects.count(),
        'total_orders': CustomerOrder.objects.count(),
    }

    return render(request, 'dashboard.html', context)


# =====================================================
# EMPLOYEE MANAGEMENT
# =====================================================

def employee_list(request):
    employees = Employee.objects.all().order_by('-id')

    return render(request, 'employee_list.html', {
        'employees': employees
    })


def employee_add(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()

    return render(request, 'employee_form.html', {
        'form': form,
        'title': 'Add Employee'
    })


def employee_edit(request, employee_id):
    employee = get_object_or_404(Employee, id=employee_id)

    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)

        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)

    return render(request, 'employee_form.html', {
        'form': form,
        'title': 'Edit Employee'
    })


def employee_delete(request, employee_id):
    employee = get_object_or_404(Employee, id=employee_id)

    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')

    return render(request, 'employee_confirm_delete.html', {
        'employee': employee
    })


# =====================================================
# RAW MATERIAL MANAGEMENT
# =====================================================

def material_list(request):
    materials = Material.objects.all().order_by('-id')

    return render(request, 'material_list.html', {
        'materials': materials
    })


def material_add(request):
    if request.method == 'POST':
        form = MaterialForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('material_list')
    else:
        form = MaterialForm()

    return render(request, 'material_form.html', {
        'form': form,
        'title': 'Add Material'
    })


def material_edit(request, material_id):
    material = get_object_or_404(Material, id=material_id)

    if request.method == 'POST':
        form = MaterialForm(request.POST, instance=material)

        if form.is_valid():
            form.save()
            return redirect('material_list')
    else:
        form = MaterialForm(instance=material)

    return render(request, 'material_form.html', {
        'form': form,
        'title': 'Edit Material'
    })


def material_delete(request, material_id):
    material = get_object_or_404(Material, id=material_id)

    if request.method == 'POST':
        material.delete()
        return redirect('material_list')

    return render(request, 'material_confirm_delete.html', {
        'material': material
    })


# =====================================================
# PRODUCTION MANAGEMENT
# =====================================================

def production_list(request):
    productions = Production.objects.all().order_by('-id')

    return render(request, 'production_list.html', {
        'productions': productions
    })


def production_add(request):
    if request.method == 'POST':
        form = ProductionForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('production_list')
    else:
        form = ProductionForm()

    return render(request, 'production_form.html', {
        'form': form,
        'title': 'Add Production'
    })


def production_edit(request, production_id):
    production = get_object_or_404(Production, id=production_id)

    if request.method == 'POST':
        form = ProductionForm(request.POST, instance=production)

        if form.is_valid():
            form.save()
            return redirect('production_list')
    else:
        form = ProductionForm(instance=production)

    return render(request, 'production_form.html', {
        'form': form,
        'title': 'Edit Production'
    })


def production_delete(request, production_id):
    production = get_object_or_404(Production, id=production_id)

    if request.method == 'POST':
        production.delete()
        return redirect('production_list')

    return render(request, 'production_confirm_delete.html', {
        'production': production
    })


# =====================================================
# INVENTORY ANALYTICS
# =====================================================

def inventory_analytics(request):
    analytics_data = analyse_inventory()
    predictions = predict_inventory()
    demand_predictions = predict_demand()
    production_predictions = predict_production()
    business_insights=generate_business_insights()

    return render(request, 'inventory_analytics.html', {
        'analytics_data': analytics_data,
        'predictions': predictions,
        'demand_predictions': demand_predictions,
        'production_predictions': production_predictions,
        'business_insights':business_insights,
    })

# =====================================================
# AI INVENTORY PREDICTION
# =====================================================

def ai_inventory_prediction(request):
    predictions = predict_inventory()

    return render(request, 'ai_inventory_prediction.html', {
        'predictions': predictions,
    })

# =====================================================
# INVENTORY MANAGEMENT
# =====================================================

def inventory_list(request):
    inventory_items = Inventory.objects.all().order_by('-id')

    low_stock_count = Inventory.objects.filter(
        available_quantity__gt=0,
        available_quantity__lte=models.F('minimum_stock')
    ).count()

    out_of_stock_count = Inventory.objects.filter(
        available_quantity=0
    ).count()

    healthy_stock_count = Inventory.objects.filter(
        available_quantity__gt=models.F('minimum_stock')
    ).count()

    return render(request, 'inventory_list.html', {
        'inventory_items': inventory_items,
        'low_stock_count': low_stock_count,
        'healthy_stock_count': healthy_stock_count,
        'out_of_stock_count': out_of_stock_count,
    })


def inventory_add(request):
    if request.method == 'POST':
        form = InventoryForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('inventory_list')
    else:
        form = InventoryForm()

    return render(request, 'inventory_form.html', {
        'form': form,
        'title': 'Add Finished Product'
    })


# =====================================================
# INVENTORY STOCK MOVEMENT
# =====================================================

def inventory_movement_add(request):
    if request.method == 'POST':
        form = InventoryMovementForm(request.POST)

        if form.is_valid():
            movement = form.save(commit=False)

            if movement.quantity <= 0:
                form.add_error(
                    'quantity',
                    'Quantity must be greater than zero.'
                )

            elif movement.movement_type == 'ADJUSTMENT':
                form.add_error(
                    'movement_type',
                    'Stock Adjustment is not configured yet. '
                    'Please select Stock Received or Stock Issued.'
                )

            else:
                with transaction.atomic():
                    inventory = get_object_or_404(
                        Inventory.objects.select_for_update(),
                        id=movement.inventory_id
                    )

                    if movement.movement_type == 'IN':
                        inventory.available_quantity += movement.quantity

                    elif movement.movement_type == 'OUT':
                        if movement.quantity > inventory.available_quantity:
                            form.add_error(
                                'quantity',
                                'Insufficient available stock.'
                            )
                        else:
                            inventory.available_quantity -= movement.quantity

                    if not form.errors:
                        inventory.save()
                        movement.save()
                        return redirect('inventory_list')

    else:
        form = InventoryMovementForm()

    return render(request, 'inventory_movement_form.html', {
        'form': form,
        'title': 'Record Stock Movement'
    })


# =====================================================
# CUSTOMER ORDER MANAGEMENT
# =====================================================

def customer_order_list(request):
    orders = CustomerOrder.objects.all().order_by('-id')

    return render(request, 'customer_order_list.html', {
        'orders': orders,
    })


def customer_order_add(request):
    if request.method == 'POST':
        form = CustomerOrderForm(request.POST)

        if form.is_valid():
            order = form.save()

            return redirect(
                'customer_order_detail',
                order_id=order.id
            )
    else:
        form = CustomerOrderForm()

    return render(request, 'customer_order_form.html', {
        'form': form,
        'title': 'Create Customer Order',
    })


def customer_order_detail(request, order_id):
    order = get_object_or_404(
        CustomerOrder,
        id=order_id
    )

    items = order.items.select_related('product').all()

    return render(request, 'customer_order_detail.html', {
        'order': order,
        'items': items,
    })


# =====================================================
# ADD PRODUCTS TO CUSTOMER ORDER
# =====================================================

def order_item_add(request, order_id):
    order = get_object_or_404(
        CustomerOrder,
        id=order_id
    )

    if request.method == 'POST':
        form = OrderItemForm(request.POST)

        if form.is_valid():
            item = form.save(commit=False)
            item.order = order
            item.save()

            return redirect(
                'customer_order_detail',
                order_id=order.id
            )
    else:
        form = OrderItemForm()

    return render(request, 'order_item_form.html', {
        'form': form,
        'order': order,
        'title': 'Add Product to Order',
    })
# 5. EDIT CUSTOMER ORDER

def customer_order_edit(request, order_id):
    order = get_object_or_404(
        CustomerOrder,
        id=order_id
    )

    if request.method == 'POST':
        form = CustomerOrderForm(
            request.POST,
            instance=order
        )

        if form.is_valid():
            form.save()

            return redirect(
                'customer_order_detail',
                order_id=order.id
            )
    else:
        form = CustomerOrderForm(instance=order)

    return render(request, 'customer_order_form.html', {
        'form': form,
        'title': 'Edit Customer Order',
    })
# 6. DELETE CUSTOMER ORDER

def customer_order_delete(request, order_id):
    order = get_object_or_404(
        CustomerOrder,
        id=order_id
    )

    if request.method == 'POST':
        order.delete()
        return redirect('customer_order_list')

    return render(request, 'customer_order_confirm_delete.html', {
        'order': order,
    })
# =====================================================
# REPORTS & ANALYTICS DASHBOARD
# =====================================================

def reports_dashboard(request):
    total_raw_material_stock = Material.objects.aggregate(
        total=models.Sum('quantity')
    )['total'] or 0

    low_stock_materials = Material.objects.filter(
        quantity__lte=models.F('minimum_stock')
    ).count()

    total_material_value = sum(
        material.quantity * material.unit_price
        for material in Material.objects.all()
    )

    total_stock_issued = InventoryMovement.objects.filter(
        movement_type='OUT'
    ).aggregate(
        total=models.Sum('quantity')
    )['total'] or 0

    total_stock_received = InventoryMovement.objects.filter(
        movement_type='IN'
    ).aggregate(
        total=models.Sum('quantity')
    )['total'] or 0

    total_production_quantity = Production.objects.filter(
        status='Completed'
    ).aggregate(
        total=models.Sum('production_quantity')
    )['total'] or 0


    context = {
        'total_employees': Employee.objects.count(),

        'total_materials': Material.objects.count(),

        'total_production': Production.objects.count(),

        'completed_production': Production.objects.filter(
            status='Completed'
        ).count(),

        'total_inventory_products': Inventory.objects.count(),

        'total_stock': Inventory.objects.aggregate(
            total=models.Sum('available_quantity')
        )['total'] or 0,

        'total_orders': CustomerOrder.objects.count(),

        'pending_orders': CustomerOrder.objects.filter(
            status='Pending'
        ).count(),

        'completed_orders': CustomerOrder.objects.filter(
            status='Completed'
        ).count(),

        'total_order_value': sum(
            order.order_total
            for order in CustomerOrder.objects.prefetch_related('items')
        ),
        'cost_labels': [
            'Excess Stock',
            'Stock Shortage',
            'Inventory Cost'
        ],

        'before_ai_cost': [50000, 40000, 90000],

        'after_ai_cost': [30000, 20000, 50000],
        'total_raw_material_stock': total_raw_material_stock,

        'low_stock_materials': low_stock_materials,

        'total_material_value': total_material_value,

        'total_stock_issued': total_stock_issued,

        'total_stock_received': total_stock_received,

        'total_production_quantity': total_production_quantity,
    }

    return render(
        request,
        'reports_dashboard.html',
        context
       
    )