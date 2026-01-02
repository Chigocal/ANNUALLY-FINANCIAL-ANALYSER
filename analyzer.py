import pandas as pd

class FinancialAnalyzer:


    
    def __init__(self, df):
        """
        Input: The clean DataFrame from TransactionLoader.
        """
        self.df = df

    def get_monthly_summary(self):
        """
        Groups transactions by month to see how much went IN vs OUT.
        """
        # Ensure we are working with the Date index for resampling
        temp_df = self.df.set_index('Date')
        
        # Resample by Month ('ME' means Month End) and sum the money
        # We perform the sum on numeric columns only to avoid errors
        monthly = temp_df.resample('ME')[['Credit', 'Debit']].sum()
        
        # Calculate Net Savings per month
        monthly['Net'] = monthly['Credit'] - monthly['Debit']
        return monthly

    def get_category_spend(self, keyword):
        """
        Calculates total spent on a specific keyword (e.g., 'Airtime').
        Returns the total amount as a positive number.
        """
        # Filter rows where the description contains the keyword (case insensitive)
        mask = self.df['Description'].str.contains(keyword, case=False, na=False)
        
        # Sum the 'Debit' column for those rows
        total_spent = self.df.loc[mask, 'Debit'].sum()
        return total_spent

    def get_top_partners(self, n=5):
        """
        Returns the top 5 people/sources who sent money (Credit)
        and the top 5 you sent money to (Debit).
        """
        # 1. Top Income Sources (Credits)
        credits = self.df[self.df['Credit'] > 0]
        top_in = credits.groupby('Description')['Credit'].sum().sort_values(ascending=False).head(n)

        # 2. Top Spending Destinations (Debits)
        debits = self.df[self.df['Debit'] > 0]
        top_out = debits.groupby('Description')['Debit'].sum().sort_values(ascending=False).head(n)

        return top_in, top_out
    
    
    def get_total_stats(self):
        """
        Returns a simple dictionary of the grand totals for the year.
        """
        return {
            "total_in": self.df['Credit'].sum(),
            "total_out": self.df['Debit'].sum(),
            "balance": self.df['Amount'].sum()
        }

    def _categorize(self, description):
        """Helper to categorize transactions based on description"""
        desc = description.lower()
        if 'airtime' in desc: return 'Airtime'
        if 'bundle' in desc or 'data' in desc: return 'Data'
        if 'bet' in desc or 'sporty' in desc or '1xbet' in desc: return 'Betting'
        if 'food' in desc or 'restaurant' in desc or 'eatery' in desc: return 'Food'
        if 'transfer' in desc or 'trsf' in desc: return 'Transfers' # Generic transfer
        if 'loan' in desc: return 'Loans'
        return 'Others'

    def get_spending_breakdown(self):
        """
        Categorizes all Debit transactions and returns the sum per category.
        """
        debits = self.df[self.df['Debit'] > 0].copy()
        debits['Category'] = debits['Description'].apply(self._categorize)
        return debits.groupby('Category')['Debit'].sum()
