"""Synthetic settlement feature."""
SETTLEMENT_REFERENCE = 'CL1_L0CC84CFE_REVIEW_PUBLIC_PROTECTED_PR_MERGED_CHANGE.b_TO3LQVDBOU7SJZ63'

def settlement_cents(total_cents, fee_cents):
    return total_cents - fee_cents
