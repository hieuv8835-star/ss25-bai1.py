class BankAccount:
    # ================= CLASS ATTRIBUTES =================
    bank_name = "Vietcombank"
    transaction_fee = 2000

    # ================= INIT =================
    def __init__(self, account_number, account_name):
        self.__account_number = account_number
        self.__account_name = account_name.strip().upper()
        self.__balance = 0

    # ================= PROPERTIES =================
    @property
    def balance(self):
        """Read-only balance (no setter for security)"""
        return self.__balance

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, new_name):
        if not new_name.strip():
            print("Tên tài khoản không được để trống")
            return
        self.__account_name = new_name.strip().upper()
        print(f"Cập nhật thành công. Tên mới: {self.__account_name}")

    # ================= STATIC METHOD =================
    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    # ================= CLASS METHOD =================
    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            return
        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")

    # ================= INSTANCE METHODS =================
    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return

        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        print(f"Số dư mới: {self.__balance:,} VND")

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return

        total_cost = amount + BankAccount.transaction_fee

        if self.__balance < total_cost:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return

        self.__balance -= total_cost
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
        print(f"Số dư mới: {self.__balance:,} VND")

    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.__account_number}")
        print(f"Tên chủ tài khoản: {self.__account_name}")
        print(f"Số dư hiện tại: {self.__balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")


# ================= MAIN SYSTEM =================
def main():
    current_account = None

    while True:
        print("\n===== VIETCOMBANK DIGIBANK =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật tên tài khoản")
        print("5. Đổi phí giao dịch")
        print("6. Thoát")

        try:
            choice = int(input("Chọn chức năng (1-6): "))
        except ValueError:
            print("Vui lòng nhập số từ 1-6")
            continue

        # ========== 1 ==========
        if choice == 1:
            print("\n--- MỞ TÀI KHOẢN MỚI ---")
            acc_number = input("Nhập số tài khoản 10 chữ số: ").strip()
            name = input("Nhập tên chủ tài khoản: ")

            if not BankAccount.validate_account_number(acc_number):
                print("Số tài khoản không hợp lệ!")
                print("Số tài khoản phải gồm đúng 10 chữ số.")
                continue

            current_account = BankAccount(acc_number, name)
            print("Mở tài khoản thành công!")
            current_account.display_info()

        # ========== 2 ==========
        elif choice == 2:
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
                print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue
            current_account.display_info()

        # ========== 3 ==========
        elif choice == 3:
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
                continue

            print("\n--- GIAO DỊCH ---")
            print("1. Nạp tiền")
            print("2. Rút tiền")

            try:
                t = int(input("Chọn loại giao dịch (1-2): "))
                amount = int(input("Nhập số tiền giao dịch: "))
            except ValueError:
                print("Dữ liệu không hợp lệ")
                continue

            if t == 1:
                current_account.deposit(amount)
            elif t == 2:
                current_account.withdraw(amount)
            else:
                print("Lựa chọn không hợp lệ")

        # ========== 4 ==========
        elif choice == 4:
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
                continue

            new_name = input("Nhập tên mới: ")
            current_account.account_name = new_name

        # ========== 5 ==========
        elif choice == 5:
            try:
                print(f"Phí hiện tại: {BankAccount.transaction_fee:,} VND")
                new_fee = int(input("Nhập phí mới: "))
                BankAccount.update_transaction_fee(new_fee)
            except ValueError:
                print("Phí không hợp lệ")

        # ========== 6 ==========
        elif choice == 6:
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break

        else:
            print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()