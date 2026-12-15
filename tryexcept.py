class CustomerRecord:
    def __init__(self, name:str,account_balance:float): 
        if account_balance < 0:
            raise ValueError("Accouunt balance cannot be negative")
        self.name = name.strip().title()
        self.balance = account_balance

    def apply_credit(self, amount:float) -> float:
        self.balance += amount
        return self.balance

    client = CustomerRecord("  Pritesh  ", 100.0)   
    new_total = client.apply_credit(160.0)    
    print(f"new balance for {client.name}: ${new_total}")
