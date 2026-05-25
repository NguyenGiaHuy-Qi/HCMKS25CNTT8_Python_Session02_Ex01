print(" EMERGENCY TRIAGE SYSTEM ")
heart_rate = int(input(" Enter patient's heart rate: "))
if heart_rate > 100:
    print(" Priority : YELLOW - Abnormal. Monitor closely ")
elif heart_rate > 120:
    print(" Priority : RED - Critical condition. Immediate medical intervention required ")
    # không được kiểm tra nữa vì:
    # điều kiện heart_rate > 100 đã đúng trước đó
    # cấu trúc if-elif-else chỉ chạy một nhánh đầu tiên đúng
elif heart_rate < 60:
    print(" Priority : BLUE - Bradycardia. Require ultrasound ")
else:
    print(" Priority : GREEN - Stable. Please wait in the lobby ")

print("Triage process completed")

# Kiểm tra điều kiện từ trên xuống dưới.
# Gặp điều kiện đúng đầu tiên → thực thi khối lệnh đó.
# Bỏ qua toàn bộ điều kiện còn lại.