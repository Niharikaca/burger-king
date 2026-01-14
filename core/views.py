from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from datetime import datetime

# ===============================
# In-memory data stores
# ===============================
ORDERS = []
INVENTORY = {
    'buns': 100,
    'patties': 100,
    'sauces': 200
}
EMPLOYEES = []
CUSTOMERS = []


# ===============================
# HOME / DASHBOARD
# ===============================
def index(request):
    stats = {
        'orders': len(ORDERS),
        'inventory_items': sum(INVENTORY.values()),
        'employees': len(EMPLOYEES),
        'customers': len(CUSTOMERS),
    }
    return render(request, 'index.html', {'stats': stats})


# ===============================
# ORDERS
# ===============================
def orders_view(request):
    if request.method == 'POST':
        name = request.POST.get('customer', 'Guest')
        items = request.POST.get('items', 'burger').split(',')
        price = float(request.POST.get('price', '0') or 0)

        order = {
            'id': len(ORDERS) + 1,
            'customer': name,
            'items': items,
            'price': price,
            'status': 'pending',
            'time': datetime.now().isoformat(),
            'paid': False
        }

        ORDERS.append(order)

        # Update inventory (basic logic)
        INVENTORY['buns'] = max(0, INVENTORY['buns'] - 1)
        INVENTORY['patties'] = max(0, INVENTORY['patties'] - 1)

        return redirect('orders')

    return render(request, 'orders.html', {
        'orders': ORDERS,
        'inventory': INVENTORY
    })


# ===============================
# BILLING
# ===============================
def billing_view(request):
    if request.method == 'POST':
        oid = int(request.POST.get('order_id', 0))
        method = request.POST.get('method', 'cash')

        for o in ORDERS:
            if o['id'] == oid:
                o['paid'] = True
                o['payment_method'] = method
                o['status'] = 'completed'
                break

        return redirect('billing')

    return render(request, 'billing.html', {'orders': ORDERS})


# ===============================
# KITCHEN
# ===============================
def kitchen_view(request):
    if request.method == 'POST':
        oid = int(request.POST.get('order_id', 0))
        action = request.POST.get('action')

        for o in ORDERS:
            if o['id'] == oid:
                if action == 'start':
                    o['status'] = 'preparing'
                elif action == 'ready':
                    o['status'] = 'ready'
                break

        return redirect('kitchen')

    return render(request, 'kitchen.html', {'orders': ORDERS})


# ===============================
# INVENTORY
# ===============================
def inventory_view(request):
    if request.method == 'POST':
        item = request.POST.get('item')
        qty = int(request.POST.get('qty', 0))
        INVENTORY[item] = INVENTORY.get(item, 0) + qty
        return redirect('inventory')

    return render(request, 'inventory.html', {'inventory': INVENTORY})


# ===============================
# EMPLOYEES
# ===============================
def employees_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        shift = request.POST.get('shift')

        EMPLOYEES.append({
            'id': len(EMPLOYEES) + 1,
            'name': name,
            'shift': shift
        })

        return redirect('employees')

    return render(request, 'employees.html', {'employees': EMPLOYEES})


# ===============================
# CUSTOMERS
# ===============================
def customers_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')

        CUSTOMERS.append({
            'id': len(CUSTOMERS) + 1,
            'name': name,
            'phone': phone
        })

        return redirect('customers')

    return render(request, 'customers.html', {'customers': CUSTOMERS})


# ===============================
# REPORTS
# ===============================
def reports_view(request):
    total_sales = sum(o['price'] for o in ORDERS if o.get('paid'))
    total_orders = len([o for o in ORDERS if o.get('paid')])
    profit = total_sales * 0.30  # 30% profit assumption

    return render(request, 'reports.html', {
        'sales': total_sales,
        'orders': total_orders,
        'profit': profit
    })
