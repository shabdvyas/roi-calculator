"""ROI Calculator — return on investment, annualised return and payback period."""
import sys


def roi(invested, returned, years):
    profit = returned - invested
    roi_pct = (profit / invested * 100) if invested else 0
    annual = ((returned / invested) ** (1 / years) - 1) * 100 if invested and years else 0
    payback = (invested / (profit / years)) if profit > 0 and years else None
    return profit, roi_pct, annual, payback


def demo():
    profit, pct, annual, payback = roi(100000, 160000, 2)
    print("=== ROI Calculator (demo) ===")
    print("Invested: Rs 1,00,000 | Returned: Rs 1,60,000 | Period: 2 years")
    print(f"Profit: Rs {profit:,.0f}")
    print(f"ROI: {pct:.1f}%")
    print(f"Annualised return: {annual:.1f}% per year")
    print(f"Payback period: {payback:.1f} years")


def main():
    if "--demo" in sys.argv:
        demo()
        return
    print("=== ROI Calculator ===")
    invested = float(input("Amount invested (Rs): "))
    returned = float(input("Total amount returned (Rs): "))
    years = float(input("Investment period (years): "))
    profit, pct, annual, payback = roi(invested, returned, years)
    print(f"\nProfit: Rs {profit:,.2f}")
    print(f"ROI: {pct:.2f}%")
    print(f"Annualised return: {annual:.2f}% per year")
    if payback:
        print(f"Payback period: {payback:.2f} years")
    else:
        print("No payback — the investment lost money.")


if __name__ == "__main__":
    main()
