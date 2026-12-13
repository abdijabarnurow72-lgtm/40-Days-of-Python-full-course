def simple_interest(principal: float, rate: float, years: int) -> float:
    """Return simple interest for a principal, annual rate and number of years."""
    return principal*rate*years
def find_email(name: str) -> str | None:
    """Return Amina's example email address, or None for other names."""
    if name=="Amina": return "amina@example.com"
    return None
