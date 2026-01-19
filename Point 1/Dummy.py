import pandas as pd
import numpy as np
import datetime

# Case 1 — Create Customer Data
def customer_dummy(rows, rand):
    first_names = rand.choice(
        ['Astrid', 'Diva', 'Leya', 'Dwayne', 'Axal', 'Dixa','Diman', 'Nurah', 'Sabka', 'Lala', None],
        size=rows, p=[0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.05,0.05]
    )

    last_names = rand.choice(
        ['Doe', 'Smith', 'Tan', 'Wong', 'Kumar', 'Ng','Dre', 'Gn', 'Sing', 'Bre', None],
        size=rows, p=[0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.05,0.05]
    )

    ages = np.random.randint(17, 67, size=rows).astype(float)
    for i in rand.choice(rows, size=int(rows * 0.05), replace=False):
        ages[i] = np.nan

    countries = rand.choice(
        ['US', 'UK', 'ID', 'SG', 'FR', None],
        size=rows, p=[0.2,0.2,0.2,0.2,0.1,0.1]
    )

    df_customers = pd.DataFrame({
        'first_name': first_names,
        'last_name': last_names,
        'age': ages,
        'country': countries
    })
    return df_customers


# Case 2 — Create Time Entries
def time_dummy(rows, rand):
    def random_time_str(size):
        hours = rand.integers(6, 19, size=size)
        minutes = rand.integers(0, 60, size=size)
        seconds = rand.integers(0, 60, size=size)
        return [
            datetime.time(h, m, s).strftime('%H:%M:%S')
            for h, m, s in zip(hours, minutes, seconds)
        ]

    entry_times = random_time_str(rows)
    exit_times = []
    for t in entry_times:
        h, m, s = map(int, t.split(':'))
        distance = rand.integers(4, 11)
        new_h = (h + distance) % 24
        exit_time = datetime.time(new_h, m, s).strftime('%H:%M:%S')
        exit_times.append(exit_time)

    breaks = rand.integers(0, 61, size=rows)
    departments = rand.choice(
        ['Sales', 'Engineering', 'HR', 'IT', None, ''],
        size=rows, p=[0.2,0.2,0.2,0.2,0.1,0.1]
    )

    df_time = pd.DataFrame({
        'entry_time': entry_times,
        'exit_time': exit_times,
        'break_duration': breaks,
        'department': departments
    })
    return df_time


# Case 3 — Create Sales Data
def sales_dummy(rows, rand):
    sales_reps = rand.choice(['Alice', 'Bob', 'Carol', 'Dave', 'Eve', 'Farn'], size=rows)

    products_pool = ['Product A', 'Product B', 'Product C', 'Product D', 'Product E']

    products_sold = [
        ','.join(rand.choice(products_pool, size=rand.integers(1, 4), replace=False))
        for _ in range(rows)
    ]

    amounts = [f"${rand.integers(50, 1000)}.{rand.integers(0, 99):02d}" for _ in range(rows)]
    sale_dates = pd.date_range('2024-01-01', periods=rows).astype(str)
    discounts = rand.choice(['Yes', 'No'], size=rows, p=[0.15, 0.85])

    df_sales = pd.DataFrame({
        'sales_rep': sales_reps,
        'sales_amount': amounts,
        'sale_date': sale_dates,
        'products_sold': products_sold,
        'discount_applied': discounts
    })
    return df_sales
