# Hệ thống Thẻ thành viên Rikkei Coffee

class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        # Gọi qua thuộc tính points để kích hoạt bộ lọc setter ngay khi khởi tạo
        self.points = points  

    # 1. Đóng gói thuộc tính points bằng cơ chế Name Mangling và sử dụng @property để đọc
    @property
    def points(self):
        return self.__points

    # 2. Sử dụng @points.setter để kiểm duyệt dữ liệu đầu vào
    @points.setter
    def points(self, value):
        # Kiểm tra nếu giá trị không phải kiểu số nguyên hoặc nhỏ hơn 0
        if not isinstance(value, int) or value < 0:
            print("Du lieu diem khong hop le!")
            # Nếu là lần đầu khởi tạo mà nhập sai, gán mặc định bằng 0 để tránh lỗi hệ thống
            if not hasattr(self, '_MemberCard__points'):
                self.__points = 0
            return
        
        self.__points = value

    def add_points(self, amount):
        if not isinstance(amount, int) or amount <= 0:
            print("So diem cong them phai la so nguyen duong!")
            return
        # Cộng gián tiếp thông qua setter để đảm bảo an toàn dữ liệu
        self.points += amount

    # 3. Sửa hàm kiểm tra voucher thành một Static Method, loại bỏ tham số self
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        if not isinstance(bill_amount, (int, float)) or bill_amount < 0:
            print("So tien hoa don khong hop le!")
            return False
        return bill_amount >= 200000


# --- KỊCH BẢN KIỂM THỬ ĐÃ ĐƯỢC CẬP NHẬT (TEST SCRIPT) ---

print("--- KHOI TAO THE THANH VIEN ---")
card1 = MemberCard("Le Van C", 100)
print(f"Khach hang: {card1.customer_name} | Diem hien tai: {card1.points}")
print("-" * 50)

print("--- THU NGHIEM GAN DU LIEU LOI (EDGE CASES) ---")
# 1. Thu ngân cố tình gán điểm thành số âm (Hệ thống phải từ chối và giữ nguyên điểm 100)
print("Hanh dong: Gan card1.points = -50")
card1.points = -50 
print(f"Ket qua -> Diem hien tai cua card1: {card1.points}")
print()

# 2. Thu ngân cố tình gán điểm thành chuỗi (Hệ thống phải từ chối và giữ nguyên điểm 100)
print("Hanh dong: Gan card1.points = 'mot tram'")
card1.points = "mot tram"
print(f"Ket qua -> Diem hien tai cua card1: {card1.points}")
print("-" * 50)

print("--- GOI HAM TIEN ICH TRUC TIEP TU CLASS ---")
# 3. Gọi hàm check voucher trực tiếp từ tên Class MemberCard mà không cần qua object
bill = 250000
result = MemberCard.is_eligible_for_voucher(bill)
print(f"Hoa don {bill:,} VND co du dieu kien tang Voucher khong? {result}")