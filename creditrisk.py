import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score


df = pd.read_csv('Task 3 and 4_Loan_Data.csv')


X = df.drop(['customer_id', 'default'], axis=1)
y = df['default']


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression(max_iter=1000) 
model.fit(X_train, y_train)

def predict_expected_loss(customer_data, recovery_rate=0.10):
    pd_value = model.predict_proba(customer_data)[0][1]

    expected_loss = pd_value * (1 - recovery_rate)

    return pd_value, expected_loss


example_customer = X_test.iloc[[0]]
pd_val, loss_val = predict_expected_loss(example_customer)

print(f"Probability of Default: {pd_val:.2%}")
print(f"Expected Loss (assuming 10% recovery): ${loss_val:,.2f}")