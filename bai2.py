total_revenue = 0
revenue_day = 0

for revenue in range(1,8):
    total_day = int(input(f"Nhap doanh thu ngay {revenue}: "))
    total_revenue += total_day
    if total_day >= 5000000:
        revenue_day += 1
average_revenue = total_revenue / 7

print("--- BAO CAO DOANH THU TUAN RIKKET STORE ---")
print("Tong doanh thu ca tuan: ", total_revenue,"VND")
print("Doanh thu trung binh moi ngay: ", int(average_revenue),"VND")
print("So ngay dat doanh thu muc tieu: ", revenue_day,"ngay")