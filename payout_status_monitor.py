import pandas as pd
from datetime import date
import sqlalchemy

# SQL Connection
engine = sqlalchemy.create_engine("mysql+pymysql://root:Abhishek123#@localhost/payout_monitor")

query = '''
SELECT transaction_id, customer_id, payout_amount, payout_date, payout_status
FROM payouts
WHERE payout_date = CURDATE();
'''

payouts_df = pd.read_sql(query, engine)

payouts_df['Status_Flag'] = payouts_df['payout_status'].apply(lambda x: 'OK' if x == 'SUCCESS' else 'CHECK')
summary = payouts_df.groupby('Status_Flag')['payout_amount'].agg(['count', 'sum']).reset_index()

output_file = f"Payout_Report_{date.today()}.xlsx"
with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
    summary.to_excel(writer, sheet_name='Summary', index=False)
    payouts_df.to_excel(writer, sheet_name='Detailed_Transactions', index=False)

print(f"✅ Report generated: {output_file}")
