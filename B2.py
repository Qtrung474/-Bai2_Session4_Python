total_revenue = 0
target_days = 0

for i in range(1, 8):
    daily_revenue = int(input(f"Nhap doanh thu Ngay {i}: "))
    total_revenue += daily_revenue
    if daily_revenue >= 5000000:
        target_days += 1

average_revenue = total_revenue // 7

print("--- BAO CAO DOANH THU TUAN RIKKEI STORE ---")
print(f"Tong doanh thu ca tuan: {total_revenue} VND")
print(f"Doanh thu trung binh moi ngay: {average_revenue} VND")
print(f"So ngay dat doanh thu muc tieu (>= 5,000,000 VND): {target_days} ngay")