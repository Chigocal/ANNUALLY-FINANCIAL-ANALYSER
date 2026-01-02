# Annual Financial Analyzer

A professional Python tool to analyze and visualize personal financial data from OPay transaction exports. It includes interactive charts and an AI-powered financial advisor (powered by Google Gemini).

## Features
- **Data Cleaning**: Automatically processes and cleans raw Excel Transaction history.
- **Interactive Dashboard**:
  - Income vs Expenses Overview
  - Monthly Cash Flow Trends
  - Category Spending Breakdown (Airtime, Data, Betting, etc.)
  - Top Spending Destinations
- **AI Financial Advisor**: Generates personalized financial advice and health scores using Google's Gemini 1.5 Flash model.
- **Secure**: API keys are managed safely via environment variables.

## Installation
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file and add your Google Gemini API Key:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

## Usage
Run the main script:
```bash
python main.py
```
Follow the prompts to select your account type (Savings/Wallet).

## Structure
- `main.py`: Entry point.
- `analyzer.py`: Logic for calculating stats and categories.
- `visualizer.py`: Generates the matplotlib/seaborn charts.
- `advisor.py`: Connects to Google AI for advice.
- `data_loader.py`: Handles Excel file reading.
