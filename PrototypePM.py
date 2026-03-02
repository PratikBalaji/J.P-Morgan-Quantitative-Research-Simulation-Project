from datetime import datetime

def price_storage_contract(injection_dates, withdrawal_dates, injection_prices, withdrawal_prices, rate, max_volume, storage_cost_per_month):
    if not injection_dates or not withdrawal_dates:
        print("Error: Injection or withdrawal dates are missing.")
        return 0

    total_value = 0
    current_volume = 0
    

    for price in injection_prices:
        if current_volume + rate <= max_volume:
            total_value -= (price * rate)
            current_volume += rate


    for price in withdrawal_prices:
        if current_volume - rate >= 0:
            total_value += (price * rate)
            current_volume -= rate

    start_date = min(injection_dates)
    end_date = max(withdrawal_dates)
    
    months_stored = (end_date.year - start_date.year) * 12 + (end_date.month - start_date.month)
    
    months_stored = max(1, months_stored)
    
    total_storage_fees = months_stored * storage_cost_per_month
    
    return total_value - total_storage_fees

my_inj_dates = [datetime(2023, 6, 1)]
my_with_dates = [datetime(2023, 12, 1)]
my_inj_prices = [2.50]
my_with_prices = [5.00]

result = price_storage_contract(
    my_inj_dates, 
    my_with_dates, 
    my_inj_prices, 
    my_with_prices, 
    1000000, 5000000, 100000
)

print(f"Final Value: ${result:,.2f}")