import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

class FinancialVisualizer:
    def __init__(self):
        # Set professional style
        sns.set_theme(style="whitegrid")
        plt.rcParams['figure.figsize'] = (10, 6)
        plt.rcParams['font.size'] = 11

    def plot_summary_dashboard(self, totals, monthly_df, category_data, top_expenses):
        """
        Creates a comprehensive dashboard with 4 subplots.
        """
        fig = plt.figure(figsize=(15, 10))
        fig.suptitle('Annual Financial Analysis', fontsize=16, fontweight='bold')

        # 1. Income vs Expense Overview (Bar Chart)
        ax1 = fig.add_subplot(2, 2, 1)
        self._plot_totals(ax1, totals)

        # 2. Monthly Trend (Line Chart)
        ax2 = fig.add_subplot(2, 2, 2)
        self._plot_monthly_trend(ax2, monthly_df)

        # 3. Category Breakdown (Pie Chart)
        ax3 = fig.add_subplot(2, 2, 3)
        self._plot_categories(ax3, category_data)

        # 4. Top Spending Destinations (Horizontal Bar)
        ax4 = fig.add_subplot(2, 2, 4)
        self._plot_top_expenses(ax4, top_expenses)

        plt.tight_layout(rect=[0, 0.03, 1, 0.95])
        plt.show()

    def _plot_totals(self, ax, totals):
        labels = ['Total Income', 'Total Spent', 'Net Balance']
        values = [totals['total_in'], totals['total_out'], totals['balance']]
        colors = ['#2ecc71', '#e74c3c', '#3498db'] # Green, Red, Blue

        bars = ax.bar(labels, values, color=colors, edgecolor='black', alpha=0.8)
        ax.set_title('Financial Overview')
        ax.set_ylabel('Amount (NGN)')
        ax.grid(axis='y', linestyle='--', alpha=0.7)
        
        # Add labels on top of bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                    f'₦{height:,.0f}',
                    ha='center', va='bottom', fontsize=10, fontweight='bold')

    def _plot_monthly_trend(self, ax, monthly_df):
        # monthly_df has 'Credit', 'Debit', 'Net'
        # Convert index to simpler format if needed
        dates = monthly_df.index.strftime('%b')
        
        ax.plot(dates, monthly_df['Credit'], marker='o', label='Income', color='#2ecc71', linewidth=2)
        ax.plot(dates, monthly_df['Debit'], marker='o', label='Expense', color='#e74c3c', linewidth=2)
        
        ax.set_title('Monthly Cash Flow Trend')
        ax.set_ylabel('Amount (NGN)')
        ax.legend()
        ax.grid(True, linestyle='--', alpha=0.5)

    def _plot_categories(self, ax, category_data):
        # category_data is a Series or Dict
        if isinstance(category_data, dict):
            labels = list(category_data.keys())
            values = list(category_data.values())
        else:
            labels = category_data.index
            values = category_data.values

        # Filter out zero values and small slices for cleaner pie
        threshold = sum(values) * 0.02
        filtered_labels = [l for l, v in zip(labels, values) if v > threshold]
        filtered_values = [v for v in values if v > threshold]

        colors = sns.color_palette('pastel')[0:len(filtered_values)]
        
        wedges, texts, autotexts = ax.pie(filtered_values, labels=filtered_labels, autopct='%1.1f%%',
               startangle=140, colors=colors, pctdistance=0.85)
        
        # Draw circle for Donut chart
        centre_circle = plt.Circle((0,0),0.70,fc='white')
        ax.add_artist(centre_circle)
        
        ax.set_title('Spending Distribution')

    def _plot_top_expenses(self, ax, top_spending):
        # top_spending is a Series
        top_spending = top_spending.sort_values() # Sort for horizontal bar (smallest at bottom usually, but we want largest at top)
        
        y_pos = np.arange(len(top_spending))
        ax.barh(y_pos, top_spending.values, color='#9b59b6', alpha=0.8)
        ax.set_yticks(y_pos)
        ax.set_yticklabels(top_spending.index)
        ax.set_xlabel('Amount (NGN)')
        ax.set_title('Top Money Destinations')
