from data_loader import TransactionLoader
from analyzer import FinancialAnalyzer
from advisor import FinancialAdvisor

import os
from dotenv import load_dotenv
from visualizer import FinancialVisualizer

# Load environment variables
load_dotenv()

# --- CONFIGURATION ---
FILE_NAME = "caleb.xlsx"
# Fixed typo below: /n -> \n
print("Please ensure your Excel file is in the folder.")
# Removed interactive input for stability during testing, or keep it but fixed. 
# Let's keep it interactive but safe.
# SHEET_NAME will be determined dynamically or defaulted.

# PASTE YOUR GOOGLE GEMINI API KEY INSIDE THE QUOTES BELOW
API_KEY = os.getenv("GEMINI_API_KEY") 

def main():
    print("--- STARTING PROFESSIONAL FINANCE ANALYSIS ---")
    
    sheet_type = input("Enter account type (S for Savings, W for Wallet): ").strip().upper()
    if sheet_type == 'S':
        sheet_name = "Savings Account Transactions"
    else:
        sheet_name = "Wallet Account Transactions"

    # 1. LOAD DATA
    loader = TransactionLoader(FILE_NAME, sheet_name)
    try:
        loader.load_data()
        clean_df = loader.preprocess()
    except Exception as e:
        print(f"Error loading data: {e}")
        return

    # 2. ANALYZE DATA
    engine = FinancialAnalyzer(clean_df)
    
    # Calculate stats
    totals = engine.get_total_stats()
    monthly_stats = engine.get_monthly_summary()
    spending_breakdown = engine.get_spending_breakdown()
    top_in, top_out = engine.get_top_partners(n=5) # Get top 5 for visualizer

    # 3. VISUALIZE DATA (The "Professional" part)
    print("Generating Dashboard...")
    viz = FinancialVisualizer()
    viz.plot_summary_dashboard(totals, monthly_stats, spending_breakdown, top_out)

    # 4. PREPARE AI REPORT DATA
    # We extract specific values for the AI prompt
    airtime = spending_breakdown.get('Airtime', 0)
    data = spending_breakdown.get('Data', 0)
    betting = spending_breakdown.get('Betting', 0)
    
    stats_for_ai = {
        'total_in': totals['total_in'],
        'total_out': totals['total_out'],
        'balance': totals['balance'],
        'airtime': airtime,
        'data': data,
        'betting': betting,
        'top_income_source': top_in.index[0] if not top_in.empty else "None",
        'top_income_amount': top_in.values[0] if not top_in.empty else 0,
        'top_expense_dest': top_out.index[0] if not top_out.empty else "None",
        'top_expense_amount': top_out.values[0] if not top_out.empty else 0
    }

    # 5. PRINT TEXT SUMMARY
    print("\n--- ANNUAL SUMMARY ---")
    print(f"Total Income:     NGN {totals['total_in']:,.2f}")
    print(f"Total Spent:      NGN {totals['total_out']:,.2f}")
    print(f"Net Balance:      NGN {totals['balance']:,.2f}")

    # 6. GET AI ADVICE
    print("\n--- GENERATING AI ADVISOR REPORT ---")
    if not API_KEY or "YOUR_API_KEY" in API_KEY:
         print("AI features disabled. Add API Key to main.py to enable.")
    else:
        try:
            advisor = FinancialAdvisor(API_KEY)
            print("Consulting the AI model...")
            advice = advisor.generate_advice(stats_for_ai)
            print("\n" + "="*50)
            print("AI FINANCIAL ADVICE")
            print("="*50)
            print(advice)
        except Exception as e:
            print(f"AI Error: {e}")

    print("\nDone.")

if __name__ == "__main__":
    main()