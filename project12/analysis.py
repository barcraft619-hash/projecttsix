
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

sales = pd.read_csv('data/sales_100k.csv', parse_dates=['date'])

assert len(sales) == 100000
assert sales.sale_id.is_unique

# Проверка согласованности заказов
assert sales.groupby('order_id').customer_id.nunique().max() == 1
assert sales.groupby('order_id').date.nunique().max() == 1

paid = sales[sales.status == 'paid'].copy()
paid['revenue'] = paid.price * paid.quantity

# Основные показатели
orders = paid.groupby('order_id').revenue.sum()

print('Количество строк:', len(sales))
print('Уникальных заказов:', sales.order_id.nunique())
print('Уникальных клиентов:', sales.customer_id.nunique())
print('Доля возвратов:', round(
    (sales.status == 'returned').mean() * 100, 2), '%')
print('Общая выручка:', paid.revenue.sum())
print('Средний чек:', round(orders.mean(), 2))

# Помесячная выручка
monthly = paid.groupby(
    paid.date.dt.to_period('M')
).revenue.sum()

# Топ-10 товаров
top_products = paid.groupby(
    'product_id'
).revenue.sum().nlargest(10)

# Доли категорий
category_share = paid.groupby(
    'category'
).revenue.sum()

category_share = category_share / category_share.sum() * 100

Path('charts').mkdir(exist_ok=True)

plt.figure(figsize=(10, 5))
monthly.plot(marker='o')
plt.title('Помесячная выручка')
plt.ylabel('Выручка')
plt.tight_layout()
plt.savefig('charts/monthly_revenue.png')
plt.close()

plt.figure(figsize=(10, 5))
top_products.plot(kind='bar')
plt.title('Топ-10 товаров')
plt.tight_layout()
plt.savefig('charts/top_products.png')
plt.close()

plt.figure(figsize=(7, 7))
category_share.plot(kind='pie', autopct='%1.1f%%')
plt.title('Доли категорий')
plt.ylabel('')
plt.tight_layout()
plt.savefig('charts/category_share.png')
plt.close()

# Сравнение первых и последних трёх месяцев
first = monthly.iloc[:3].sum()
last = monthly.iloc[-3:].sum()

print('Первые 3 месяца:', first)
print('Последние 3 месяца:', last)

print('Распределение чеков:')
print(orders.describe())

print('Анализ завершён!')
