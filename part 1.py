
#FINE 3300 - Assignment #1 (Part 1)
#Mortgage Payment Calculator 

class MortgagePayment:
    #Initialization
    def __init__(self, quoted_rate_percent, amort_years):
       
        self.quoted_rate_percent = quoted_rate_percent
        self.amort_years = amort_years
    #Payments by period
    def payments(self, principal):
        
        monthly = self._payment(principal, 12)
        semi_monthly = self._payment(principal, 24)
        bi_weekly = self._payment(principal, 26)
        weekly = self._payment(principal, 52)
        rapid_bi_weekly = monthly / 2
        rapid_weekly = monthly / 4
        return (
            round(monthly, 2),
            round(semi_monthly, 2),
            round(bi_weekly, 2),
            round(weekly, 2),
            round(rapid_bi_weekly, 2),
            round(rapid_weekly, 2),
        )
    #Sets up EAR Formula
    def _effective_annual_rate(self):
        x = self.quoted_rate_percent / 100.0
        return (1 + x / 2) ** 2 - 1
    #Set up calculation for payments
    def _payment(self, principal, payments_per_year):
        EAR = self._effective_annual_rate()
        r = (1 + EAR) ** (1 / payments_per_year) - 1
        n = self.amort_years * payments_per_year
        return principal * r / (1 - (1 + r) ** (-n))

#Returns value in proper monetary format
def format_money(y):
    return f"${y:,.2f}"

#Entry point
def main():
    print("""FINE 3300 - Assignment #1 (Part 1)
Mortgage Payment Calculator
------------------------------------------------------------""")
    #Accept user inputs
    try:
    
        principal = float(input("Enter mortgage principal amount (e.g., 500000): ").strip())
        rate = float(input("Enter quoted mortgage rate (e.g., 5.5 for 5.5%): ").strip())
        years = int(input("Enter amortization period in years (e.g., 25): ").strip())
   
    #Validation check, exit program if invalid
    except ValueError:
        print("Error: Please enter valid numerical values")
        return  
  
    #mp is an instance of the class "MortgagePayment"
    mp = MortgagePayment(rate, years)

    #Calculate based on user inputs and previous functions
    monthly, semi_monthly, bi_weekly, weekly, rapid_bi_weekly, rapid_weekly = mp.payments(principal)

    #Prints result to user
    print("\nResults (rounded to nearest cent):")
    print(f"Monthly Payment: {format_money(monthly)}")
    print(f"Semi-monthly Payment: {format_money(semi_monthly)}")
    print(f"Bi-weekly Payment: {format_money(bi_weekly)}")
    print(f"Weekly Payment: {format_money(weekly)}")
    print(f"Rapid Bi-weekly Payment: {format_money(rapid_bi_weekly)}")
    print(f"Rapid Weekly Payment: {format_money(rapid_weekly)}")

    

#Ensures code only runs when executed directly
if __name__ == "__main__":
    main()

