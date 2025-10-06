
#FINE 3300 - Assignment #1 (Part 2)
#Exchange Rate Converter

#Load os module
import os
#Load CSV module
import csv

class ExchangeRates:
    #Initialization
    def __init__(self, csv_path):
        self.csv_path = csv_path
    
    #Conversion
    def convert(self, amount, from_currency, to_currency):
        from_currency = from_currency.strip().upper()
        to_currency = to_currency.strip().upper()

        rate = self._load_rate()
        
        #Currency stays the same, return original value
        if from_currency == to_currency:
            return amount
        
        #Convert USD amount to CAD
        elif from_currency == "USD" and to_currency == "CAD":
            return amount * rate
        
        #Convert CAD amount to USD
        elif from_currency == "CAD" and to_currency == "USD":
            return amount / rate
        
        #Otherwise, return error
        else:
            raise ValueError("Only CAD and USD supported.")

    def _load_rate(self):
        
        #If file not found, return Error
        if not os.path.exists(self.csv_path):
            raise FileNotFoundError(f"CSV not found: {self.csv_path}")
        
        #If file found, open file
        with open(self.csv_path, "r", encoding="utf-8-sig") as f:
            reader = csv.reader(f)
            headers = next(reader)
            usd_cad_idx = None

            #Find column with usd and cad in headers
            for i, h in enumerate(headers):
                h = h.strip().lower()
                if "usd" in h and "cad" in h:
                    usd_cad_idx = i
                    break

            #Not found, return error
            if usd_cad_idx is None:
                raise ValueError("Could not locate USD/CAD column in CSV headers.")

            #Set up last_rate to None
            last_rate = None
            
            #Search for newest rate with Loop
            for row in reader:
                try:
                    val = float(row[usd_cad_idx].replace(",", "").strip())
                    if val > 0:
                        last_rate = val
                except Exception:
                    continue
           
            #When last_rate not found, return Error
            if last_rate is None:
                raise ValueError("No valid USD/CAD rate found in file.")
            
            #Gives newest rate
            return last_rate


def main():
    print("""FINE 3300 - Assignment #1 (Part 2)
CAD/USD Exchange Rate Converter
------------------------------------------------------------""")
    #Accept user CSV file name
   
    csv_path = input("Drag and drop CSV file here, then press Enter: ").strip()
    if csv_path.startswith('"') and csv_path.endswith('"'):
        csv_path = csv_path[1:-1]
  
  
    #Accept user inputs
    try:
        amount = float(input("Enter amount (e.g., 100): ").strip())
        from_ccy = input("From currency (CAD or USD): ").strip()
        to_ccy = input("To currency (CAD or USD): ").strip()
    
    #Validation check
    except ValueError:
        print("Error: Please enter valid values")
        return  
    
    #xr is an instance of the class "ExchangeRate"
    xr = ExchangeRates(csv_path)

    #Calculate based on user inputs and previous functions
    result = xr.convert(amount, from_ccy, to_ccy)

    #Returns value in proper monetary format
    print(f"Converted Amount: ${result:,.2f}")

#Ensures code only runs when executed directly
if __name__ == "__main__":
    main()
