from django.db import models


# Справочник: Категория товара
class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название категории")

    class Meta:
        db_table = 'category'
        verbose_name = 'Категория товара'
        verbose_name_plural = 'Категории товаров'

    def __str__(self):
        return self.name


# Справочник: Поставщик
class Supplier(models.Model):
    name = models.CharField(max_length=150, verbose_name="Название поставщика")

    class Meta:
        db_table = 'supplier'
        verbose_name = 'Поставщик'
        verbose_name_plural = 'Поставщики'

    def __str__(self):
        return self.name


# Справочник: Должность
class Position(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название должности")
    salary = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Оклад")

    class Meta:
        db_table = 'position'
        verbose_name = 'Должность'
        verbose_name_plural = 'Должности'

    def __str__(self):
        return self.name


# Покупатель
class Customer(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Имя")
    last_name = models.CharField(max_length=50, verbose_name="Фамилия")
    middle_name = models.CharField(max_length=50, blank=True, null=True, verbose_name="Отчество")
    phone = models.CharField(max_length=20, unique=True, verbose_name="Номер телефона")

    class Meta:
        db_table = 'customer'
        verbose_name = 'Покупатель'
        verbose_name_plural = 'Покупатели'

    def __str__(self):
        return f"{self.last_name} {self.first_name}"


# Сотрудник
class Employee(models.Model):
    last_name = models.CharField(max_length=50, verbose_name="Фамилия")
    first_name = models.CharField(max_length=50, verbose_name="Имя")
    middle_name = models.CharField(max_length=50, blank=True, null=True, verbose_name="Отчество")
    phone = models.CharField(max_length=20, unique=True, verbose_name="Номер телефона")
    hire_date = models.DateField(verbose_name="Дата трудоустройства")
    position = models.ForeignKey(Position, on_delete=models.CASCADE, verbose_name="Должность")

    class Meta:
        db_table = 'employee'
        verbose_name = 'Сотрудник'
        verbose_name_plural = 'Сотрудники'

    def __str__(self):
        return f"{self.last_name} {self.first_name} ({self.position.name})"


# Товар
class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название товара")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория товара")

    class Meta:
        db_table = 'product'
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'

    def __str__(self):
        return self.name


# Доставка товаров
class Delivery(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Товар")
    quantity = models.IntegerField(verbose_name="Количество")
    total_price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Общая цена")
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, verbose_name="Поставщик")

    class Meta:
        db_table = 'delivery'
        verbose_name = 'Доставка товаров'
        verbose_name_plural = 'Доставки товаров'


# Заказ
class Order(models.Model):
    order_date = models.DateField(verbose_name="Дата заказа")
    quantity = models.IntegerField(default=1, verbose_name="Количество")
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Сумма")
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, verbose_name="Покупатель")
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Товар")
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name="Сотрудник")

    class Meta:
        db_table = 'orders'
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'

    def save(self, *args, **kwargs):
        if self.product_id and self.quantity:
            self.total_amount = self.product.price * self.quantity
        super().save(*args, **kwargs)


# Возврат (связь с Заказом 1:1, с Покупателем 1:N)
class Return(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE, verbose_name="Заказ")
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, verbose_name="Покупатель")
    return_datetime = models.DateTimeField(verbose_name="Дата и время возврата")
    reason = models.CharField(max_length=255, verbose_name="Причина")
    refund_amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Сумма возврата")

    class Meta:
        db_table = 'return'
        verbose_name = 'Возврат'
        verbose_name_plural = 'Возвраты'