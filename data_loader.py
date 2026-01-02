import pandas as pd

class TransactionLoader:



    def __init__(self, file_path, sheet_name):
        self.file_path = file_path
        self.sheet_name = sheet_name
        self.df = None

    def load_data(self):
        print(f"Loading {self.sheet_name}...")
        
    
        self.df = pd.read_excel(
            self.file_path, 
            sheet_name=self.sheet_name, 
            skiprows=6 
        )
        print("Initial Data Loaded.")
        print("Columns found:", self.df.columns.tolist())

    def preprocess(self):
        clean_df = self.df.copy()

        # --- 1. RENAME COLUMNS ---
        # We rename the complicated OPay names to simple ones so the rest of the code is easy.
        # We use 'Trans. Date' because it includes the TIME (Hour:Minute), which helps sorting.
        # 'Value Date' usually has no time, so we ignore it for the main analysis.
        clean_df.rename(columns={
            'Trans. Date': 'Date',
            'Debit(₦)': 'Debit',
            'Credit(₦)': 'Credit',
            'Transaction Reference': 'Ref'
        }, inplace=True)

        # --- 2. CLEAN MONEY COLUMNS ---
        for col_name in ['Debit', 'Credit']:
            # Force to string
            clean_df[col_name] = clean_df[col_name].astype(str)
            
            # Remove symbols (₦, commas, and the '--' empty marker)
            clean_df[col_name] = clean_df[col_name].str.replace('₦', '', regex=False)
            clean_df[col_name] = clean_df[col_name].str.replace(',', '', regex=False)
            clean_df[col_name] = clean_df[col_name].str.replace('--', '0', regex=False)
            
            # Convert to numbers
            clean_df[col_name] = pd.to_numeric(clean_df[col_name], errors='coerce').fillna(0)

        # --- 3. CALCULATE NET AMOUNT ---
        clean_df['Amount'] = clean_df['Credit'] - clean_df['Debit']

        # --- 4. CLEAN DATES ---
        # We use 'Date' (which was 'Trans. Date')
        clean_df['Date'] = pd.to_datetime(clean_df['Date'], errors='coerce')

        # Drop rows where the Date is missing (usually footer rows at the bottom of the file)
        clean_df = clean_df[clean_df['Date'].notna()]

        print("Data Cleaning Complete.")
        return clean_df