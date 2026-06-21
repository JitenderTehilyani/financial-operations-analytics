import pandas as pd
import numpy as np
from datetime import datetime, timedelta

print("Initializing data engine for Financial Operations Analytics...")
np.random.seed(42)

# 1. Create monthly_revenue.csv (48 months of historical trend)
start_date = datetime(2022, 1, 1)
months = 48
dates = [start_date + timedelta(days=31 * i) for i in range(months)]
dates = [d.replace(day=1) for d in dates]

total_revenue = []
base_rev = 50000
for i in range(months):
    # Add growth trend + seasonal October spike + noise
    trend = i * 4500
    seasonal = 25000 if dates[i].month == 10 else 0
    noise = np.random.normal(0, 4000)
    total_revenue.append(round(base_rev + trend + seasonal + noise, 2))

num_transactions = [int(rev / np.random.uniform(220, 260)) for rev in total_revenue]
avg_transaction = [round(rev / tx, 2) for rev, tx in zip(total_revenue, num_transactions)]

monthly_rev_df = pd.DataFrame({
    'year_month': [d.strftime('%Y-%m-%d') for d in dates],
    'total_revenue': total_revenue,
    'num_transactions': num_transactions,
    'avg_transaction': avg_transaction,
    'unique_customers': [int(tx * 0.95) for tx in num_transactions],
    'revenue_growth': [0.0] + [round(((total_revenue[i] - total_revenue[i-1])/total_revenue[i-1])*100, 2) for i in range(1, months)],
    'month': [d.month for d in dates],
    'quarter': [(d.month-1)//3 + 1 for d in dates],
    'is_q4': [1 if d.month in [10,11,12] else 0 for d in dates]
})
monthly_rev_df.to_csv('data/raw/monthly_revenue.csv', index=False)

# 2. Create financial_customers.csv (1000 accounts)
segments = ['Startup', 'Small Business', 'Mid-Market', 'Enterprise']
industries = ['Healthcare', 'Retail', 'Technology', 'Finance', 'Manufacturing', 'Real Estate']
countries = ['USA', 'UK', 'Canada', 'Australia', 'Other']
plans = ['Basic', 'Professional', 'Business']
mrr_map = {'Basic': 49, 'Professional': 149, 'Business': 399}

cust_ids = [f"CUST_{i:05d}" for i in range(1000)]
signup_dates = [(datetime(2023, 1, 1) + timedelta(days=int(np.random.randint(0, 700)))).strftime('%m/%d/%y') for _ in range(1000)]
chosen_plans = np.random.choice(plans, size=1000, p=[0.5, 0.3, 0.2])

churn_flags = np.random.choice([0, 1], size=1000, p=[0.82, 0.18])
churn_dates = []
for flag in churn_flags:
    if flag == 1:
        churn_dates.append((datetime(2025, 1, 1) + timedelta(days=int(np.random.randint(0, 365)))).strftime('%m/%d/%y'))
    else:
        churn_dates.append(np.nan)

customers_df = pd.DataFrame({
    'customer_id': cust_ids,
    'signup_date': signup_dates,
    'segment': np.random.choice(segments, size=1000),
    'industry': np.random.choice(industries, size=1000),
    'country': np.random.choice(countries, size=1000),
    'plan': chosen_plans,
    'mrr': [mrr_map[p] for p in chosen_plans],
    'contract_length': np.random.choice([1, 12, 24, 36], size=1000),
    'support_tickets': np.random.randint(0, 12, size=1000),
    'usage_score': np.random.randint(10, 100, size=1000),
    'nps_score': np.random.randint(-30, 100, size=1000),
    'churn_date': churn_dates
})
customers_df.to_csv('data/raw/financial_customers.csv', index=False)

# 3. Create financial_transactions.csv
tx_data = []
tx_id_counter = 100000
for i, row in customers_df.iterrows():
    # Generate 5 to 15 continuous monthly subscription transactions per client
    num_tx = np.random.randint(5, 16)
    base_date = datetime.strptime(row['signup_date'], '%m/%d/%y')
    for m_idx in range(num_tx):
        tx_date = base_date + timedelta(days=30 * m_idx)
        tx_data.append({
            'transaction_id': f"TX_{tx_id_counter}",
            'customer_id': row['customer_id'],
            'transaction_date': tx_date.strftime('%m/%d/%y'),
            'payment_method': np.random.choice(['Credit Card', 'ACH', 'Wire Transfer', 'PayPal']),
            'year_month': tx_date.strftime('%Y-%m'),
            'status': np.random.choice(['Completed', 'Failed', 'Refunded'], p=[0.94, 0.04, 0.02]),
            'transaction_amount': round(row['mrr'] * np.random.uniform(0.98, 1.02), 2),
            'cohort_month': base_date.strftime('%Y-%m')
        })
        tx_id_counter += 1

transactions_df = pd.DataFrame(tx_data)
transactions_df.to_csv('data/raw/financial_transactions.csv', index=False)

print("🎉 Datasets successfully deployed into data/raw/ folder!")