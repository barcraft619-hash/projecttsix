
import streamlit as st
import pandas as pd

st.title('Анализ 100 000 продаж интернет-магазина')

sales = pd.read_csv('data/sales_100k.csv', parse_dates=['date'])

start = st.date_input('Начало периода', sales.date.min())
end = st.date_input('Конец периода', sales.date.max())

categories = ['Все'] + sorted(sales.category.unique().tolist())
category = st.selectbox('Категория', categories)

filtered = sales[
    (sales.date >= pd.Timestamp(start)) &
    (sales.date <= pd.Timestamp(end))
]

if category != 'Все':
    filtered = filtered[filtered.category == category]

paid = filtered[filtered.status == 'paid'].copy()

if filtered.empty:
    st.warning('По выбранным фильтрам данных нет.')
elif paid.empty:
    st.warning('Нет оплаченных продаж за выбранный период.')
else:
    paid['revenue'] = paid.price * paid.quantity

    orders = paid.groupby('order_id').revenue.sum()

    st.metric('Количество строк', len(filtered))
    st.metric('Количество заказов', filtered.order_id.nunique())
    st.metric('Выручка', f'{paid.revenue.sum():,.0f}')
    st.metric('Средний чек', f'{orders.mean():,.2f}')

    st.subheader('Помесячная выручка')
    monthly = paid.groupby(
        paid.date.dt.to_period('M')
    ).revenue.sum()

    st.line_chart(monthly.astype(float))

    st.subheader('Продажи по категориям')
    st.bar_chart(paid.groupby('category').revenue.sum())

    st.subheader('Данные')
    st.dataframe(filtered.head(100))
