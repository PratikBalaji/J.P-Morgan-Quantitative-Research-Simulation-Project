import pandas as pd
import numpy as np

# 1. Load the data
df = pd.read_csv('Task 3 and 4_Loan_Data.csv')

# 2. Prepare the data: we only need FICO score and the default status
data = df[['fico_score', 'default']].sort_values('fico_score')
fico_scores = data['fico_score'].values
defaults = data['default'].values

def log_likelihood(n, k):
    """Calculates log-likelihood for a bucket with n records and k defaults."""
    if n == 0: return 0
    p = k / n
    if p == 0 or p == 1: return 0
    return k * np.log(p) + (n - k) * np.log(1 - p)

def solve_buckets(scores, defaults, num_buckets):
    n_total = len(scores)
    # Pre-calculate counts of records and defaults for all possible ranges
    # This speeds up the Dynamic Programming process
    unique_scores = np.unique(scores)
    n_unique = len(unique_scores)
    
    # DP table to store max log-likelihood
    # dp[i][j] = max log-likelihood for i scores using j buckets
    dp = np.zeros((n_unique + 1, num_buckets + 1))
    dp.fill(-np.inf)
    dp[0][0] = 0
    
    # To store boundaries for backtracking
    boundaries = np.zeros((n_unique + 1, num_buckets + 1), dtype=int)

    # Dynamic Programming logic
    for j in range(1, num_buckets + 1):
        for i in range(1, n_unique + 1):
            for m in range(i):
                # Calculate stats for the bucket from unique_scores[m] to unique_scores[i-1]
                mask = (scores >= unique_scores[m]) & (scores <= unique_scores[i-1])
                n_bucket = np.sum(mask)
                k_bucket = np.sum(defaults[mask])
                
                ll = log_likelihood(n_bucket, k_bucket)
                if dp[m][j-1] + ll > dp[i][j]:
                    dp[i][j] = dp[m][j-1] + ll
                    boundaries[i][j] = m

    # Backtrack to find the actual score boundaries
    res = []
    curr = n_unique
    for j in range(num_buckets, 0, -1):
        prev = boundaries[curr][j]
        res.append(unique_scores[prev])
        curr = prev
        
    return sorted(res)

# 3. Run the solver (Targeting 10 buckets as a standard rating scale)
num_buckets = 10
optimal_boundaries = solve_buckets(fico_scores, defaults, num_buckets)

print(f"Optimal FICO Boundaries for {num_buckets} buckets:")
for i, boundary in enumerate(optimal_boundaries):
    upper = optimal_boundaries[i+1] if i+1 < len(optimal_boundaries) else 850
    print(f"Rating {i+1}: {boundary} - {upper}")