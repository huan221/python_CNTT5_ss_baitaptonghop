class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000
    
    def __init__(self, account_number, account_name ):
        self.account_number = account_number
        self.account_name  = account_name 
        self.__balance = 0
        
    @property
    def balance(self):
        return self.__balance
    
    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, value):
        self._account_name = value.strip().upper()
        
    @staticmethod
    def validate_account_number(account_number):
        if len(account_number) == 10 and account_number.isdigit():
            return True
        return False
    
    @classmethod
    def update_transaction_fee(cls, new_fee):
        cls.transaction_fee = new_fee
        
    def deposit(self, amount):
        self.__balance += amount
        
    def withdraw(self, amount):
        if self.__balance < amount + self.transaction_fee:
            print("Giao dịch thất bại: Số dư không đủ (bao gồm cả phí giao dịch).")
            return False
        
        self.__balance -= (amount + self.transaction_fee)
        
    def display_info(self):
        print(f"\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {self.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {self.transaction_fee:,} VND")
        print(f"---------------------------\n")
        
'''
*** Chức năng 1: Mở tài khoản mới

Yêu cầu người dùng nhập Số tài khoản và Tên.
Gọi Static Method để kiểm tra Số tài khoản. Nếu hợp lệ, khởi tạo đối tượng BankAccount và gán vào current_account. Báo thành công.
Nếu không hợp lệ, báo lỗi và yêu cầu nhập lại.
'''
def add_new_account(AccClass):
    print("--- MỞ TÀI KHOẢN MỚI ---")
    account_number = input("Nhập số tài khoản 10 chữ số: ").strip()
    if not AccClass.validate_account_number(account_number):
        print("Số tài khoản phải gồm đúng 10 chữ số.")
        return
    account_name = input("Nhập tên chủ tài khoản: ").strip()
    
    current_account = AccClass(account_number, account_name)
    print(f"Số tài khoản: {account_number}")
    print(f"Tên chủ tài khoản: {current_account.account_name}")
    
    return current_account 
'''
*** Chức năng 2: Xem thông tin tài khoản

Nếu chưa có tài khoản (current_account is None), báo lỗi: "Vui lòng mở tài khoản (Chức năng 1) trước".
Nếu đã có, gọi hàm display_info().
'''
def display(AccClass):
    AccClass.display_info()
    
    
'''
*** Chức năng 3: Giao dịch Nạp / Rút tiền

Cho người dùng chọn Nạp hoặc Rút. Yêu cầu nhập số tiền.
Gọi method deposit() hoặc withdraw() tương ứng của đối tượng.
Sau khi giao dịch, in ra số dư mới (sử dụng @property balance).

'''
def deposit_or_withdraw(current_account):
    mini_choice = input("Nạp(1) hoặc Rút(2): ").strip()
    if mini_choice == "1":
        money = int(input("Nhập số tiền muốn nạp: "))
        current_account.deposit(money)
        print(f"Nạp tiền thành công: +{money:,} VND")
        print(f"Số dư mới: {current_account.balance:,} VND")
    elif mini_choice == "2":
        money = int(input("Nhập số tiền muốn rút: "))
        current_account.withdraw(money)
        print(f"Rút tiền thành công: -{money:,} VND")
        print(f"Phí giao dịch: {current_account.transaction_fee:,} VND")
        print(f"Số dư mới: {current_account.balance:,} VND")
        
    else:
        print("Không hợp lệ")
        return

'''
*** Chức năng 4: Cập nhật Tên chủ tài khoản

Yêu cầu nhập tên mới. Sử dụng .setter của account_name để gán lại.
In ra thông báo: "Cập nhật thành công. Tên mới: [Tên đã được viết hoa]".
'''

def update_account_name(current_account):
    print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
    new_name = input("Nhập tên mới: ").strip()
    
    if not new_name:
        print("Tên tài khoản không được để trống")
        return
        
    current_account.account_name = new_name
    print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")


'''
*** Chức năng 5: Đổi phí giao dịch hệ thống (Quản trị viên)

Cho phép nhập mức phí giao dịch mới. Gọi Class Method update_transaction_fee để thay đổi.
Hiển thị: "Đã cập nhật phí giao dịch toàn hệ thống thành [X] VND".
'''

def update_system_fee(AccClass):
    print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
    print(f"Phí giao dịch hiện tại: {AccClass.transaction_fee:,} VND")
    

    new_fee = int(input("Nhập phí giao dịch mới: "))
    
    if new_fee < 0:
        print("Phí giao dịch không được âm")
        print(f"Phí giao dịch hiện tại vẫn là {AccClass.transaction_fee:,} VND")
        return
        
    AccClass.update_transaction_fee(new_fee)
    print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {AccClass.transaction_fee:,} VND")


def main():
    current_account = None
    while True:
        choice = input("""
===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
Chọn chức năng (1-6): """).strip()
        
        if choice.isdigit():
            choice = int(choice)
        else:
            print("Vui lòng nhập số nguyên!!!")
            continue
        
        match choice:
            case 1:
                current_account = add_new_account(BankAccount)

            case 2:
                if current_account is None:
                    print("Vui lòng mở tài khoản (Chức năng 1) trước")
                    continue
                display(current_account)

            case 3:
                if current_account is None:
                    print("Vui lòng mở tài khoản (Chức năng 1) trước")
                else:
                    deposit_or_withdraw(current_account)    
                    
                
            case 4:
                if current_account is None:
                    print("Vui lòng mở tài khoản (Chức năng 1) trước")
                else:
                    update_account_name(current_account)
            
            case 5:
                update_system_fee(BankAccount)
                
            case 6:
                print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
                break
            
            case _:
                print("Lỗi cú pháp")
if __name__ == "__main__":
    main()