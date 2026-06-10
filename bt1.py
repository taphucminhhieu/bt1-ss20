# # Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
# data = [
#     ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
#     # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
#     ("ShowMaker", "15", "0", "10"),
#     # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
#     ("Chovy", "12", "ba", "5")
# ]

# # Hàm xử lý dồn cục, đặt tên biến kém


# def tinh_toan(ds):
#     print("--- BẢNG XẾP HẠNG KDA ---")
#     for x in ds:
#         n = x[0]
#         k = x[1]
#         d = x[2]
#         a = x[3]

#         # Ép kiểu và tính toán trực tiếp
#         kda = (int(k) + int(a)) / int(d)
#         print("Tuyển thủ", n, "có chỉ số KDA là:", kda)


# Chạy hệ thống
# tinh_toan(data)

# phân thích lỗi:
# bởi nếu dữ liệu trả về đang là int mà int là số tự nhiên chia cho 0 thì llỗi
# nếu xoá đi ShowMaker khỏi danh sách thì khi mà Chovy thì cũng lỗi tại index[2] do giữ liệu trả về là int nhưng trong list lại là ba
# Để như thế cũng được nhưng mà khi người khác xem lại không hiểu nên đặt biến dài ra hoặc comment vào
# thường thì giới hạn 1 hàm nên có chỉ nên từ 20 dòng là khá nhiều nên là tách mỗi hàm riêng biệt thì nó sẽ tiện quản lý không bị max dữ liệu có thể bị hổng

# sửa lỗi:

# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
data = [
    ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
    # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("ShowMaker", "15", "0", "10"),
    # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
    ("Chovy", "12", "ba", "5")
]


def calculate_kda(kill, deaths, assits):
    try:
        return (kill + assits) / deaths
    except ZeroDivisionError:
        return 0


def list_player(player_status):
    print("---BẢNG XẾP HẠNG KDA---")
    for player in player_status:
        name, kill, deaths, assits = player

        # ép kiểu dữ liệu
        try:
            k = int(kill)
            d = int(deaths)
            a = int(assits)

            kda = calculate_kda(k, d, a)
            print(f"Tuyển thủ {name} có KDA tại chỉ số {kda}")

        except ZeroDivisionError:
            print(f"Tuyển thủ {name} có KDA không chết mạng nào")

        except ValueError:
            print(f"LỖi : dữ liệu không hợp lệ ")


list_player(data)
