# =========================================
# LỚP CĂN HỘ
# =========================================
class CanHo:

    def __init__(self, maCH="", dienTich=0, soPhongNgu=0,
                 namXD=0, giaBan=0, loaiCH=""):

        self.maCH = maCH
        self.dienTich = dienTich
        self.soPhongNgu = soPhongNgu
        self.namXD = namXD
        self.giaBan = giaBan
        self.loaiCH = loaiCH

    # =====================================
    # Nhập thông tin căn hộ
    # =====================================
    def nhap(self):

        self.maCH = input("Nhập mã căn hộ: ")

        self.dienTich = float(
            input("Nhập diện tích (m2): ")
        )

        self.soPhongNgu = int(
            input("Nhập số phòng ngủ: ")
        )

        self.namXD = int(
            input("Nhập năm xây dựng: ")
        )

        self.giaBan = float(
            input("Nhập giá bán: ")
        )

        self.loaiCH = input(
            "Nhập loại căn hộ (Studio, 1PN, 2PN,...): "
        )

    # =====================================
    # Phương thức __str__
    # =====================================
    def __str__(self):

        return (
            f"Mã CH: {self.maCH} | "
            f"Diện tích: {self.dienTich} m2 | "
            f"Số phòng ngủ: {self.soPhongNgu} | "
            f"Năm XD: {self.namXD} | "
            f"Giá bán: {self.giaBan} | "
            f"Loại CH: {self.loaiCH}"
        )

    # =====================================
    # Toán tử ==
    # Hai căn hộ được coi là cùng loại nếu:
    # + Cùng loại căn hộ
    # + Chênh lệch diện tích <= 10m2
    # =====================================
    def __eq__(self, other):

        return (
            self.loaiCH.lower() == other.loaiCH.lower()
            and abs(self.dienTich - other.dienTich) <= 10
        )

    # =====================================
    # Toán tử +
    # Chỉ cộng được nếu hai căn hộ cùng loại
    # =====================================
    def __add__(self, other):

        # dùng lại toán tử ==
        if not (self == other):

            raise ValueError(
                "Không thể gộp hai căn hộ không cùng loại!"
            )

        # Mã căn hộ mới
        maMoi = "GOP_" + self.maCH + "_" + other.maCH

        # Tổng diện tích
        dienTichMoi = self.dienTich + other.dienTich

        # Tổng số phòng ngủ
        soPhongNguMoi = (
            self.soPhongNgu + other.soPhongNgu
        )

        # Tổng giá bán
        giaBanMoi = self.giaBan + other.giaBan

        # Năm xây dựng mới hơn
        namXDMoi = max(
            self.namXD,
            other.namXD
        )

        # Giữ nguyên loại căn hộ
        loaiMoi = self.loaiCH

        # Trả về căn hộ mớ
        return CanHo(
            maMoi,
            dienTichMoi,
            soPhongNguMoi,
            namXDMoi,
            giaBanMoi,
            loaiMoi
        )


# =========================================
# CHƯƠNG TRÌNH CHÍNH
# =========================================

# Danh sách căn hộ
dsCanHo = []

# =====================================
# Nhập số lượng căn hộ
# =====================================
n = int(input("Nhập số lượng căn hộ (n > 3): "))

while n <= 3:
    n = int(input("Nhập lại n > 3: "))

# =====================================
# Nhập danh sách căn hộ
# =====================================
for i in range(n):

    print(f"\n===== NHẬP CĂN HỘ THỨ {i+1} =====")

    ch = CanHo()

    ch.nhap()

    dsCanHo.append(ch)

# =====================================
# In danh sách căn hộ
# =====================================
print("\n========== DANH SÁCH CĂN HỘ ==========")

for ch in dsCanHo:
    print(ch)

# =====================================
# Minh họa toán tử ==
# =====================================
print("\n========== MINH HỌA TOÁN TỬ == ==========")

if dsCanHo[0] == dsCanHo[1]:

    print("Hai căn hộ đầu tiên được coi là cùng loại.")

else:

    print("Hai căn hộ đầu tiên KHÔNG cùng loại.")

# =====================================
# Minh họa toán tử +
# =====================================
print("\n========== MINH HỌA TOÁN TỬ + ==========")

try:

    canHoMoi = dsCanHo[0] + dsCanHo[1]

    print("Căn hộ sau khi gộp:")

    print(canHoMoi)

except ValueError as e:

    print("Lỗi:", e)

# =====================================
# Ghi danh sách căn hộ ra file canho.txt
# Mỗi căn hộ ghi trên 1 dòng
# Sử dụng phương thức __str__
# =====================================
with open("canho.txt", "w", encoding="utf-8") as f:

    for ch in dsCanHo:

        f.write(str(ch) + "\n")

print("\nĐã ghi dữ liệu vào file canho.txt")