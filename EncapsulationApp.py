class BankAccount:
    def __init__(self, account_holder, initial_balance):
        self.account_holder = account_holder
        # متغير Private مغلق لا يمكن تعديله من الخارج مباشرة
        self.__balance = initial_balance 
        
    # 1. دالة القراءة (Getter) لرؤية الرصيد بأمان
    def get_balance(self):
        return self.__balance
    
    # 2. دالة التعديل (Setter) للإيداع مع وضع شروط
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"💰 Successfully deposited ${amount}")
        else:
            print("❌ Invalid deposit amount!")

# -------------------------------------------------------------
# تجربة الكبسولة

account = BankAccount(account_holder="Mustafa", initial_balance=1000)

# محاولة تعديل الرصيد مباشرة من الخارج (ستفشل ولن تؤثر على الرصيد الحقيقي)
# account.__balance = 500000  <- بايثون سينشئ متغير جديد تماماً ولا يلمس الرصيد المغلق

# الطريقة الصحيحة لرؤية الرصيد باستخدام الـ Getter
print(f"Current Balance: ${account.get_balance()}") # المخرج: 1000

# الطريقة الصحيحة لتعديل الرصيد باستخدام الـ Setter
account.deposit(500) # المخرج: 💰 Successfully deposited $500
print(f"New Balance: ${account.get_balance()}") # المخرج: 1500