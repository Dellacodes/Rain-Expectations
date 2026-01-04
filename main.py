from scipy.stats import binom

# Parameters
n = 30  # number of days
p = 10/30  # probability of rain (expected 10 out of 30)

# Probability of 12 or more days of rain
prob_12_or_more = 1 - binom.cdf(11, n, p)
print(f"P(X >= 12) = {prob_12_or_more:.4f}")

# Probability of between 12 and 18 days of rain (inclusive)
prob_12_to_18 = binom.cdf(18, n, p) - binom.cdf(11, n, p)
print(f"P(12 <= X <= 18) = {prob_12_to_18:.4f}")