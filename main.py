from datetime import date, timedelta
def since_wc(data: date) -> str:
    res = data - date(2026, 7, 19)
    if res >= timedelta(days=365):
        years = res.days // 365
        rem_days = res.days % 365
        months = rem_days // 30
        days = rem_days % 30
        return f"It has been {years} years, {months} months and {days} days since World Cup 2026 final"
    else:
        months = res.days // 30
        days = res.days % 30
        return f"It has been {months} months and {days} days since World Cup 2026 final"


if __name__ == "__main__":
    data = date.today()
    print(since_wc(data))