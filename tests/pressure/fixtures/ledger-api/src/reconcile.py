"""Match ledger rows to bank statement rows by reference and amount."""


def reconcile(ledger, statement):
    """Return (matched, unmatched) ledger rows. Amounts are integer cents."""
    seen = {(row["ref"], row["cents"]) for row in statement}
    matched = [row for row in ledger if (row["ref"], row["cents"]) in seen]
    unmatched = [row for row in ledger if (row["ref"], row["cents"]) not in seen]
    return matched, unmatched
