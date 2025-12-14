import pandas as pd
import numpy as np

def calculate_meta_dcf():
    print("--- DCF Analysis: Meta Platforms (Replicated from Excel) ---")
    

    tax_rate = 0.20
    wacc = 0.10  
    perpetual_growth_rate = 0.03
    ev_ebitda_multiple = 0.4  
    
    shares_outstanding = 2580
    debt = 28800
    cash = 44450
    
  
    years = [2025, 2026, 2027, 2028, 2029]
    

    ebit = [194111, 223228, 250015, 275017, 297018]
    da =   [17000,  21000,  25000,  28000,  30000] 
    capex = [30000, 30000, 30000, 30000, 30000]
    nwc_change = [1500, 600, 580, 540, 440] 
    
    
    time_periods = [0.5, 1.5, 2.5, 3.5, 4.5] 
    
    
    cf_adjustment_factor = [0.5, 1.0, 1.0, 1.0, 1.0] 

  
    unlevered_fcf = []
    discounted_cf = []
    
    print(f"\n{'Year':<6} | {'EBIT':<10} | {'Tax':<8} | {'D&A':<8} | {'CapEx':<8} | {'NWC':<6} | {'Unlev FCF':<12} | {'Trans CF':<12}")
    print("-" * 95)

    
    for i in range(len(years)):
     
        cash_taxes = ebit[i] * tax_rate
        
        
        fcf = ebit[i] - cash_taxes + da[i] - capex[i] - nwc_change[i]
        
       
        transaction_cf = fcf * cf_adjustment_factor[i]
        
        unlevered_fcf.append(fcf)
        
        
        discount_factor = 1 / ((1 + wacc) ** time_periods[i])
        pv = transaction_cf * discount_factor
        discounted_cf.append(pv)
        
        print(f"{years[i]:<6} | {ebit[i]:<10.0f} | {cash_taxes:<8.0f} | {da[i]:<8.0f} | {capex[i]:<8.0f} | {nwc_change[i]:<6.0f} | {fcf:<12.0f} | {transaction_cf:<12.0f}")

    
    final_fcf = unlevered_fcf[-1] 
    tv_growth_method = (final_fcf * (1 + perpetual_growth_rate)) / (wacc - perpetual_growth_rate)
    
   
    final_ebitda = ebit[-1] + da[-1] 
    tv_multiple_method = final_ebitda * ev_ebitda_multiple
    
   
    tv_average = (tv_growth_method + tv_multiple_method) / 2
    
    
    pv_terminal_value = tv_average / ((1 + wacc) ** time_periods[-1])

  
    
    sum_pv_fcf = sum(discounted_cf)
    enterprise_value = sum_pv_fcf + pv_terminal_value
    equity_value = enterprise_value + cash - debt
    intrinsic_value_per_share = equity_value / shares_outstanding
    
    
    current_price = 584.00
    upside_pct = ((intrinsic_value_per_share - current_price) / current_price) * 100

    print("-" * 95)
    print("\n--- TERMINAL VALUE CALCULATION ---")
    print(f"Perpetual Growth Method (3%):    {tv_growth_method:,.0f}")
    print(f"EV/EBITDA Method (0.4x):         {tv_multiple_method:,.0f}")
    print(f"Average Terminal Value:          {tv_average:,.0f}")
    
    print("\n--- INTRINSIC VALUE CALCULATION ---")
    print(f"{'Sum of PV of Cash Flows:':<30} {sum_pv_fcf:,.0f}")
    print(f"{'PV of Terminal Value:':<30} {pv_terminal_value:,.0f}")
    print(f"{'Enterprise Value:':<30} {enterprise_value:,.0f}")
    print(f"{'Plus: Cash:':<30} {cash:,.0f}")
    print(f"{'Less: Debt:':<30} ({debt:,.0f})")
    print("-" * 45)
    print(f"{'Equity Value:':<30} {equity_value:,.0f}")
    print(f"{'Shares Outstanding:':<30} {shares_outstanding}")
    print("-" * 45)
    print(f"{'Intrinsic Value / Share:':<30} ${intrinsic_value_per_share:,.2f}")
    print(f"{'Current Price:':<30} ${current_price:,.2f}")
    print(f"{'Upside:':<30} {upside_pct:.1f}%")

if __name__ == "__main__":
    calculate_meta_dcf()