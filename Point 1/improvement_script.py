import pandas as pd
from datetime import datetime, timedelta

# Case 1 — Clean Customer Data
def clean_customer_data_imp(df):
    known_countries = {"US", "UK", "ID", "SG"}

    full_names = []
    cleaned_ages = []
    is_adults = []
    standardized_countries = []

    first_names = df['first_name'].values
    last_names = df['last_name'].values
    ages = df['age'].values
    countries = df['country'].values

    for i in range(len(df)):
        first = str(first_names[i]).strip().title() if pd.notna(first_names[i]) else "Unknown"
        last = str(last_names[i]).strip().title() if pd.notna(last_names[i]) else "Unknown"
        full_names.append(f"{first} {last}".strip())

        try:
            age = int(ages[i])
        except (ValueError, TypeError):
            age = -1
        cleaned_ages.append(age)
        is_adults.append(age >= 18)

        country = str(countries[i]).strip().upper() if pd.notna(countries[i]) else "XX"
        standardized_countries.append(country if country in known_countries else "XX")

    df = df.assign(
        full_name=full_names,
        cleaned_age=cleaned_ages,
        is_adult=is_adults,
        country_code=standardized_countries
    )
    return df


# Case 2 — Preprocess Time Entries
def preprocess_time_entries_imp(df):
    work_durations = []
    work_day_labels = []
    departments = []

    entry_times = df['entry_time'].values
    exit_times = df['exit_time'].values
    break_durations = df['break_duration'].values
    dept_values = df['department'].values

    for i in range(len(df)):
        entry_val = entry_times[i]
        exit_val = exit_times[i]
        break_val = break_durations[i]
        dept_val = dept_values[i]

        def parse_time(value):
            try:
                return datetime.strptime(str(value), '%H:%M:%S')
            except (ValueError, TypeError):
                return None

        entry_time = parse_time(entry_val)
        exit_time = parse_time(exit_val)

        try:
            break_duration = int(break_val)
        except (ValueError, TypeError):
            break_duration = 0

        if entry_time and exit_time:
            diff = (exit_time - entry_time).seconds
            total_seconds = max(diff - (break_duration * 60), 0)
            work_durations.append(str(timedelta(seconds=total_seconds)))

            total_hours = (diff / 3600) - (break_duration / 60)
            if total_hours < 5:
                work_day_labels.append('Short Day')
            elif total_hours >= 8:
                work_day_labels.append('Long Day')
            else:
                work_day_labels.append('Regular Day')
        else:
            work_durations.append('Invalid Time')
            work_day_labels.append('Invalid Entry')

        dept = str(dept_val).strip() if pd.notna(dept_val) else ""
        departments.append(dept if dept else "Unknown")

    df = df.assign(
        work_duration=work_durations,
        work_day_label=work_day_labels,
        department=departments
    )
    return df


# Case 3 — Preprocess Sales Data
def preprocess_sales_data_imp(df):
    df['sales_amount'] = (df['sales_amount'].astype(str).str.replace(r'[^0-9.]', '', regex=True).replace('', '0') .astype(float))

    df['sale_date'] = pd.to_datetime(df['sale_date'], errors='coerce')

    df['products_sold'] = df['products_sold'].fillna('')

    grouped = df.groupby('sales_rep', dropna=False).agg(
        total_sales=('sales_amount', 'sum'),
        average_sales_amount=('sales_amount', 'mean'),
        discount_count=('discount_applied', lambda x: (x == 'Yes').sum()),
        unique_products=('products_sold', lambda x: set().union(*[
            {p.strip() for p in str(prod).split(',') if p.strip()} for prod in x
        ]))
    ).reset_index()

    df = df.merge(grouped, on='sales_rep', how='left')

    return df

