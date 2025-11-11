import yfinance as yf
import pandas as pd


def roe_func(ticker):
    company = yf.Ticker(ticker)
    try:
        roe = company.info['returnOnEquity']
    except Exception as e:
        print(f"ROE data not available (Error: {e})")
        return None
    return roe

def annual_rev_growth_func(ticker):
    company = yf.Ticker(ticker)
    try:    
        financials = company.financials
        current_rev = financials.loc['Total Revenue'].iloc[0]
        previous_rev = financials.loc['Total Revenue'].iloc[1]
        annual_rev_growth = (current_rev - previous_rev) / previous_rev
    except Exception as e:
        print(f"Could not calculate Annual Revenue Growth (Error: {e})")
        return None
    return annual_rev_growth

def annual_earnings_growth_func(ticker):
    company = yf.Ticker(ticker)
    try:
        financials = company.financials
        current_earnings = financials.loc['Net Income'].iloc[0]
        previous_earnings = financials.loc['Net Income'].iloc[1]
        annual_earnings_growth = (current_earnings - previous_earnings) / previous_earnings
    except Exception as e:
        print(f"Could not calculate Annual Earnings Growth (Error: {e})")
        return None
    return annual_earnings_growth

def current_ratio_func(ticker):
    company = yf.Ticker(ticker)
    try:
        balance_sheet = company.balance_sheet
        current_assets = balance_sheet.loc['Current Assets'].iloc[0]
        current_liabilities = balance_sheet.loc['Current Liabilities'].iloc[0]
        current_ratio = current_assets / current_liabilities
    except Exception as e:
        print(f"Could not calculate Current Ratio (Error: {e})")
        return None
    return current_ratio

def quick_ratio_func(ticker):
    company = yf.Ticker(ticker)
    try:
        balance_sheet = company.balance_sheet
        cash = balance_sheet.loc['Cash And Cash Equivalents'].iloc[0]
        short_term_investments = balance_sheet.loc['Other Short Term Investments'].iloc[0]
        accounts_receivable = balance_sheet.loc['Receivables'].iloc[0]
        current_liabilities = balance_sheet.loc['Current Liabilities'].iloc[0]
        quick_assets = cash + short_term_investments + accounts_receivable
        quick_ratio = quick_assets / current_liabilities
    except Exception as e:
        print(f"Could not calculate Quick Ratio (Error: {e})")
        return None
    return quick_ratio

def debt_equity_ratio_func(ticker):
    company = yf.Ticker(ticker)
    try:
        balance_sheet = company.balance_sheet
        total_debt = balance_sheet.loc['Total Debt'].iloc[0]
        total_equity = balance_sheet.loc['Stockholders Equity'].iloc[0]
        debt_equity_ratio = total_debt / total_equity
    except Exception as e:
        print(f"Could not calculate Debt-to-Equity Ratio (Error: {e})")
        return None
    return debt_equity_ratio

def debt_asset_ratio_func(ticker):
    company = yf.Ticker(ticker)
    try:
        balance_sheet = company.balance_sheet
        total_debt = balance_sheet.loc['Total Debt'].iloc[0]
        total_assets = balance_sheet.loc['Total Assets'].iloc[0]
        debt_asset_ratio = total_debt / total_assets
    except Exception as e:
        print(f"Could not calculate Debt-to-Asset Ratio (Error: {e})")
        return None
    return debt_asset_ratio

def operating_efficiency_ratio_func(ticker):
    company = yf.Ticker(ticker)
    try:
        financials = company.financials
        operating_income = financials.loc['Operating Income'].iloc[0]
        total_rev = financials.loc['Total Revenue'].iloc[0]
        operating_efficiency_ratio = operating_income / total_rev
    except Exception as e:
        print(f"Could not calculate Operating Efficiency Ratio (Error: {e})")
        return None
    return operating_efficiency_ratio


def main():

    #TODO: Implement robust balance sheet / financials category names in ratio calculation functions
    #company = yf.Ticker(ticker)
    #balance_sheet = company.balance_sheet
    #print(balance_sheet.index.tolist())

    ticker = "ba"
    check_company_existence = yf.Ticker(ticker)
    try:
        _ = check_company_existence.info['sector']
        print(roe_func(ticker))
        print(annual_rev_growth_func(ticker))
        print(annual_earnings_growth_func(ticker))
        print(current_ratio_func(ticker))
        print(quick_ratio_func(ticker))
        print(debt_equity_ratio_func(ticker))
        print(debt_asset_ratio_func(ticker))
        print(operating_efficiency_ratio_func(ticker))
    except Exception:
        print("Could not find data for company. Check ticker again")


if __name__ == "__main__":
    # Profitability: ROE, rev growth, earnings growth
    # Liquidity: Current Ratio, Quick Ratio
    # Solvency: debt equity ratio, debt asset ratio
    # Operating Effiency: operating efficiency ratio
    main()
