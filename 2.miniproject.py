import pandas as pd

df = pd.read_csv(r'C:\Users\Пользователь\Desktop\Аналитик данных 1\[SW.BAND] 2 МОДУЛЬ PYTHON\[SW.BAND] Данные для Минипроектов\2_bookings.csv',
                 encoding='windows-1251', sep=';')

df = df.rename(columns={'Hotel': 'hotel',
                        'Is Canceled': 'is_canceled',
                        'Lead Time': 'lead_time',
                        'arrival full date': 'arrival_full_date',
                        'Arrival Date Year': 'arrival_date_year',
                        'Arrival Date Month': 'arrival_date_month',
                        'Arrival Date Week Number': 'arrival_date_week_number',
                        'Arrival Date Day of Month': 'arrival_date_day_of_month',
                        'Stays in Weekend nights': 'stays_in_weekend_nights',
                        'Stays in week nights': 'stays_in_week_nights',
                        'stays total nights': 'stays_total_nights',
                        'Adults': 'adults',
                        'Children': 'children',
                        'Babies': 'babies',
                        'Meal': 'meal',
                        'Country': 'country',
                        'Reserved Room Type': 'reserved_room_type',
                        'Assigned room type': 'assigned_room_type',
                        'customer type': 'customer_type',
                        'Reservation Status': 'reservation_status',
                        'Reservation status_date': 'reservation_status_date'})

# Пользователи из каких стран совершили наибольшее число успешных бронирований? Укажите топ-5.
top_5_countries = (df.groupby('country')
                   .size()
                   .sort_values(ascending=False)
                   .head(5))

print(top_5_countries)

# print(df['hotel'].unique()) узнал типы отелей
# На сколько ночей в среднем бронируют отели разных типов?
avg_nights = (df.groupby('hotel')['stays_total_nights']
              .mean()
              .round(2)
              .reset_index())

print(avg_nights)

# Иногда тип номера, полученного клиентом (assigned_room_type), отличается от изначально забронированного (reserved_room_type).
# Такое может произойти, например, по причине овербукинга. Сколько подобных наблюдений встретилось в датасете?

mismatch_count = ((df['reserved_room_type'] != df['assigned_room_type']).
                  sum())
print(mismatch_count)

# Проанализируйте даты запланированного прибытия. На какой месяц чаще всего успешно оформляли бронь в 2016?

success_2016 = (df[(df['is_canceled'] == 0) & (df['arrival_date_year'] == 2016)]
                .groupby('arrival_date_month')
                .size()
                .sort_values(ascending=False)
                .head(1))
print('2016', success_2016)

# Изменился ли самый популярный месяц в 2017?

success_2017 = (df[(df['is_canceled'] == 0) & (df['arrival_date_year'] == 2017)]
                .groupby('arrival_date_month')
                .size()
                .sort_values(ascending=False)
                .head(1))
print('2017', success_2017)

# Сгруппируйте данные по годам и проверьте, на какой месяц бронирования отеля типа City Hotel отменялись чаще всего в каждый из периодов.

city_cancel = (df[(df['is_canceled'] == 1) & (df['hotel'] == 'City Hotel')]
               .groupby(['arrival_date_year', 'arrival_date_month'])
               .size()
               .reset_index(name='cancellations'))

# выбираем для каждого года месяц с макс. отменами

max_cancel_by_year = city_cancel.loc[city_cancel.groupby('arrival_date_year')['cancellations'].idxmax()]
print(max_cancel_by_year)

# Посмотрите на числовые характеристики трёх переменных: adults, children и babies. Какая из них имеет наибольшее среднее значение?

people_mean = (df[['adults', 'children', 'babies']].mean())
print(people_mean)

# Создайте колонку total_kids, объединив children и babies. Для отелей какого типа среднее значение переменной оказалось наибольшим?

df['total_kids'] = (df['children'] + df['babies'])
avg_kids_by_hotel = (df.groupby('hotel')['total_kids']
                     .mean())
print(avg_kids_by_hotel)

# Создайте переменную has_kids, которая принимает значение True, если клиент при бронировании указал хотя бы одного ребенка (total_kids), в противном случае – False.
# Посчитайте отношение количества ушедших пользователей к общему количеству клиентов, выраженное в процентах (churn rate).
# Укажите, среди какой группы показатель выше.

df['has_kids'] = df['total_kids'] > 0

churn_rate = (df.groupby('has_kids')['is_canceled']
              .mean() * 100)

print(churn_rate)

group_with_max = churn_rate.idxmax()
value_max = churn_rate.max()
print(f"Более высокий churn rate у группы has_kids={group_with_max}: {value_max:.2f}%")

df.to_csv("my_dataframe.csv", index=False, encoding="utf-8")

