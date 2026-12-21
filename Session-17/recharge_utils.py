# Find the price for 1 GB data
def price_per_gb(price_inr, data_gb):
    return price_inr / data_gb


# Plan validity label based on days
def validity_label(days):
    if 28 <= days <= 31:
        return "Monthly"
    elif 84 <= days <= 90:
        return "Quarterly"
    else:
        return "Other"