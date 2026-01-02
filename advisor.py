from google import genai
import os

class FinancialAdvisor:
    
    def __init__(self, api_key):
        """
        Initialize the AI model with your API key.
        """
        if not api_key:
            raise ValueError("API Key is required.")
            
        self.client = genai.Client(api_key=api_key)

    def generate_advice(self, stats):
        """
        Sends your financial stats to the AI and gets a text response.
        Input: stats (dictionary) containing totals, airtime, top spender, etc.
        """
        # We construct a detailed prompt using the data calculated in main.py
        prompt = f"""
        Act as a professional financial advisor for a student in Nigeria.
        Analyze the following annual transaction summary (in Naira):

        - Total Income: NGN {stats['total_in']:,.2f}
        - Total Expenses: NGN {stats['total_out']:,.2f}
        - Net Balance: NGN {stats['balance']:,.2f}
        
        - Spending Breakdown:
          - Airtime: NGN {stats['airtime']:,.2f}
          - Data/Bundles: NGN {stats['data']:,.2f}
          - Betting: NGN {stats['betting']:,.2f}
        
        - Top Income Source: {stats['top_income_source']} (Amount: NGN {stats['top_income_amount']:,.2f})
        - Top Expense Destination: {stats['top_expense_dest']} (Amount: NGN {stats['top_expense_amount']:,.2f})

        Based on this data, provide a structured report with:
        1. A financial health score (1-10) with a brief explanation.
        2. Three specific, actionable steps to save more money based on the expense data.
        3. A specific strategy to reduce digital spending (Airtime/Data) if it is high.
        4. A closing piece of advice.

        Format the output clearly using bullet points. 
        Do not use emojis. Keep the tone professional and direct.
        """

        try:
            response = self.client.models.generate_content(
                model='gemini-1.5-flash',
                contents=prompt
            )
            return response.text
        except Exception as e:
            return f"Error generating advice: {str(e)}"