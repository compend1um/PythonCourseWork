import os
import django
from datetime import date, datetime
from decimal import Decimal

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from shopapp.models import (
    Category, Supplier, Position, Customer, Employee,
    Product, Delivery, Order, Return
)


def run():
    print("Очистка старых данных...")
    Return.objects.all().delete()
    Order.objects.all().delete()
    Delivery.objects.all().delete()
    Product.objects.all().delete()
    Employee.objects.all().delete()
    Customer.objects.all().delete()
    Position.objects.all().delete()
    Supplier.objects.all().delete()
    Category.objects.all().delete()

    # 1. Должности (4 шт.)
    positions_data = [
        ("Менеджер по продажам", Decimal("60000.00")),
        ("Старший консультант", Decimal("75000.00")),
        ("Кладовщик-логист", Decimal("55000.00")),
        ("Руководитель отдела", Decimal("110000.00")),
    ]
    positions = [Position.objects.create(name=n, salary=s) for n, s in positions_data]

    # 2. Сотрудники (4 чел.)
    employees_data = [
        ("Иванов", "Алексей", "Петрович", "+7-900-101-01-01", date(2022, 3, 15), positions[0]),
        ("Петрова", "Мария", "Сергеевна", "+7-900-101-02-02", date(2021, 7, 1), positions[1]),
        ("Сидоров", "Дмитрий", None, "+7-900-101-03-03", date(2023, 1, 10), positions[2]),
        ("Кузнецов", "Олег", "Викторович", "+7-900-101-04-04", date(2020, 11, 20), positions[3]),
    ]
    employees = [
        Employee.objects.create(
            last_name=ln, first_name=fn, middle_name=mn,
            phone=ph, hire_date=hd, position=pos
        ) for ln, fn, mn, ph, hd, pos in employees_data
    ]

    # 3. Категории товаров (5 шт.)
    categories_data = [
        "Видеокарты",
        "Процессоры",
        "Материнские платы",
        "Оперативная память",
        "SSD накопители",
    ]
    categories = [Category.objects.create(name=c) for c in categories_data]

    # 4. Поставщики (3 шт.)
    suppliers_data = [
        "ООО «ЧипДип»",
        "АО «ТехноЛайн»",
        "ИП Смирнов А.В.",
    ]
    suppliers = [Supplier.objects.create(name=s) for s in suppliers_data]

    # 5. Покупатели (10 чел.)
    customers_data = [
        ("Смирнов", "Иван", "Александрович", "+7-901-201-01-01"),
        ("Волкова", "Елена", "Игоревна", "+7-901-201-02-02"),
        ("Морозов", "Павел", "Дмитриевич", "+7-901-201-03-03"),
        ("Соколова", "Анна", "Сергеевна", "+7-901-201-04-04"),
        ("Лебедев", "Максим", None, "+7-901-201-05-05"),
        ("Козлов", "Артем", "Владимирович", "+7-901-201-06-06"),
        ("Новикова", "Ольга", "Петровна", "+7-901-201-07-07"),
        ("Федоров", "Никита", "Алексеевич", "+7-901-201-08-08"),
        ("Егорова", "Татьяна", "Михайловна", "+7-901-201-09-09"),
        ("Павлов", "Роман", "Олегович", "+7-901-201-10-10"),
    ]
    customers = [
        Customer.objects.create(
            last_name=ln, first_name=fn, middle_name=mn, phone=ph
        ) for ln, fn, mn, ph in customers_data
    ]

    # 6. Товары (15 шт.)
    products_data = [
        ("Nvidia GeForce RTX 4060", Decimal("42000.00"), categories[0]),
        ("Nvidia GeForce RTX 4070 Super", Decimal("75000.00"), categories[0]),
        ("Nvidia GeForce RTX 4080", Decimal("130000.00"), categories[0]),
        ("AMD Radeon RX 7800 XT", Decimal("68000.00"), categories[0]),
        ("Intel Core i5-13400F", Decimal("19500.00"), categories[1]),
        ("Intel Core i7-14700K", Decimal("42000.00"), categories[1]),
        ("AMD Ryzen 5 7500F", Decimal("16500.00"), categories[1]),
        ("AMD Ryzen 7 7800X3D", Decimal("38000.00"), categories[1]),
        ("ASUS TUF Gaming B760-PLUS", Decimal("17000.00"), categories[2]),
        ("MSI MAG B650 TOMAHAWK", Decimal("21000.00"), categories[2]),
        ("Gigabyte Z790 AORUS", Decimal("32000.00"), categories[2]),
        ("Kingston FURY DDR5 16GB", Decimal("6500.00"), categories[3]),
        ("Corsair Vengeance DDR5 32GB", Decimal("12500.00"), categories[3]),
        ("Samsung 980 PRO 1TB NVMe", Decimal("9500.00"), categories[4]),
        ("WD Black SN850X 2TB NVMe", Decimal("18000.00"), categories[4]),
    ]
    products = [
        Product.objects.create(name=n, price=p, category=cat)
        for n, p, cat in products_data
    ]

    # 7. Доставки товаров (10 шт.)
    deliveries_data = [
        (products[0], 10, Decimal("420000.00"), suppliers[0]),
        (products[1], 5, Decimal("375000.00"), suppliers[0]),
        (products[2], 3, Decimal("390000.00"), suppliers[1]),
        (products[3], 7, Decimal("476000.00"), suppliers[0]),
        (products[4], 20, Decimal("390000.00"), suppliers[1]),
        (products[5], 8, Decimal("336000.00"), suppliers[1]),
        (products[6], 15, Decimal("247500.00"), suppliers[2]),
        (products[8], 12, Decimal("204000.00"), suppliers[2]),
        (products[11], 30, Decimal("195000.00"), suppliers[1]),
        (products[13], 25, Decimal("237500.00"), suppliers[0]),
    ]
    for prod, qty, total, supp in deliveries_data:
        Delivery.objects.create(product=prod, quantity=qty, total_price=total, supplier=supp)

    # 8. Заказы (15 шт.) — с указанием quantity, сумма посчитается автоматически
    orders_data = [
        (date(2024, 1, 10), products[0], 1, customers[0], employees[0]),
        (date(2024, 1, 15), products[4], 2, customers[1], employees[0]),
        (date(2024, 2, 3), products[1], 1, customers[2], employees[1]),
        (date(2024, 2, 20), products[11], 4, customers[3], employees[1]),
        (date(2024, 3, 5), products[5], 1, customers[4], employees[0]),
        (date(2024, 3, 18), products[13], 2, customers[5], employees[1]),
        (date(2024, 4, 2), products[2], 1, customers[6], employees[3]),
        (date(2024, 4, 11), products[6], 2, customers[7], employees[0]),
        (date(2024, 5, 7), products[8], 1, customers[8], employees[1]),
        (date(2024, 5, 22), products[12], 2, customers[9], employees[0]),
        (date(2024, 6, 1), products[7], 1, customers[0], employees[3]),
        (date(2024, 6, 14), products[14], 1, customers[2], employees[1]),
        (date(2024, 7, 9), products[9], 1, customers[4], employees[0]),
        (date(2024, 8, 19), products[3], 1, customers[5], employees[1]),
        (date(2024, 9, 25), products[10], 1, customers[7], employees[3]),
    ]
    orders = []
    for d, prod, qty, cust, emp in orders_data:
        total = prod.price * qty
        order = Order.objects.create(
            order_date=d,
            quantity=qty,
            total_amount=total,
            customer=cust,
            product=prod,
            employee=emp
        )
        orders.append(order)

    # 9. Возвраты (4 шт., связь 1:1 с заказами)
    returns_data = [
        (orders[1], customers[1], datetime(2024, 1, 18, 14, 30, 0), "Не подошла совместимость с материнской платой", Decimal("39000.00")),
        (orders[4], customers[4], datetime(2024, 3, 9, 11, 15, 0), "Брак процессора (не стартует система)", Decimal("42000.00")),
        (orders[8], customers[8], datetime(2024, 5, 12, 16, 45, 0), "Повреждена упаковка при доставке", Decimal("17000.00")),
        (orders[13], customers[5], datetime(2024, 8, 25, 10, 0, 0), "Шум вентиляторов, передумал", Decimal("68000.00")),
    ]
    for order, cust, dt, reason, refund in returns_data:
        Return.objects.create(
            order=order,
            customer=cust,
            return_datetime=dt,
            reason=reason,
            refund_amount=refund
        )

    print("База данных успешно заполнена!")
    print(f"Должностей: {Position.objects.count()}")
    print(f"Сотрудников: {Employee.objects.count()}")
    print(f"Категорий: {Category.objects.count()}")
    print(f"Поставщиков: {Supplier.objects.count()}")
    print(f"Покупателей: {Customer.objects.count()}")
    print(f"Товаров: {Product.objects.count()}")
    print(f"Доставок: {Delivery.objects.count()}")
    print(f"Заказов: {Order.objects.count()}")
    print(f"Возвратов: {Return.objects.count()}")


if __name__ == "__main__":
    run()