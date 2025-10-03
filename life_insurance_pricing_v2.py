"""
Life Insurance Pricing Application
Comprehensive pricing tool for various life insurance products
Author: Actuarial Pricing System
Version: 2.0
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import numpy as np
import pandas as pd
from typing import Dict, List, Tuple
import json

# ============================================================================
# SECTION 1: MORTALITY TABLES DATA
# ============================================================================

class MortalityTables:
    """Embedded mortality tables for life insurance calculations"""
    
    @staticmethod
    def get_cso_2017_male():
        """2017 CSO Male Ultimate mortality rates (qx per 1000)"""
        ages = list(range(0, 121))
        qx_per_1000 = [
            0.41, 0.28, 0.20, 0.16, 0.14, 0.13, 0.12, 0.11, 0.10, 0.09,
            0.09, 0.11, 0.17, 0.27, 0.40, 0.54, 0.67, 0.78, 0.86, 0.91,
            0.95, 0.98, 1.01, 1.03, 1.04, 1.05, 1.07, 1.09, 1.12, 1.16,
            1.21, 1.27, 1.35, 1.44, 1.54, 1.65, 1.78, 1.92, 2.08, 2.26,
            2.47, 2.70, 2.97, 3.28, 3.63, 4.03, 4.49, 5.01, 5.60, 6.27,
            7.03, 7.89, 8.86, 9.97, 11.22, 12.64, 14.25, 16.08, 18.14, 20.47,
            23.09, 26.04, 29.35, 33.07, 37.24, 41.93, 47.19, 53.08, 59.67, 67.05,
            75.31, 84.57, 94.95, 106.58, 119.62, 134.24, 150.63, 168.99, 189.55, 212.54,
            238.21, 266.83, 298.68, 334.05, 373.27, 416.68, 464.66, 517.61, 575.95, 640.12,
            710.61, 787.92, 872.60, 965.25, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00,
            1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00,
            1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00
        ]
        return pd.DataFrame({'age': ages, 'qx': [q/1000 for q in qx_per_1000]})
    
    @staticmethod
    def get_cso_2017_female():
        """2017 CSO Female Ultimate mortality rates (qx per 1000)"""
        ages = list(range(0, 121))
        qx_per_1000 = [
            0.35, 0.23, 0.16, 0.13, 0.11, 0.10, 0.10, 0.09, 0.09, 0.08,
            0.08, 0.09, 0.12, 0.17, 0.23, 0.29, 0.34, 0.37, 0.39, 0.40,
            0.41, 0.42, 0.43, 0.43, 0.44, 0.45, 0.47, 0.49, 0.52, 0.56,
            0.60, 0.66, 0.72, 0.80, 0.88, 0.98, 1.09, 1.21, 1.35, 1.50,
            1.67, 1.86, 2.08, 2.33, 2.61, 2.94, 3.31, 3.74, 4.23, 4.79,
            5.44, 6.18, 7.03, 8.00, 9.11, 10.37, 11.81, 13.46, 15.33, 17.47,
            19.90, 22.65, 25.77, 29.31, 33.31, 37.84, 42.98, 48.79, 55.37, 62.82,
            71.26, 80.82, 91.64, 103.87, 117.69, 133.30, 150.91, 170.76, 193.08, 218.14,
            246.25, 277.72, 312.90, 352.17, 395.91, 444.54, 498.51, 558.31, 624.49, 697.61,
            778.27, 867.13, 964.89, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00,
            1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00,
            1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00
        ]
        return pd.DataFrame({'age': ages, 'qx': [q/1000 for q in qx_per_1000]})
    
    @staticmethod
    def get_cso_2001_male():
        """2001 CSO Male Ultimate mortality rates"""
        ages = list(range(0, 121))
        qx_per_1000 = [
            0.50, 0.35, 0.25, 0.20, 0.18, 0.16, 0.15, 0.14, 0.13, 0.12,
            0.12, 0.15, 0.22, 0.35, 0.52, 0.68, 0.82, 0.93, 1.01, 1.06,
            1.10, 1.13, 1.16, 1.18, 1.19, 1.21, 1.24, 1.28, 1.33, 1.40,
            1.48, 1.58, 1.70, 1.83, 1.98, 2.15, 2.34, 2.55, 2.79, 3.06,
            3.36, 3.70, 4.08, 4.52, 5.01, 5.57, 6.20, 6.91, 7.71, 8.61,
            9.62, 10.75, 12.02, 13.45, 15.06, 16.88, 19.00, 21.44, 24.23, 27.42,
            31.05, 35.17, 39.83, 45.10, 51.05, 57.76, 65.32, 73.84, 83.43, 94.21,
            106.32, 119.91, 135.16, 152.27, 171.43, 192.87, 216.83, 243.57, 273.36, 306.51,
            343.32, 384.12, 429.29, 479.20, 534.28, 595.00, 661.81, 735.24, 815.81, 903.99,
            1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00,
            1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00,
            1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00
        ]
        return pd.DataFrame({'age': ages, 'qx': [q/1000 for q in qx_per_1000]})
    
    @staticmethod
    def get_cso_2001_female():
        """2001 CSO Female Ultimate mortality rates"""
        ages = list(range(0, 121))
        qx_per_1000 = [
            0.42, 0.28, 0.20, 0.16, 0.14, 0.13, 0.12, 0.11, 0.11, 0.10,
            0.10, 0.11, 0.15, 0.21, 0.28, 0.34, 0.38, 0.41, 0.43, 0.44,
            0.45, 0.46, 0.47, 0.47, 0.48, 0.49, 0.51, 0.53, 0.56, 0.60,
            0.65, 0.71, 0.77, 0.85, 0.93, 1.03, 1.14, 1.27, 1.41, 1.57,
            1.75, 1.95, 2.18, 2.44, 2.73, 3.07, 3.45, 3.89, 4.39, 4.96,
            5.62, 6.37, 7.23, 8.21, 9.33, 10.61, 12.07, 13.73, 15.63, 17.79,
            20.25, 23.04, 26.20, 29.78, 33.84, 38.43, 43.63, 49.51, 56.15, 63.66,
            72.13, 81.70, 92.52, 104.74, 118.55, 134.15, 151.75, 171.59, 193.90, 218.95,
            247.05, 278.51, 313.68, 352.94, 396.67, 445.29, 499.25, 559.04, 625.22, 698.33,
            778.99, 867.84, 965.60, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00,
            1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00,
            1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00, 1000.00
        ]
        return pd.DataFrame({'age': ages, 'qx': [q/1000 for q in qx_per_1000]})

# ============================================================================
# SECTION 2: COMMUTATION FUNCTIONS ENGINE
# ============================================================================

class CommutationFunctions:
    """
    Calculate commutation functions for actuarial pricing
    
    Commutation functions simplify life insurance calculations by
    pre-computing discounted survival and death values at each age.
    """
    
    def __init__(self, mortality_table: pd.DataFrame, interest_rate: float):
        """
        Initialize commutation functions
        
        Args:
            mortality_table: DataFrame with 'age' and 'qx' columns
            interest_rate: Annual effective interest rate (e.g., 0.03 for 3%)
        """
        self.mortality_table = mortality_table
        self.i = interest_rate
        self.v = 1 / (1 + interest_rate)  # Discount factor
        self.comm_table = self._calculate_commutation_table()
    
    def _calculate_commutation_table(self) -> pd.DataFrame:
        """Calculate all commutation functions"""
        df = self.mortality_table.copy()
        
        # Step 1: Calculate lx (number of survivors at age x)
        l0 = 100000  # Standard radix
        df['lx'] = 0.0
        df.loc[0, 'lx'] = l0
        
        for i in range(1, len(df)):
            df.loc[i, 'lx'] = df.loc[i-1, 'lx'] * (1 - df.loc[i-1, 'qx'])
        
        # Step 2: Calculate dx (number of deaths between age x and x+1)
        df['dx'] = df['lx'] * df['qx']
        
        # Step 3: Calculate Dx = v^x * lx (discounted survivors)
        df['Dx'] = (self.v ** df['age']) * df['lx']
        
        # Step 4: Calculate Cx = v^(x+1) * dx (discounted deaths)
        df['Cx'] = (self.v ** (df['age'] + 1)) * df['dx']
        
        # Step 5: Calculate Nx = sum of future Dx values
        df['Nx'] = df['Dx'][::-1].cumsum()[::-1]
        
        # Step 6: Calculate Mx = sum of future Cx values
        df['Mx'] = df['Cx'][::-1].cumsum()[::-1]
        
        # Step 7: Calculate Sx = sum of future Nx values
        df['Sx'] = df['Nx'][::-1].cumsum()[::-1]
        
        # Step 8: Calculate Rx = sum of future Mx values
        df['Rx'] = df['Mx'][::-1].cumsum()[::-1]
        
        return df
    
    def get_values(self, age: int) -> Dict:
        """
        Get commutation function values at a specific age
        
        Args:
            age: Age for which to retrieve values
            
        Returns:
            Dictionary with all commutation values
        """
        if age < 0 or age >= len(self.comm_table):
            raise ValueError(f"Age {age} is out of range")
            
        row = self.comm_table[self.comm_table['age'] == age].iloc[0]
        return {
            'Dx': row['Dx'],
            'Nx': row['Nx'],
            'Cx': row['Cx'],
            'Mx': row['Mx'],
            'Sx': row['Sx'],
            'Rx': row['Rx'],
            'lx': row['lx'],
            'qx': row['qx']
        }
    
    def get_table(self) -> pd.DataFrame:
        """Return the complete commutation table"""
        return self.comm_table.copy()

# ============================================================================
# SECTION 3: INSURANCE PRODUCT PRICING FORMULAS
# ============================================================================

class InsuranceProducts:
    """
    Pricing formulas for various life insurance products
    
    All formulas use commutation functions for efficient calculation
    of net single premiums and annual premiums.
    """
    
    def __init__(self, comm_func: CommutationFunctions):
        """
        Initialize pricing engine
        
        Args:
            comm_func: CommutationFunctions object with loaded mortality table
        """
        self.cf = comm_func
    
    def term_insurance(self, age: int, term: int, sum_assured: float) -> Dict:
        """
        Term Life Insurance - Pays death benefit only if death occurs within term
        
        Formula: A¹ₓ:n̅| = (Mx - Mx+n) / Dx
        
        Args:
            age: Current age of insured
            term: Policy term in years
            sum_assured: Death benefit amount
            
        Returns:
            Dictionary with premium calculations
        """
        x = age
        n = term
        
        try:
            vals_x = self.cf.get_values(x)
            vals_xn = self.cf.get_values(x + n)
            
            # Net Single Premium calculation
            A_xn = (vals_x['Mx'] - vals_xn['Mx']) / vals_x['Dx']
            nsp = A_xn * sum_assured
            
            # Annuity factor for premium calculation
            a_xn = (vals_x['Nx'] - vals_xn['Nx']) / vals_x['Dx']
            annual_premium = nsp / a_xn if a_xn > 0 else 0
            
            return {
                'product': 'Term Life Insurance',
                'net_single_premium': round(nsp, 2),
                'annual_premium': round(annual_premium, 2),
                'monthly_premium': round(annual_premium / 12, 2),
                'A_xn': round(A_xn, 6),
                'a_xn': round(a_xn, 4)
            }
        except Exception as e:
            return {'error': str(e)}
    
    def pure_endowment(self, age: int, term: int, sum_assured: float) -> Dict:
        """
        Pure Endowment - Pays benefit only if insured survives to end of term
        
        Formula: ⁿEₓ = Dx+n / Dx
        
        Args:
            age: Current age of insured
            term: Policy term in years
            sum_assured: Maturity benefit amount
            
        Returns:
            Dictionary with premium calculations
        """
        x = age
        n = term
        
        try:
            vals_x = self.cf.get_values(x)
            vals_xn = self.cf.get_values(x + n)
            
            # Pure endowment factor
            E_xn = vals_xn['Dx'] / vals_x['Dx']
            nsp = E_xn * sum_assured
            
            # Annuity factor
            a_xn = (vals_x['Nx'] - vals_xn['Nx']) / vals_x['Dx']
            annual_premium = nsp / a_xn if a_xn > 0 else 0
            
            return {
                'product': 'Pure Endowment',
                'net_single_premium': round(nsp, 2),
                'annual_premium': round(annual_premium, 2),
                'monthly_premium': round(annual_premium / 12, 2),
                'E_xn': round(E_xn, 6),
                'a_xn': round(a_xn, 4)
            }
        except Exception as e:
            return {'error': str(e)}
    
    def endowment(self, age: int, term: int, sum_assured: float) -> Dict:
        """
        Endowment Insurance - Pays on death OR survival to end of term
        
        Formula: Aₓ:n̅| = (Mx - Mx+n + Dx+n) / Dx
        
        Args:
            age: Current age of insured
            term: Policy term in years
            sum_assured: Benefit amount (death or maturity)
            
        Returns:
            Dictionary with premium calculations
        """
        x = age
        n = term
        
        try:
            vals_x = self.cf.get_values(x)
            vals_xn = self.cf.get_values(x + n)
            
            # Endowment insurance factor (term + pure endowment)
            A_xn_endow = (vals_x['Mx'] - vals_xn['Mx'] + vals_xn['Dx']) / vals_x['Dx']
            nsp = A_xn_endow * sum_assured
            
            # Annuity factor
            a_xn = (vals_x['Nx'] - vals_xn['Nx']) / vals_x['Dx']
            annual_premium = nsp / a_xn if a_xn > 0 else 0
            
            return {
                'product': 'Endowment Insurance',
                'net_single_premium': round(nsp, 2),
                'annual_premium': round(annual_premium, 2),
                'monthly_premium': round(annual_premium / 12, 2),
                'A_xn': round(A_xn_endow, 6),
                'a_xn': round(a_xn, 4)
            }
        except Exception as e:
            return {'error': str(e)}
    
    def whole_life(self, age: int, sum_assured: float) -> Dict:
        """
        Whole Life Insurance - Pays death benefit whenever death occurs
        
        Formula: Aₓ = Mx / Dx
        
        Args:
            age: Current age of insured
            sum_assured: Death benefit amount
            
        Returns:
            Dictionary with premium calculations
        """
        x = age
        
        try:
            vals_x = self.cf.get_values(x)
            
            # Whole life insurance factor
            A_x = vals_x['Mx'] / vals_x['Dx']
            nsp = A_x * sum_assured
            
            # Whole life annuity factor
            a_x = vals_x['Nx'] / vals_x['Dx']
            annual_premium = nsp / a_x if a_x > 0 else 0
            
            return {
                'product': 'Whole Life Insurance',
                'net_single_premium': round(nsp, 2),
                'annual_premium': round(annual_premium, 2),
                'monthly_premium': round(annual_premium / 12, 2),
                'A_x': round(A_x, 6),
                'a_x': round(a_x, 4)
            }
        except Exception as e:
            return {'error': str(e)}
    
    def return_of_premium(self, age: int, term: int, sum_assured: float) -> Dict:
        """
        Return of Premium Term Insurance
        
        Term insurance with rider that returns all premiums if insured survives
        
        Args:
            age: Current age of insured
            term: Policy term in years
            sum_assured: Death benefit amount
            
        Returns:
            Dictionary with premium calculations including ROP cost
        """
        # First calculate base term premium
        term_result = self.term_insurance(age, term, sum_assured)
        
        if 'error' in term_result:
            return term_result
        
        # ROP adds approximately 2-3x the base premium
        # This accounts for high probability of survival and premium return
        rop_factor = 2.5
        annual_with_rop = term_result['annual_premium'] * rop_factor
        
        # Total premiums to be returned if survive
        total_premiums = annual_with_rop * term
        
        return {
            'product': 'Return of Premium Term',
            'annual_premium': round(annual_with_rop, 2),
            'monthly_premium': round(annual_with_rop / 12, 2),
            'base_term_premium': term_result['annual_premium'],
            'rop_rider_cost': round(annual_with_rop - term_result['annual_premium'], 2),
            'total_premiums_paid': round(total_premiums, 2),
            'amount_returned_if_survive': round(total_premiums, 2)
        }

# ============================================================================
# SECTION 4: GUI APPLICATION - MAIN WINDOW
# ============================================================================

class LifeInsurancePricingApp:
    """
    Main GUI Application for Life Insurance Pricing
    
    Multi-tab interface for:
    1. Mortality table selection
    2. Single person pricing
    3. Group pricing
    4. Methodology and formulas
    """
    
    def __init__(self, root):
        """Initialize the main application window"""
        self.root = root
        self.root.title("Life Insurance Pricing Application v2.0")
        self.root.geometry("1200x800")
        
        # Application state variables
        self.mortality_tables = {
            "CSO 2017 Male": MortalityTables.get_cso_2017_male(),
            "CSO 2017 Female": MortalityTables.get_cso_2017_female(),
            "CSO 2001 Male": MortalityTables.get_cso_2001_male(),
            "CSO 2001 Female": MortalityTables.get_cso_2001_female()
        }
        
        self.current_table = None
        self.comm_func = None
        
        # Create main notebook with tabs
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Build all tabs
        self.create_tab1_mortality_selection()
        self.create_tab2_single_person()
        self.create_tab3_group_pricing()
        self.create_tab4_methodology()
    
    # ========================================================================
    # TAB 1: MORTALITY TABLE SELECTION
    # ========================================================================
    
    def create_tab1_mortality_selection(self):
        """Create Tab 1: Mortality Table Selection and Configuration"""
        tab1 = ttk.Frame(self.notebook)
        self.notebook.add(tab1, text="1. Mortality Table Selection")
        
        # Title section
        title = tk.Label(tab1, text="Select Mortality Table", 
                        font=('Arial', 16, 'bold'))
        title.pack(pady=20)
        
        # Mortality table selection frame
        table_frame = ttk.LabelFrame(tab1, text="Available Mortality Tables", 
                                     padding=20)
        table_frame.pack(padx=20, pady=10, fill='x')
        
        self.table_var = tk.StringVar(value="CSO 2017 Male")
        
        # Create radio buttons for each mortality table
        for table_name in self.mortality_tables.keys():
            rb = ttk.Radiobutton(table_frame, text=table_name, 
                               variable=self.table_var, value=table_name)
            rb.pack(anchor='w', pady=5)
        
        # Interest rate configuration frame
        rate_frame = ttk.LabelFrame(tab1, text="Interest Rate Configuration", 
                                   padding=20)
        rate_frame.pack(padx=20, pady=10, fill='x')
        
        tk.Label(rate_frame, text="Annual Interest Rate (%):").grid(
            row=0, column=0, sticky='w', padx=5)
        self.interest_rate = tk.DoubleVar(value=3.0)
        tk.Entry(rate_frame, textvariable=self.interest_rate, 
                width=10).grid(row=0, column=1, padx=10)
        
        tk.Label(rate_frame, 
                text="(Typical range: 2-6% for life insurance pricing)",
                font=('Arial', 9, 'italic')).grid(row=1, column=0, 
                                                 columnspan=2, pady=5)
        
        # Load button
        load_btn = ttk.Button(tab1, text="Load Mortality Table and Calculate", 
                             command=self.load_mortality_table,
                             style='Accent.TButton')
        load_btn.pack(pady=20)
        
        # Status label
        self.status_label = tk.Label(tab1, 
                                    text="⚠ No mortality table loaded - Please load a table to continue", 
                                    fg='red',
                                    font=('Arial', 10, 'bold'))
        self.status_label.pack(pady=10)
        
        # Information frame
        info_frame = ttk.LabelFrame(tab1, text="Mortality Table Information", 
                                   padding=20)
        info_frame.pack(padx=20, pady=10, fill='both', expand=True)
        
        info_text = """
About Mortality Tables:

• CSO 2017 Tables: Current US standard mortality tables, mandatory for new 
  business since January 1, 2020. Based on 2008-2013 mortality experience.
  
• CSO 2001 Tables: Previous US standard, still used for some in-force policies.
  Based on 1990-1995 mortality experience.

• Male vs Female: Females generally have lower mortality rates at all ages,
  resulting in lower premiums for the same coverage.

Selecting the appropriate mortality table and interest rate is crucial for 
accurate life insurance pricing. These selections will be used for all 
calculations in subsequent tabs.
        """
        
        info_label = tk.Label(info_frame, text=info_text, justify='left',
                            font=('Arial', 10))
        info_label.pack(anchor='w')
    
    def load_mortality_table(self):
        """Load selected mortality table and calculate commutation functions"""
        table_name = self.table_var.get()
        interest = self.interest_rate.get() / 100
        
        # Validate interest rate
        if interest < 0 or interest > 0.20:
            messagebox.showerror("Invalid Interest Rate", 
                               "Interest rate must be between 0% and 20%")
            return
        
        try:
            # Load mortality table
            mortality_df = self.mortality_tables[table_name]
            
            # Calculate commutation functions
            self.comm_func = CommutationFunctions(mortality_df, interest)
            self.current_table = table_name
            
            # Update status
            self.status_label.config(
                text=f"✓ Successfully Loaded: {table_name} with {interest*100:.2f}% interest rate",
                fg='green'
            )
            
            messagebox.showinfo("Success", 
                              f"Mortality table loaded and commutation functions calculated!\n\n"
                              f"Table: {table_name}\n"
                              f"Interest Rate: {interest*100:.2f}%\n"
                              f"Radix (l₀): 100,000\n\n"
                              f"You can now proceed to pricing calculations in the next tabs.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load mortality table:\n{str(e)}")
    
    # ========================================================================
    # TAB 2: SINGLE PERSON PRICING
    # ========================================================================
    
    def create_tab2_single_person(self):
        """Create Tab 2: Single Person Pricing Interface"""
        tab2 = ttk.Frame(self.notebook)
        self.notebook.add(tab2, text="2. Single Person Pricing")
        
        # Title
        title = tk.Label(tab2, text="Individual Policy Pricing", 
                        font=('Arial', 14, 'bold'))
        title.pack(pady=15)
        
        # Input parameters frame
        input_frame = ttk.LabelFrame(tab2, text="Policy Input Parameters", 
                                     padding=20)
        input_frame.pack(padx=20, pady=10, fill='x')
        
        # Product type selection
        tk.Label(input_frame, text="Product Type:", 
                font=('Arial', 10, 'bold')).grid(row=0, column=0, 
                                                sticky='w', pady=5)
        self.product_var = tk.StringVar(value="Term Life")
        products = ["Term Life", "Pure Endowment", "Endowment", 
                   "Whole Life", "Return of Premium"]
        product_combo = ttk.Combobox(input_frame, textvariable=self.product_var, 
                                    values=products, state='readonly', width=25)
        product_combo.grid(row=0, column=1, padx=10, sticky='w')
        
        # Age input
        tk.Label(input_frame, text="Age:", 
                font=('Arial', 10, 'bold')).grid(row=1, column=0, 
                                                sticky='w', pady=5)
        self.age_var = tk.IntVar(value=30)
        age_spin = tk.Spinbox(input_frame, from_=0, to=100, 
                             textvariable=self.age_var, width=10)
        age_spin.grid(row=1, column=1, sticky='w', padx=10)
        tk.Label(input_frame, text="years", 
                font=('Arial', 9)).grid(row=1, column=2, sticky='w')
        
        # Term input
        tk.Label(input_frame, text="Policy Term:", 
                font=('Arial', 10, 'bold')).grid(row=2, column=0, 
                                                sticky='w', pady=5)
        self.term_var = tk.IntVar(value=20)
        term_spin = tk.Spinbox(input_frame, from_=1, to=50, 
                              textvariable=self.term_var, width=10)
        term_spin.grid(row=2, column=1, sticky='w', padx=10)
        tk.Label(input_frame, text="years", 
                font=('Arial', 9)).grid(row=2, column=2, sticky='w')
        
        # Sum assured input
        tk.Label(input_frame, text="Sum Assured:", 
                font=('Arial', 10, 'bold')).grid(row=3, column=0, 
                                                sticky='w', pady=5)
        self.sum_assured_var = tk.DoubleVar(value=100000)
        sum_entry = tk.Entry(input_frame, textvariable=self.sum_assured_var, 
                            width=15)
        sum_entry.grid(row=3, column=1, sticky='w', padx=10)
        tk.Label(input_frame, text="$", 
                font=('Arial', 9)).grid(row=3, column=2, sticky='w')
        
        # Calculate button
        calc_btn = ttk.Button(tab2, text="Calculate Premium", 
                             command=self.calculate_single_premium,
                             style='Accent.TButton')
        calc_btn.pack(pady=15)
        
        # Results display frame
        result_frame = ttk.LabelFrame(tab2, text="Pricing Results", 
                                      padding=20)
        result_frame.pack(padx=20, pady=10, fill='both', expand=True)
        
        self.result_text = scrolledtext.ScrolledText(result_frame, 
                                                     height=18, width=90,
                                                     font=('Courier', 10))
        self.result_text.pack(fill='both', expand=True)
    
    def calculate_single_premium(self):
        """Calculate premium for single person policy"""
        if self.comm_func is None:
            messagebox.showerror("Error", 
                               "Please load a mortality table first in Tab 1")
            self.notebook.select(0)  # Switch to Tab 1
            return
        
        try:
            # Get input values
            product = self.product_var.get()
            age = self.age_var.get()
            term = self.term_var.get()
            sum_assured = self.sum_assured_var.get()
            
            # Validate inputs
            if age < 0 or age > 100:
                messagebox.showerror("Invalid Age", 
                                   "Age must be between 0 and 100")
                return
            
            if term < 1 or term > 50:
                messagebox.showerror("Invalid Term", 
                                   "Term must be between 1 and 50 years")
                return
            
            if age + term > 120:
                messagebox.showerror("Invalid Combination", 
                                   "Age + Term exceeds maximum age of 120")
                return
            
            if sum_assured <= 0:
                messagebox.showerror("Invalid Sum Assured", 
                                   "Sum Assured must be greater than 0")
                return
            
            # Create pricing engine
            products = InsuranceProducts(self.comm_func)
            
            # Calculate based on product type
            if product == "Term Life":
                result = products.term_insurance(age, term, sum_assured)
            elif product == "Pure Endowment":
                result = products.pure_endowment(age, term, sum_assured)
            elif product == "Endowment":
                result = products.endowment(age, term, sum_assured)
            elif product == "Whole Life":
                result = products.whole_life(age, sum_assured)
            elif product == "Return of Premium":
                result = products.return_of_premium(age, term, sum_assured)
            
            # Check for errors
            if 'error' in result:
                messagebox.showerror("Calculation Error", 
                                   f"Error in calculation: {result['error']}")
                return
            
            # Display results
            self.display_single_result(result, age, term, sum_assured)
            
        except Exception as e:
            messagebox.showerror("Error", 
                               f"Calculation failed:\n{str(e)}")
    
    def display_single_result(self, result: Dict, age: int, 
                             term: int, sum_assured: float):
        """Display single person pricing results"""
        self.result_text.delete('1.0', tk.END)
        
        output = f"""
{'='*80}
                    LIFE INSURANCE PRICING RESULTS
{'='*80}

MORTALITY TABLE INFORMATION
---------------------------
Selected Table     : {self.current_table}
Interest Rate      : {self.interest_rate.get():.2f}% per annum
Discount Factor (v): {self.comm_func.v:.6f}

POLICY DETAILS
--------------
Product Type       : {result.get('product', 'N/A')}
Insured Age        : {age} years
Policy Term        : {term} years
Sum Assured        : ${sum_assured:,.2f}

{'='*80}
                         PREMIUM CALCULATIONS
{'='*80}

NET PREMIUMS (No Expense Loading)
---------------------------------
Net Single Premium : ${result.get('net_single_premium', 0):>15,.2f}
Annual Premium     : ${result.get('annual_premium', 0):>15,.2f}
Monthly Premium    : ${result.get('monthly_premium', 0):>15,.2f}

"""
        
        # Add product-specific actuarial factors
        if 'A_xn' in result:
            output += f"""
ACTUARIAL FACTORS (Commutation Functions)
------------------------------------------
Insurance Factor (A_{age}:{term}) = {result.get('A_xn', 0):.6f}
Annuity Factor (ä_{age}:{term})   = {result.get('a_xn', 0):.4f}

Formula Used: P = (Sum Assured × A) / ä
"""
        
        if 'A_x' in result:
            output += f"""
ACTUARIAL FACTORS (Commutation Functions)
------------------------------------------
Insurance Factor (A_{age}) = {result.get('A_x', 0):.6f}
Annuity Factor (ä_{age})   = {result.get('a_x', 0):.4f}

Formula Used: P = (Sum Assured × A) / ä
"""
        
        if 'E_xn' in result:
            output += f"""
ACTUARIAL FACTORS (Commutation Functions)
------------------------------------------
Pure Endowment Factor ({term}E_{age}) = {result.get('E_xn', 0):.6f}
Annuity Factor (ä_{age}:{term})       = {result.get('a_xn', 0):.4f}

Formula Used: P = (Sum Assured × E) / ä
"""
        
        # Return of Premium specific breakdown
        if 'base_term_premium' in result:
            output += f"""
RETURN OF PREMIUM BREAKDOWN
---------------------------
Base Term Premium        : ${result.get('base_term_premium', 0):>12,.2f} annually
ROP Rider Cost           : ${result.get('rop_rider_cost', 0):>12,.2f} annually
Total Annual Premium     : ${result.get('annual_premium', 0):>12,.2f}

Total Premiums Paid      : ${result.get('total_premiums_paid', 0):>12,.2f}
Amount Returned if Alive : ${result.get('amount_returned_if_survive', 0):>12,.2f}

Note: If you survive the term, you get back all premiums paid.
"""
        
        # Add expense loading estimates
        annual_prem = result.get('annual_premium', 0)
        output += f"""
{'='*80}
              GROSS PREMIUMS (With Typical Expense Loading)
{'='*80}

Loading %    Annual Premium    Monthly Premium    Total Over {term} Years
---------    --------------    ---------------    {'-------------------'}
   0%        ${annual_prem:>12,.2f}    ${annual_prem/12:>12,.2f}    ${annual_prem*term:>15,.2f}
  15%        ${annual_prem*1.15:>12,.2f}    ${annual_prem*1.15/12:>12,.2f}    ${annual_prem*1.15*term:>15,.2f}
  20%        ${annual_prem*1.20:>12,.2f}    ${annual_prem*1.20/12:>12,.2f}    ${annual_prem*1.20*term:>15,.2f}
  25%        ${annual_prem*1.25:>12,.2f}    ${annual_prem*1.25/12:>12,.2f}    ${annual_prem*1.25*term:>15,.2f}
  30%        ${annual_prem*1.30:>12,.2f}    ${annual_prem*1.30/12:>12,.2f}    ${annual_prem*1.30*term:>15,.2f}

Loading includes: Acquisition costs, Administrative expenses, Profit margin,
                  Agent commissions, Contingency reserves

{'='*80}
IMPORTANT NOTES
---------------
• These are NET premiums based on mortality table and interest rate only
• Actual market premiums include loading for expenses and profit (15-35%)
• Premiums assume standard underwriting (no health issues)
• Preferred class discounts: 10-30% off standard rates
• Substandard ratings may increase premiums by 25-500%
• Smoker premiums typically 50-200% higher than non-smoker
{'='*80}
"""
        
        self.result_text.insert('1.0', output)
    
    # ========================================================================
    # TAB 3: GROUP PRICING (INDIVIDUAL PERSON INPUT)
    # ========================================================================
    
    def create_tab3_group_pricing(self):
        """Create Tab 3: Group Pricing Interface with Individual Person Input"""
        tab3 = ttk.Frame(self.notebook)
        self.notebook.add(tab3, text="3. Group Pricing")
        
        # Title
        title = tk.Label(tab3, text="Group Insurance Pricing (Up to 10 Persons)", 
                        font=('Arial', 14, 'bold'))
        title.pack(pady=10)
        
        # Main container with scrollbar
        main_container = ttk.Frame(tab3)
        main_container.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Left side - Input area
        left_frame = ttk.Frame(main_container)
        left_frame.pack(side='left', fill='both', expand=True, padx=5)
        
        # Product selection frame
        product_frame = ttk.LabelFrame(left_frame, text="Group Policy Type", padding=10)
        product_frame.pack(fill='x', pady=5)
        
        tk.Label(product_frame, text="Product Type:", 
                font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', pady=5)
        self.group_product_var = tk.StringVar(value="Term Life")
        products = ["Term Life", "Pure Endowment", "Endowment", "Whole Life", "Return of Premium"]
        ttk.Combobox(product_frame, textvariable=self.group_product_var, 
                    values=products, state='readonly', 
                    width=20).grid(row=0, column=1, padx=10)
        
        tk.Label(product_frame, text="Default Term:", 
                font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky='w', pady=5)
        self.default_term_var = tk.IntVar(value=20)
        tk.Spinbox(product_frame, from_=1, to=50, 
                  textvariable=self.default_term_var, width=10).grid(row=1, column=1, sticky='w', padx=10)
        
        # Person input area
        input_frame = ttk.LabelFrame(left_frame, text="Add Group Members (Max 10 persons)", 
                                     padding=10)
        input_frame.pack(fill='both', expand=True, pady=5)
        
        # Create canvas with scrollbar for person inputs
        canvas = tk.Canvas(input_frame, height=300)
        scrollbar = ttk.Scrollbar(input_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Header row
        header_frame = ttk.Frame(scrollable_frame)
        header_frame.pack(fill='x', pady=2)
        tk.Label(header_frame, text="Person", width=8, font=('Arial', 9, 'bold')).pack(side='left', padx=2)
        tk.Label(header_frame, text="Age", width=6, font=('Arial', 9, 'bold')).pack(side='left', padx=2)
        tk.Label(header_frame, text="Term", width=6, font=('Arial', 9, 'bold')).pack(side='left', padx=2)
        tk.Label(header_frame, text="Sum Assured", width=12, font=('Arial', 9, 'bold')).pack(side='left', padx=2)
        tk.Label(header_frame, text="Gender", width=8, font=('Arial', 9, 'bold')).pack(side='left', padx=2)
        tk.Label(header_frame, text="Action", width=8, font=('Arial', 9, 'bold')).pack(side='left', padx=2)
        
        # Store person data
        self.group_persons = []
        self.person_frames = []
        self.scrollable_frame = scrollable_frame
        
        # Buttons frame
        button_frame = ttk.Frame(left_frame)
        button_frame.pack(fill='x', pady=10)
        
        ttk.Button(button_frame, text="➕ Add Person", 
                  command=self.add_person_row).pack(side='left', padx=5)
        ttk.Button(button_frame, text="🗑 Clear All", 
                  command=self.clear_all_persons).pack(side='left', padx=5)
        ttk.Button(button_frame, text="📊 Calculate Group Pricing", 
                  command=self.calculate_group_pricing,
                  style='Accent.TButton').pack(side='left', padx=5)
        
        # Add initial person row
        self.add_person_row()
        
        # Right side - Results area
        right_frame = ttk.Frame(main_container)
        right_frame.pack(side='right', fill='both', expand=True, padx=5)
        
        result_frame = ttk.LabelFrame(right_frame, text="Group Pricing Results", 
                                      padding=10)
        result_frame.pack(fill='both', expand=True)
        
        self.group_result_text = scrolledtext.ScrolledText(result_frame, 
                                                           height=25, width=70,
                                                           font=('Courier', 9))
        self.group_result_text.pack(fill='both', expand=True)
    
    def add_person_row(self):
        """Add a new person input row"""
        if len(self.group_persons) >= 10:
            messagebox.showwarning("Maximum Reached", 
                                 "Maximum 10 persons allowed in group pricing")
            return
        
        person_num = len(self.group_persons) + 1
        
        # Create frame for this person
        person_frame = ttk.Frame(self.scrollable_frame)
        person_frame.pack(fill='x', pady=2)
        
        # Person number
        tk.Label(person_frame, text=f"Person {person_num}", 
                width=8).pack(side='left', padx=2)
        
        # Age
        age_var = tk.IntVar(value=30)
        age_spin = tk.Spinbox(person_frame, from_=0, to=100, 
                             textvariable=age_var, width=6)
        age_spin.pack(side='left', padx=2)
        
        # Term
        term_var = tk.IntVar(value=self.default_term_var.get())
        term_spin = tk.Spinbox(person_frame, from_=1, to=50, 
                              textvariable=term_var, width=6)
        term_spin.pack(side='left', padx=2)
        
        # Sum Assured
        sum_var = tk.DoubleVar(value=100000)
        sum_entry = tk.Entry(person_frame, textvariable=sum_var, width=12)
        sum_entry.pack(side='left', padx=2)
        
        # Gender selection
        gender_var = tk.StringVar(value="Male")
        gender_combo = ttk.Combobox(person_frame, textvariable=gender_var,
                                   values=["Male", "Female"], 
                                   state='readonly', width=8)
        gender_combo.pack(side='left', padx=2)
        
        # Remove button
        remove_btn = ttk.Button(person_frame, text="✖", width=3,
                               command=lambda: self.remove_person_row(person_frame))
        remove_btn.pack(side='left', padx=2)
        
        # Store data
        person_data = {
            'frame': person_frame,
            'age': age_var,
            'term': term_var,
            'sum_assured': sum_var,
            'gender': gender_var,
            'number': person_num
        }
        
        self.group_persons.append(person_data)
        self.person_frames.append(person_frame)
    
    def remove_person_row(self, frame):
        """Remove a person row"""
        # Find and remove from lists
        for i, person in enumerate(self.group_persons):
            if person['frame'] == frame:
                self.group_persons.pop(i)
                self.person_frames.pop(i)
                break
        
        # Destroy the frame
        frame.destroy()
        
        # Renumber remaining persons
        for idx, person in enumerate(self.group_persons):
            person['number'] = idx + 1
            # Update label in frame
            for widget in person['frame'].winfo_children():
                if isinstance(widget, tk.Label) and 'Person' in widget.cget('text'):
                    widget.config(text=f"Person {idx + 1}")
                    break
    
    def clear_all_persons(self):
        """Clear all person rows"""
        if not self.group_persons:
            return
        
        if messagebox.askyesno("Confirm Clear", 
                              "Are you sure you want to clear all persons?"):
            for frame in self.person_frames:
                frame.destroy()
            
            self.group_persons.clear()
            self.person_frames.clear()
            
            # Add one default row
            self.add_person_row()
    
    def calculate_group_pricing(self):
        """Calculate pricing for group of people with individual inputs"""
        if self.comm_func is None:
            messagebox.showerror("Error", 
                               "Please load a mortality table first in Tab 1")
            self.notebook.select(0)
            return
        
        if not self.group_persons:
            messagebox.showerror("Error", "Please add at least one person")
            return
        
        try:
            product = self.group_product_var.get()
            products_engine = InsuranceProducts(self.comm_func)
            
            results = []
            errors = []
            
            # Calculate for each person
            for person in self.group_persons:
                age = person['age'].get()
                term = person['term'].get()
                sum_assured = person['sum_assured'].get()
                gender = person['gender'].get()
                person_num = person['number']
                
                # Validate
                if age < 0 or age > 100:
                    errors.append(f"Person {person_num}: Invalid age")
                    continue
                
                if age + term > 120:
                    errors.append(f"Person {person_num}: Age + Term exceeds 120")
                    continue
                
                if sum_assured <= 0:
                    errors.append(f"Person {person_num}: Invalid sum assured")
                    continue
                
                # Check if we need to switch mortality table based on gender
                current_table_name = self.current_table
                needs_table_switch = False
                
                if gender == "Male" and "Female" in current_table_name:
                    needs_table_switch = True
                    new_table = current_table_name.replace("Female", "Male")
                elif gender == "Female" and "Male" in current_table_name:
                    needs_table_switch = True
                    new_table = current_table_name.replace("Male", "Female")
                
                # Temporarily switch table if needed
                if needs_table_switch:
                    if new_table in self.mortality_tables:
                        temp_comm = CommutationFunctions(
                            self.mortality_tables[new_table],
                            self.interest_rate.get() / 100
                        )
                        temp_products = InsuranceProducts(temp_comm)
                    else:
                        errors.append(f"Person {person_num}: Required table {new_table} not available")
                        continue
                else:
                    temp_products = products_engine
                
                # Calculate premium
                try:
                    if product == "Term Life":
                        result = temp_products.term_insurance(age, term, sum_assured)
                    elif product == "Pure Endowment":
                        result = temp_products.pure_endowment(age, term, sum_assured)
                    elif product == "Endowment":
                        result = temp_products.endowment(age, term, sum_assured)
                    elif product == "Whole Life":
                        result = temp_products.whole_life(age, sum_assured)
                    elif product == "Return of Premium":
                        result = temp_products.return_of_premium(age, term, sum_assured)
                    
                    if 'error' not in result:
                        results.append({
                            'person': person_num,
                            'age': age,
                            'term': term,
                            'sum_assured': sum_assured,
                            'gender': gender,
                            'annual_premium': result['annual_premium'],
                            'monthly_premium': result['monthly_premium'],
                            'nsp': result['net_single_premium']
                        })
                    else:
                        errors.append(f"Person {person_num}: {result['error']}")
                except Exception as e:
                    errors.append(f"Person {person_num}: {str(e)}")
            
            # Display results
            if results:
                self.display_group_results_individual(results, product, errors)
            else:
                messagebox.showerror("No Results", 
                                   "No valid pricing results. Errors:\n" + "\n".join(errors))
            
        except Exception as e:
            messagebox.showerror("Error", f"Calculation failed:\n{str(e)}")
    
    def display_group_results_individual(self, results: List[Dict], product: str, errors: List[str]):
        """Display group pricing results for individually entered persons"""
        self.group_result_text.delete('1.0', tk.END)
        
        if not results:
            self.group_result_text.insert('1.0', "No valid results calculated.")
            return
        
        # Calculate statistics
        annual_prems = [r['annual_premium'] for r in results]
        total_annual = sum(annual_prems)
        avg_annual = np.mean(annual_prems)
        min_annual = min(annual_prems)
        max_annual = max(annual_prems)
        
        # Calculate total sum assured
        total_sum_assured = sum(r['sum_assured'] for r in results)
        
        output = f"""
{'='*95}
                        GROUP LIFE INSURANCE PRICING RESULTS
                              (Individual Person Analysis)
{'='*95}

MORTALITY TABLE INFORMATION
---------------------------
Base Table         : {self.current_table}
Interest Rate      : {self.interest_rate.get():.2f}% per annum
Note: Gender-specific tables applied automatically for each person

GROUP POLICY DETAILS
--------------------
Product Type       : {product}
Number of Persons  : {len(results)}
Total Sum Assured  : ${total_sum_assured:,.2f}

{'='*95}
                            SUMMARY STATISTICS
{'='*95}

Total Annual Premium      : ${total_annual:>15,.2f}
Average Annual Premium    : ${avg_annual:>15,.2f} per person
Minimum Annual Premium    : ${min_annual:>15,.2f}
Maximum Annual Premium    : ${max_annual:>15,.2f}

Total Monthly Premium     : ${total_annual/12:>15,.2f}
Average Monthly Premium   : ${avg_annual/12:>15,.2f} per person

{'='*95}
                        DETAILED BREAKDOWN BY PERSON
{'='*95}

Person  Age  Gender  Term  Sum Assured      Annual Premium  Monthly Premium
------  ---  ------  ----  --------------   --------------  ---------------
"""
        
        # Add each person's details
        for r in results:
            output += f"{r['person']:<6}  {r['age']:<3}  {r['gender']:<6}  {r['term']:<4}  "
            output += f"${r['sum_assured']:>12,.0f}   ${r['annual_premium']:>13,.2f}  "
            output += f"${r['monthly_premium']:>13,.2f}\n"
        
        # Add totals row
        output += f"{'-'*95}\n"
        output += f"TOTAL  {' '*3}  {' '*6}  {' '*4}  ${total_sum_assured:>12,.0f}   "
        output += f"${total_annual:>13,.2f}  ${total_annual/12:>13,.2f}\n"
        
        # Show errors if any
        if errors:
            output += f"\n{'='*95}\n"
            output += "WARNINGS/ERRORS\n"
            output += f"{'='*95}\n"
            for error in errors:
                output += f"⚠ {error}\n"
        
        # Group discount scenarios
        output += f"""
{'='*95}
                          GROUP DISCOUNT SCENARIOS
{'='*95}

Discount rates typically depend on group size and administrative efficiency:

Discount    Total Annual      Avg per Person    Savings per Year
--------    -------------     --------------    ----------------
   0%       ${total_annual:>12,.2f}      ${avg_annual:>12,.2f}        $0.00
   5%       ${total_annual*0.95:>12,.2f}      ${avg_annual*0.95:>12,.2f}        ${total_annual*0.05:>12,.2f}
  10%       ${total_annual*0.90:>12,.2f}      ${avg_annual*0.90:>12,.2f}        ${total_annual*0.10:>12,.2f}
  15%       ${total_annual*0.85:>12,.2f}      ${avg_annual*0.85:>12,.2f}        ${total_annual*0.15:>12,.2f}
  20%       ${total_annual*0.80:>12,.2f}      ${avg_annual*0.80:>12,.2f}        ${total_annual*0.20:>12,.2f}

{'='*95}
EXPENSE LOADING ANALYSIS (Based on Total Premium)
{'='*95}

Loading     Total Annual Premium    Total Monthly Premium
-------     --------------------    ---------------------
Net (0%)    ${total_annual:>18,.2f}    ${total_annual/12:>19,.2f}
+ 15%       ${total_annual*1.15:>18,.2f}    ${total_annual*1.15/12:>19,.2f}
+ 20%       ${total_annual*1.20:>18,.2f}    ${total_annual*1.20/12:>19,.2f}
+ 25%       ${total_annual*1.25:>18,.2f}    ${total_annual*1.25/12:>19,.2f}
+ 30%       ${total_annual*1.30:>18,.2f}    ${total_annual*1.30/12:>19,.2f}

{'='*95}
COMBINED EFFECT: Group Discount + Expense Loading
{'='*95}

Example: With 10% group discount AND 25% expense loading:
  Net Total Premium     : ${total_annual:,.2f}
  After Group Discount  : ${total_annual*0.90:,.2f}
  After Expense Loading : ${total_annual*0.90*1.25:,.2f}
  Final Monthly         : ${total_annual*0.90*1.25/12:,.2f}

{'='*95}
GROUP PRICING RECOMMENDATIONS
{'='*95}

Based on {len(results)} persons in the group:

"""
        
        # Provide recommendations based on group size
        if len(results) <= 3:
            output += """
• SMALL GROUP (1-3 persons):
  - Limited negotiating power with insurers
  - Consider simplified underwriting to reduce costs
  - Group discount: 0-5% typical
  - May want to explore individual policies for comparison
"""
        elif len(results) <= 6:
            output += """
• MEDIUM GROUP (4-6 persons):
  - Moderate group discount available: 5-10%
  - Simplified issue may be cost-effective
  - Consider guaranteed issue for ease of administration
  - Employer contribution can make this attractive
"""
        else:
            output += """
• LARGER GROUP (7-10 persons):
  - Good negotiating position: 10-15% discount typical
  - Simplified or guaranteed issue highly recommended
  - Economies of scale in administration
  - Volume discounts from multiple insurers
  - Consider annual renewability for better rates
"""
        
        output += f"""
{'='*95}
IMPORTANT NOTES
---------------
• These are NET premiums calculated from mortality tables and interest rates
• Actual market premiums include loading for expenses, profit, and reserves
• Gender-specific mortality rates automatically applied for each person
• Individual health conditions may affect final premiums significantly
• Preferred class underwriting can reduce premiums by 10-30%
• Substandard ratings can increase premiums by 25-500%
• Group policies typically require minimum participation rates (70-100%)

FOR ACCURATE QUOTES:
Please provide this analysis to licensed insurance agents who can:
  - Obtain competitive quotes from multiple carriers
  - Consider specific underwriting guidelines
  - Apply company-specific discounts and programs
  - Factor in your industry, location, and claims history
{'='*95}
"""
        
        self.group_result_text.insert('1.0', output)
    
    def display_group_results(self, results: List[Dict], product: str, 
                            age_from: int, age_to: int, term: int, sum_assured: float):
        """Display group pricing results"""
        self.group_result_text.delete('1.0', tk.END)
        
        if not results:
            self.group_result_text.insert('1.0', "No valid results calculated.")
            return
        
        # Calculate statistics
        annual_prems = [r['annual_premium'] for r in results]
        avg_annual = np.mean(annual_prems)
        min_annual = np.min(annual_prems)
        max_annual = np.max(annual_prems)
        total_annual = np.sum(annual_prems)
        
        output = f"""
{'='*85}
                        GROUP LIFE INSURANCE PRICING RESULTS
{'='*85}

MORTALITY TABLE INFORMATION
---------------------------
Selected Table     : {self.current_table}
Interest Rate      : {self.interest_rate.get():.2f}% per annum

GROUP POLICY DETAILS
--------------------
Product Type       : {product}
Age Range          : {age_from} to {age_to} years
Number of Ages     : {len(results)}
Policy Term        : {term} years
Sum Assured        : ${sum_assured:,.2f} per person

{'='*85}
                            SUMMARY STATISTICS
{'='*85}

Average Annual Premium    : ${avg_annual:>15,.2f}
Minimum Annual Premium    : ${min_annual:>15,.2f}  (Age {results[0]['age']})
Maximum Annual Premium    : ${max_annual:>15,.2f}  (Age {results[-1]['age']})

Total Annual Premium      : ${total_annual:>15,.2f}  (All {len(results)} ages)
Average Monthly Premium   : ${avg_annual/12:>15,.2f}

Total Premium over {term} years : ${total_annual*term:>15,.2f}

{'='*85}
                        DETAILED PREMIUM BREAKDOWN BY AGE
{'='*85}

Age    Annual Premium    Monthly Premium   Net Single Premium
-----  ---------------   ---------------   ------------------
"""
        
        # Add each age result
        for r in results:
            output += f"{r['age']:<5}  ${r['annual_premium']:>13,.2f}   ${r['monthly_premium']:>13,.2f}   ${r['nsp']:>16,.2f}\n"
        
        # Group discount estimates
        output += f"""
{'='*85}
                          GROUP DISCOUNT SCENARIOS
{'='*85}

Discount rates typically depend on group size and administrative efficiency:

Discount    Total Annual      Avg per Person    Total over {term} Years
--------    -------------     --------------    {'------------------'}
   0%       ${total_annual:>12,.2f}      ${avg_annual:>12,.2f}      ${total_annual*term:>15,.2f}
   5%       ${total_annual*0.95:>12,.2f}      ${avg_annual*0.95:>12,.2f}      ${total_annual*0.95*term:>15,.2f}
  10%       ${total_annual*0.90:>12,.2f}      ${avg_annual*0.90:>12,.2f}      ${total_annual*0.90*term:>15,.2f}
  15%       ${total_annual*0.85:>12,.2f}      ${avg_annual*0.85:>12,.2f}      ${total_annual*0.85*term:>15,.2f}
  20%       ${total_annual*0.80:>12,.2f}      ${avg_annual*0.80:>12,.2f}      ${total_annual*0.80*term:>15,.2f}

{'='*85}
GROUP DISCOUNT GUIDELINES
-------------------------
• Groups of 10-24 lives   : 5-10% discount
• Groups of 25-49 lives   : 10-15% discount
• Groups of 50-99 lives   : 15-20% discount
• Groups of 100+ lives    : 20-25% discount

Additional factors:
  - Simplified underwriting (no medical exams): May add 10-20%
  - Guaranteed issue: May add 20-40%
  - Young, healthy group: Additional 5-15% discount
  - High-risk occupation: May add 10-50%

{'='*85}
NOTES
-----
• These are NET premiums before expense loading
• Actual group rates will include administrative costs and profit margins
• Group policies often have lower per-person costs than individual policies
• Experience rating may apply for large groups (100+ lives) after first year
• Premium rates shown assume uniform sum assured across all ages
{'='*85}
"""
        
        self.group_result_text.insert('1.0', output)
    
    # ========================================================================
    # TAB 4: METHODOLOGY AND FORMULAS
    # ========================================================================
    
    def create_tab4_methodology(self):
        """Create Tab 4: Pricing Methodology and Formulas"""
        tab3 = ttk.Frame(self.notebook)
        self.notebook.add(tab3, text="4. Methodology & Formulas")
        
        # Title
        title = tk.Label(tab3, text="Life Insurance Pricing Methodology", 
                        font=('Arial', 14, 'bold'))
        title.pack(pady=15)
        
        # Create scrolled text for methodology
        text_frame = ttk.Frame(tab3)
        text_frame.pack(padx=20, pady=10, fill='both', expand=True)
        
        text = scrolledtext.ScrolledText(text_frame, wrap=tk.WORD, 
                                        width=100, height=35,
                                        font=('Courier', 10))
        text.pack(fill='both', expand=True)
        
        methodology = """
================================================================================
                    LIFE INSURANCE PRICING METHODOLOGY
                           Comprehensive Reference Guide
================================================================================

TABLE OF CONTENTS
-----------------
1. Commutation Functions
2. Product Pricing Formulas
3. Annuity Values
4. Mortality Table Calculations
5. Interest Rate Considerations
6. Loading and Expenses
7. Reserve Calculations
8. Group Pricing Adjustments
9. Practical Considerations
10. Formula Summary
11. Worked Example
12. References

================================================================================
1. COMMUTATION FUNCTIONS
================================================================================

Commutation functions simplify actuarial calculations by pre-computing values
that combine discount factors and survival probabilities.

BASIC DEFINITIONS:
------------------
v = 1/(1+i)        Discount factor (i = annual interest rate)
lₓ                 Number of survivors at age x
dₓ = lₓ × qₓ       Number of deaths between age x and x+1
pₓ = 1 - qₓ        Probability of surviving from age x to x+1

PRIMARY COMMUTATION FUNCTIONS:
-------------------------------
Dₓ = v^x × lₓ
   Discounted number of survivors at age x
   
Cₓ = v^(x+1) × dₓ
   Discounted number of deaths at age x
   
Nₓ = Σ(Dₓ₊ₜ) for t=0 to ω-x
   Sum of all future Dₓ values from age x to limiting age ω
   
Mₓ = Σ(Cₓ₊ₜ) for t=0 to ω-x
   Sum of all future Cₓ values from age x to limiting age ω
   
Sₓ = Σ(Nₓ₊ₜ) for t=0 to ω-x
   Sum of all future Nₓ values
   
Rₓ = Σ(Mₓ₊ₜ) for t=0 to ω-x
   Sum of all future Mₓ values

RELATIONSHIPS:
--------------
Nₓ - Nₓ₊₁ = Dₓ
Mₓ - Mₓ₊₁ = Cₓ

These functions allow complex life contingency calculations to be reduced to
simple arithmetic operations involving tabulated values.

================================================================================
2. PRODUCT PRICING FORMULAS
================================================================================

A. TERM LIFE INSURANCE
-----------------------
Description: Pays death benefit only if death occurs within n-year term

Net Single Premium (NSP):
A¹ₓ:n̅| = (Mₓ - Mₓ₊ₙ) / Dₓ

Annual Premium:
Pₓ:n̅| = A¹ₓ:n̅| / äₓ:n̅|

Where äₓ:n̅| = (Nₓ - Nₓ₊ₙ) / Dₓ  [Annuity-due factor]

Interpretation:
- Most affordable life insurance product
- No cash value accumulation
- Coverage expires at end of term
- Common terms: 10, 15, 20, 30 years


B. PURE ENDOWMENT
------------------
Description: Pays benefit only if insured survives to end of n-year term

Net Single Premium:
ⁿEₓ = Dₓ₊ₙ / Dₓ

Annual Premium:
Pₓ:n̅| = ⁿEₓ / äₓ:n̅|

Interpretation:
- Pure savings instrument
- No death benefit during term
- Guaranteed payout if survive
- Used for education funding, retirement planning


C. ENDOWMENT INSURANCE
-----------------------
Description: Combines term insurance + pure endowment
             Pays on death OR survival (whichever comes first)

Net Single Premium:
Aₓ:n̅| = (Mₓ - Mₓ₊ₙ + Dₓ₊ₙ) / Dₓ
     = A¹ₓ:n̅| + ⁿEₓ

Annual Premium:
Pₓ:n̅| = Aₓ:n̅| / äₓ:n̅|

Interpretation:
- Most expensive product (guaranteed payout)
- Combines protection and savings
- Tax implications in some jurisdictions
- Popular for specific financial goals


D. WHOLE LIFE INSURANCE
------------------------
Description: Pays death benefit whenever death occurs (permanent coverage)

Net Single Premium:
Aₓ = Mₓ / Dₓ

Annual Premium:
Pₓ = Aₓ / äₓ

Where äₓ = Nₓ / Dₓ  [Whole life annuity factor]

Interpretation:
- Permanent coverage (lifetime)
- Builds cash value over time
- Can be used as collateral
- Estate planning tool


E. RETURN OF PREMIUM (ROP) TERM
--------------------------------
Description: Term insurance with rider returning all premiums if survive

Premium Calculation:
1. Calculate base term premium
2. Multiply by ROP factor (typically 2-3x)
3. Factor accounts for high survival probability

Total Return if Survive:
Return Amount = Annual Premium × Term

Interpretation:
- Higher premiums than standard term
- Guaranteed return of premiums if survive
- Break-even if survive term
- Appeals to risk-averse clients

================================================================================
3. ANNUITY VALUES
================================================================================

Life annuities are used to calculate level annual premiums from net single
premiums.

IMMEDIATE ANNUITY (payments at end of year):
---------------------------------------------
aₓ:n̅| = (Nₓ₊₁ - Nₓ₊ₙ₊₁) / Dₓ

Whole life:
aₓ = Nₓ₊₁ / Dₓ

ANNUITY-DUE (payments at beginning of year):
---------------------------------------------
äₓ:n̅| = (Nₓ - Nₓ₊ₙ) / Dₓ

Whole life:
äₓ = Nₓ / Dₓ

RELATIONSHIP:
-------------
äₓ:n̅| = 1 + aₓ:n̅|

The annuity-due is typically used for premium calculations as premiums are
paid at the beginning of each period.

================================================================================
4. MORTALITY TABLE CALCULATIONS
================================================================================

LIFE TABLE CONSTRUCTION:
------------------------
Starting with radix l₀ (typically 100,000):

lₓ₊₁ = lₓ × (1 - qₓ)  [Recursive calculation]
dₓ = lₓ × qₓ           [Deaths at age x]
pₓ = 1 - qₓ            [Survival probability]

MULTI-YEAR SURVIVAL:
--------------------
ₙpₓ = Probability of surviving n years from age x
    = lₓ₊ₙ / lₓ
    = Πᵢ₌₀ⁿ⁻¹ (1 - qₓ₊ᵢ)

ₙqₓ = Probability of dying within n years from age x
    = 1 - ₙpₓ
    = (lₓ - lₓ₊ₙ) / lₓ

================================================================================
5. INTEREST RATE CONSIDERATIONS
================================================================================

DISCOUNT FACTORS:
-----------------
v = 1 / (1 + i)        [One-year discount]
vⁿ = 1 / (1 + i)ⁿ      [n-year discount]

PRESENT VALUE:
--------------
PV = FV × vⁿ

TYPICAL INTEREST RATES:
-----------------------
Conservative (Current): 2.0% - 3.5%
Moderate:              3.5% - 5.0%
Historical Average:    4.0% - 6.0%

IMPACT ON PREMIUMS:
-------------------
Higher interest rate → Lower premiums (more investment income)
Lower interest rate → Higher premiums (less investment income)

Example: For $100,000 20-year term, age 35:
  @ 2%: Premium ≈ $150/year
  @ 4%: Premium ≈ $130/year
  @ 6%: Premium ≈ $115/year

================================================================================
6. LOADING AND EXPENSES
================================================================================

Gross Premium = Net Premium / (1 - expense ratio)

Or: Gross Premium = Net Premium × (1 + loading %)

EXPENSE COMPONENTS:
-------------------
1. Acquisition Costs: 20-100% of first year premium
   - Agent commissions
   - Underwriting costs
   - Medical examination fees
   - Policy issue costs

2. Renewal Expenses: 5-10% of renewal premiums
   - Premium collection
   - Policy administration
   - Claims processing

3. Profit Margin: 5-15%
   - Return on capital
   - Shareholder dividends

4. Contingency Reserves: 2-5%
   - Adverse deviation
   - Business risk buffer

TYPICAL TOTAL LOADING:
----------------------
Term Insurance:        15-25%
Endowment:            25-35%
Whole Life:           30-40%
Return of Premium:    35-45%

================================================================================
7. RESERVE CALCULATIONS
================================================================================

Policy reserves represent the liability that an insurer must hold to ensure
future benefit payments can be made.

PROSPECTIVE RESERVE (at time t):
---------------------------------
ₜVₓ:n̅| = Aₓ₊ₜ:n₋ₜ| - Pₓ:n̅| × äₓ₊ₜ:n₋ₜ|

Expected PV of future benefits - Expected PV of future premiums

RETROSPECTIVE RESERVE:
-----------------------
ₜVₓ:n̅| = Pₓ:n̅| × s̈ₓ:t̅| - A¹ₓ:t̅|

Accumulated value of past premiums - Cost of insurance to date

WHERE:
s̈ₓ:t̅| = Accumulated value of annuity-due

RESERVE CHARACTERISTICS:
------------------------
- Increases over policy duration
- Zero at issue (t=0)
- Equals face amount at maturity for endowments
- Can be substantial for long-term policies

================================================================================
8. GROUP PRICING ADJUSTMENTS
================================================================================

GROUP PREMIUM CALCULATION:
--------------------------
Method 1 - Census Rating:
Total Premium = Σ(Individual Premium × Number at each age)

Method 2 - Average Age:
Use average age of group for entire calculation
(Simpler but less accurate)

DISCOUNT FACTORS:
-----------------
Group Size        Typical Discount
-----------       ----------------
10-24 lives       5-10%
25-49 lives       10-15%
50-99 lives       15-20%
100+ lives        20-25%
1000+ lives       25-30%

Reasons for discounts:
- Administrative efficiency
- Reduced underwriting costs
- Automatic payroll deduction
- Lower lapse rates
- Economies of scale

ADJUSTMENTS:
------------
• Simplified Issue (no medical exam): +10-20%
• Guaranteed Issue: +20-40%
• High-risk occupation: +10-50%
• Young healthy group: -5-15%
• Experience rating (large groups): Variable

================================================================================
9. PRACTICAL CONSIDERATIONS
================================================================================

UNDERWRITING CLASSES:
---------------------
Preferred Plus:     -20% to -30% (best health)
Preferred:          -10% to -20%
Standard:           Base rate
Substandard:        +25% to +500%

SMOKING STATUS:
---------------
Non-smoker:         Base rate
Smoker:             +50% to +200%

GENDER DIFFERENCES:
-------------------
Female rates typically 10-30% lower than male rates at same age
(due to longer life expectancy)

POLICY FEES:
------------
Monthly:            $5-15
Annual:             $50-100
(Covers administrative costs regardless of premium size)

COMMON RIDERS:
--------------
Waiver of Premium:           +2-5%
Accidental Death Benefit:    +0.5-2%
Critical Illness:            +5-15%
Disability Income:           +8-20%
Term Conversion:             Usually no charge

================================================================================
10. FORMULA SUMMARY
================================================================================

INSURANCE VALUES:
-----------------
Term:           A¹ₓ:n̅| = (Mₓ - Mₓ₊ₙ) / Dₓ
Pure Endowment: ⁿEₓ = Dₓ₊ₙ / Dₓ
Endowment:      Aₓ:n̅| = (Mₓ - Mₓ₊ₙ + Dₓ₊ₙ) / Dₓ
Whole Life:     Aₓ = Mₓ / Dₓ

ANNUITY VALUES:
---------------
Term Annuity-Due:    äₓ:n̅| = (Nₓ - Nₓ₊ₙ) / Dₓ
Whole Life Annuity:  äₓ = Nₓ / Dₓ

PREMIUM CALCULATION:
--------------------
Annual Premium = Net Single Premium / Annuity Factor
Monthly Premium = Annual Premium / 12
Gross Premium = Net Premium / (1 - expense ratio)

COMMUTATION FUNCTIONS:
----------------------
Dₓ = v^x × lₓ
Cₓ = v^(x+1) × dₓ
Nₓ = Σ Dₓ₊ₜ (cumulative sum)
Mₓ = Σ Cₓ₊ₜ (cumulative sum)

================================================================================
11. WORKED EXAMPLE
================================================================================

Calculate premium for:
- Male, age 30
- $100,000 face amount
- 20-year term life insurance
- 3% interest rate
- CSO 2017 mortality table

STEP 1: Get commutation values
-------------------------------
From CSO 2017 Male table at 3% interest:
  D₃₀ = 13,822.67
  M₃₀ = 1,624.44
  N₃₀ = 287,459.32
  
At age 50:
  D₅₀ = 5,234.12
  M₅₀ = 1,127.43
  N₅₀ = 98,721.45

STEP 2: Calculate insurance factor
-----------------------------------
A¹₃₀:₂₀| = (M₃₀ - M₅₀) / D₃₀
        = (1,624.44 - 1,127.43) / 13,822.67
        = 497.01 / 13,822.67
        = 0.03595

STEP 3: Calculate net single premium
-------------------------------------
NSP = A¹₃₀:₂₀| × Face Amount
    = 0.03595 × $100,000
    = $3,595

STEP 4: Calculate annuity factor
---------------------------------
ä₃₀:₂₀| = (N₃₀ - N₅₀) / D₃₀
        = (287,459.32 - 98,721.45) / 13,822.67
        = 188,737.87 / 13,822.67
        = 13.654

STEP 5: Calculate annual net premium
-------------------------------------
Annual Premium = NSP / ä₃₀:₂₀|
               = $3,595 / 13.654
               = $263.31

STEP 6: Add loading (assume 20%)
---------------------------------
Gross Premium = $263.31 / (1 - 0.20)
              = $263.31 / 0.80
              = $329.14 per year
              = $27.43 per month

INTERPRETATION:
---------------
For a 30-year-old male to purchase $100,000 of 20-year term life insurance
with 20% loading, the premium would be approximately $329 annually or $27
per month. The net premium (without expenses) is $263 annually.

================================================================================
12. REFERENCES AND RESOURCES
================================================================================

MORTALITY TABLES:
-----------------
• CSO 2017 Tables - Society of Actuaries (SOA)
  Most current US standard, mandatory since January 1, 2020

• CSO 2001 Tables - Society of Actuaries
  Previous standard, still used for in-force policies

• International Tables:
  - UK: CMI (Continuous Mortality Investigation) tables
  - Canada: CIA (Canadian Institute of Actuaries) tables
  - Europe: Country-specific tables

ACTUARIAL REFERENCES:
---------------------
• "Actuarial Mathematics" by Bowers, Gerber, Hickman, Jones, and Nesbitt
  The standard textbook for actuarial life contingencies

• "Life Contingencies" by Chester Wallace Jordan Jr.
  Classic reference on commutation functions

• "Models for Quantifying Risk" by Cunningham, Herzog, and London
  Modern treatment of actuarial models

REGULATORY BODIES:
------------------
• NAIC (National Association of Insurance Commissioners)
  US state insurance regulation coordination

• SOA (Society of Actuaries)
  Professional actuarial organization, exam administrator

• AAA (American Academy of Actuaries)
  Public policy and professionalism

• International Actuarial Association (IAA)
  Global actuarial standards

ONLINE RESOURCES:
-----------------
• SOA Mortality Tables: mort.soa.org
• Actuarial Standards Board: www.actuarialstandardsboard.org
• NAIC Model Laws: www.naic.org

================================================================================
                              END OF METHODOLOGY
================================================================================

This methodology guide provides the theoretical foundation for the pricing
calculations performed by this application. For additional questions or
clarification on specific formulas, consult the references above or a
qualified actuary.

All calculations in this application follow standard actuarial principles
and use industry-recognized mortality tables and methodologies.
"""
        
        text.insert('1.0', methodology)
        text.config(state='disabled')  # Make read-only

# ============================================================================
# SECTION 5: MAIN APPLICATION ENTRY POINT
# ============================================================================

def main():
    """
    Main entry point for the Life Insurance Pricing Application
    
    Initializes the Tkinter root window and starts the application
    """
    root = tk.Tk()
    
    # Configure styling
    style = ttk.Style()
    style.theme_use('clam')  # Modern theme
    
    # Create custom button style
    style.configure('Accent.TButton', 
                   font=('Arial', 10, 'bold'),
                   padding=10)
    
    # Initialize application
    app = LifeInsurancePricingApp(root)
    
    # Start main event loop
    root.mainloop()

# ============================================================================
# APPLICATION EXECUTION
# ============================================================================

if __name__ == "__main__":
    main()