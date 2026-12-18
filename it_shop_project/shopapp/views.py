import csv
from django.http import HttpResponse, HttpResponseNotFound
from django.shortcuts import render, redirect
from django.db.models import Sum, Avg, Count
from .models import (
    Category, Supplier, Position, Customer, Employee,
    Product, Delivery, Order, Return
)


def index(request):
    return render(request, "index.html")


# ==================== КАТЕГОРИИ ====================
def categories(request):
    items = Category.objects.all()
    return render(request, "categories.html", {"categories": items})


def create_category(request):
    if request.method == "POST":
        Category.objects.create(name=request.POST.get("name"))
        return redirect('categories')
    return redirect('categories')


def edit_category(request, id):
    item = Category.objects.get(id=id)
    if request.method == "POST":
        item.name = request.POST.get("name")
        item.save()
        return redirect('categories')
    return render(request, "edit_category.html", {"item": item})


def delete_category(request, id):
    try:
        Category.objects.get(id=id).delete()
        return redirect('categories')
    except Category.DoesNotExist:
        return HttpResponseNotFound("<h2>Категория не найдена</h2>")


# ==================== ПОСТАВЩИКИ ====================
def suppliers(request):
    items = Supplier.objects.all()
    return render(request, "suppliers.html", {"suppliers": items})


def create_supplier(request):
    if request.method == "POST":
        Supplier.objects.create(name=request.POST.get("name"))
        return redirect('suppliers')
    return redirect('suppliers')


def edit_supplier(request, id):
    item = Supplier.objects.get(id=id)
    if request.method == "POST":
        item.name = request.POST.get("name")
        item.save()
        return redirect('suppliers')
    return render(request, "edit_supplier.html", {"item": item})


def delete_supplier(request, id):
    try:
        Supplier.objects.get(id=id).delete()
        return redirect('suppliers')
    except Supplier.DoesNotExist:
        return HttpResponseNotFound("<h2>Поставщик не найден</h2>")


# ==================== ДОЛЖНОСТИ ====================
def positions(request):
    items = Position.objects.all()
    return render(request, "positions.html", {"positions": items})


def create_position(request):
    if request.method == "POST":
        Position.objects.create(
            name=request.POST.get("name"),
            salary=request.POST.get("salary")
        )
        return redirect('positions')
    return redirect('positions')


def edit_position(request, id):
    item = Position.objects.get(id=id)
    if request.method == "POST":
        item.name = request.POST.get("name")
        item.salary = request.POST.get("salary")
        item.save()
        return redirect('positions')
    return render(request, "edit_position.html", {"item": item})


def delete_position(request, id):
    try:
        Position.objects.get(id=id).delete()
        return redirect('positions')
    except Position.DoesNotExist:
        return HttpResponseNotFound("<h2>Должность не найдена</h2>")


# ==================== ПОКУПАТЕЛИ ====================
def customers(request):
    items = Customer.objects.all()
    return render(request, "customers.html", {"customers": items})


def create_customer(request):
    if request.method == "POST":
        Customer.objects.create(
            first_name=request.POST.get("first_name"),
            last_name=request.POST.get("last_name"),
            middle_name=request.POST.get("middle_name") or None,
            phone=request.POST.get("phone")
        )
        return redirect('customers')
    return redirect('customers')


def edit_customer(request, id):
    item = Customer.objects.get(id=id)
    if request.method == "POST":
        item.first_name = request.POST.get("first_name")
        item.last_name = request.POST.get("last_name")
        item.middle_name = request.POST.get("middle_name") or None
        item.phone = request.POST.get("phone")
        item.save()
        return redirect('customers')
    return render(request, "edit_customer.html", {"item": item})


def delete_customer(request, id):
    try:
        Customer.objects.get(id=id).delete()
        return redirect('customers')
    except Customer.DoesNotExist:
        return HttpResponseNotFound("<h2>Покупатель не найден</h2>")


# ==================== СОТРУДНИКИ ====================
def employees(request):
    items = Employee.objects.select_related('position').all()
    return render(request, "employees.html", {"employees": items})


def create_employee(request):
    if request.method == "POST":
        Employee.objects.create(
            last_name=request.POST.get("last_name"),
            first_name=request.POST.get("first_name"),
            middle_name=request.POST.get("middle_name") or None,
            phone=request.POST.get("phone"),
            hire_date=request.POST.get("hire_date"),
            position_id=request.POST.get("position")
        )
        return redirect('employees')
    positions_list = Position.objects.all()
    return render(request, "create_employee.html", {"positions": positions_list})


def edit_employee(request, id):
    item = Employee.objects.get(id=id)
    if request.method == "POST":
        item.last_name = request.POST.get("last_name")
        item.first_name = request.POST.get("first_name")
        item.middle_name = request.POST.get("middle_name") or None
        item.phone = request.POST.get("phone")
        item.hire_date = request.POST.get("hire_date")
        item.position_id = request.POST.get("position")
        item.save()
        return redirect('employees')
    positions_list = Position.objects.all()
    return render(request, "edit_employee.html", {"item": item, "positions": positions_list})


def delete_employee(request, id):
    try:
        Employee.objects.get(id=id).delete()
        return redirect('employees')
    except Employee.DoesNotExist:
        return HttpResponseNotFound("<h2>Сотрудник не найден</h2>")


# ==================== ТОВАРЫ ====================
def products(request):
    items = Product.objects.select_related('category').all()
    return render(request, "products.html", {"products": items})


def create_product(request):
    if request.method == "POST":
        Product.objects.create(
            name=request.POST.get("name"),
            price=request.POST.get("price"),
            category_id=request.POST.get("category")
        )
        return redirect('products')
    categories_list = Category.objects.all()
    return render(request, "create_product.html", {"categories": categories_list})


def edit_product(request, id):
    item = Product.objects.get(id=id)
    if request.method == "POST":
        item.name = request.POST.get("name")
        item.price = request.POST.get("price")
        item.category_id = request.POST.get("category")
        item.save()
        return redirect('products')
    categories_list = Category.objects.all()
    return render(request, "edit_product.html", {"item": item, "categories": categories_list})


def delete_product(request, id):
    try:
        Product.objects.get(id=id).delete()
        return redirect('products')
    except Product.DoesNotExist:
        return HttpResponseNotFound("<h2>Товар не найден</h2>")


# ==================== ДОСТАВКА ТОВАРОВ ====================
def deliveries(request):
    items = Delivery.objects.select_related('product', 'supplier').all()
    return render(request, "deliveries.html", {"deliveries": items})


def create_delivery(request):
    if request.method == "POST":
        Delivery.objects.create(
            product_id=request.POST.get("product"),
            quantity=request.POST.get("quantity"),
            total_price=request.POST.get("total_price"),
            supplier_id=request.POST.get("supplier")
        )
        return redirect('deliveries')
    return render(request, "create_delivery.html", {
        "products": Product.objects.all(),
        "suppliers": Supplier.objects.all()
    })


def edit_delivery(request, id):
    item = Delivery.objects.get(id=id)
    if request.method == "POST":
        item.product_id = request.POST.get("product")
        item.quantity = request.POST.get("quantity")
        item.total_price = request.POST.get("total_price")
        item.supplier_id = request.POST.get("supplier")
        item.save()
        return redirect('deliveries')
    return render(request, "edit_delivery.html", {
        "item": item,
        "products": Product.objects.all(),
        "suppliers": Supplier.objects.all()
    })


def delete_delivery(request, id):
    try:
        Delivery.objects.get(id=id).delete()
        return redirect('deliveries')
    except Delivery.DoesNotExist:
        return HttpResponseNotFound("<h2>Доставка не найдена</h2>")


# ==================== ЗАКАЗЫ ====================
def orders(request):
    items = Order.objects.select_related('customer', 'product', 'employee').all()
    return render(request, "orders.html", {"orders": items})


def create_order(request):
    if request.method == "POST":
        product_id = request.POST.get("product")
        quantity = int(request.POST.get("quantity") or 1)
        product = Product.objects.get(id=product_id)
        total_amount = product.price * quantity

        Order.objects.create(
            order_date=request.POST.get("order_date"),
            quantity=quantity,
            total_amount=total_amount,
            customer_id=request.POST.get("customer"),
            product=product,
            employee_id=request.POST.get("employee")
        )
        return redirect('orders')

    return render(request, "create_order.html", {
        "customers": Customer.objects.all(),
        "products": Product.objects.all(),
        "employees": Employee.objects.all()
    })


def edit_order(request, id):
    item = Order.objects.get(id=id)

    if request.method == "POST":
        product_id = request.POST.get("product")
        quantity = int(request.POST.get("quantity") or 1)
        product = Product.objects.get(id=product_id)

        item.order_date = request.POST.get("order_date")
        item.quantity = quantity
        item.product = product
        item.total_amount = product.price * quantity
        item.customer_id = request.POST.get("customer")
        item.employee_id = request.POST.get("employee")
        item.save()
        return redirect('orders')

    return render(request, "edit_order.html", {
        "item": item,
        "customers": Customer.objects.all(),
        "products": Product.objects.all(),
        "employees": Employee.objects.all()
    })


def delete_order(request, id):
    try:
        Order.objects.get(id=id).delete()
        return redirect('orders')
    except Order.DoesNotExist:
        return HttpResponseNotFound("<h2>Заказ не найден</h2>")


# ==================== ВОЗВРАТЫ ====================
def returns(request):
    items = Return.objects.select_related('order', 'customer').all()
    return render(request, "returns.html", {"returns": items})


def create_return(request):
    if request.method == "POST":
        order_id = request.POST.get("order")
        order = Order.objects.get(id=order_id)
        refund_amount = request.POST.get("refund_amount") or order.total_amount

        Return.objects.create(
            order=order,
            customer_id=request.POST.get("customer"),
            return_datetime=request.POST.get("return_datetime"),
            reason=request.POST.get("reason"),
            refund_amount=refund_amount
        )
        return redirect('returns')

    # Показываем только заказы, по которым ещё нет возврата (связь 1:1)
    available_orders = Order.objects.filter(return__isnull=True).select_related('product', 'customer')
    return render(request, "create_return.html", {
        "orders": available_orders,
        "customers": Customer.objects.all()
    })


def edit_return(request, id):
    item = Return.objects.get(id=id)

    if request.method == "POST":
        order_id = request.POST.get("order")
        order = Order.objects.get(id=order_id)
        refund_amount = request.POST.get("refund_amount") or order.total_amount

        item.order = order
        item.customer_id = request.POST.get("customer")
        item.return_datetime = request.POST.get("return_datetime")
        item.reason = request.POST.get("reason")
        item.refund_amount = refund_amount
        item.save()
        return redirect('returns')

    return render(request, "edit_return.html", {
        "item": item,
        "orders": Order.objects.select_related('product', 'customer').all(),
        "customers": Customer.objects.all()
    })


def delete_return(request, id):
    try:
        Return.objects.get(id=id).delete()
        return redirect('returns')
    except Return.DoesNotExist:
        return HttpResponseNotFound("<h2>Возврат не найден</h2>")


# ==================== АНАЛИТИКА И ЭКСПОРТ ====================
def get_filtered_orders(request):
    orders_qs = Order.objects.select_related(
        'customer', 'product__category', 'employee__position'
    ).all()

    date_from = request.GET.get('date_from')
    date_to = request.GET.get('date_to')
    category_id = request.GET.get('category')
    search = request.GET.get('search')
    sort_by = request.GET.get('sort', 'order_date')

    if date_from:
        orders_qs = orders_qs.filter(order_date__gte=date_from)
    if date_to:
        orders_qs = orders_qs.filter(order_date__lte=date_to)
    if category_id:
        orders_qs = orders_qs.filter(product__category_id=category_id)
    if search:
        orders_qs = orders_qs.filter(product__name__icontains=search)

    allowed_sorts = ['order_date', 'total_amount', 'product__price', 'product__name']
    if sort_by in allowed_sorts:
        orders_qs = orders_qs.order_by(sort_by)

    aggregates = orders_qs.aggregate(
        total_sum=Sum('total_amount'),
        avg_sum=Avg('total_amount'),
        count_orders=Count('id')
    )
    return orders_qs, aggregates


def analytics(request):
    orders_qs, aggregates = get_filtered_orders(request)

    return render(request, "analytics.html", {
        "orders": orders_qs,
        "aggregates": aggregates,
        "categories": Category.objects.all(),
        "selected_category": request.GET.get('category'),
        "date_from": request.GET.get('date_from'),
        "date_to": request.GET.get('date_to'),
        "search": request.GET.get('search'),
        "sort_by": request.GET.get('sort', 'order_date')
    })


def export_orders_csv(request):
    orders_qs, _ = get_filtered_orders(request)

    response = HttpResponse(content_type='text/csv; charset=utf-8-sig')
    response['Content-Disposition'] = 'attachment; filename="orders_report.csv"'
    response.write('\ufeff')

    writer = csv.writer(response, delimiter=';')
    writer.writerow(['ID заказа', 'Дата', 'Количество', 'Цена за ед.', 'Сумма', 'Покупатель', 'Товар', 'Категория', 'Сотрудник'])

    for o in orders_qs:
        writer.writerow([
            o.id,
            o.order_date.strftime('%d.%m.%Y'),
            o.quantity,
            o.product.price,
            o.total_amount,
            f"{o.customer.last_name} {o.customer.first_name}",
            o.product.name,
            o.product.category.name,
            f"{o.employee.last_name} {o.employee.first_name}"
        ])

    return response