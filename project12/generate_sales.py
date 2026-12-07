
import numpy as np
import pandas as pd
from pathlib import Path

SEED = 1234  # Замени на свой seed
rng = np.random.default_rng(SEED)

n = 100_000
categories = ['Электроника', 'Книги', 'Дом', 'Спорт']

# Создаём заказы и закрепляем за каждым одного клиента и дату
order_ids = rng.integers(1, 65001, n)
order_customers = rng.integers(1, 12001, 65000)
order_dates = rng.integers(0, 365, 65000)

df = pd.DataFrame({
    'sale_id': np.arange(1, n + 1),
    'order_id': order_ids,
    'customer_id': order_customers[order_ids - 1],
    'date': pd.Timestamp('2025-01-01') +
            pd.to_timedelta(order_dates[order_ids - 1], unit='D'),
    'product_id': rng.integers(1, 501, n),
    'category': rng.choice(categories, n),
    'quantity': rng.integers(1, 6, n),
    'price': rng.integers(500, 60001, n),
    'status': rng.choice(
        ['paid', 'returned', 'cancelled'],
        n,
        p=[0.90, 0.06, 0.04]
    )
})

Path('data').mkdir(exist_ok=True)
df.to_csv('data/sales_100k.csv', index=False)

print('Данные созданы:', df.shape)
print('Пропуски:', df.isna().sum().sum())
