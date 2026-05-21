# Phân tích lỗi: bị ngược theo code cũ không theo yêu cầu mong muốn là hiển thị chi nhánh trước mới hiển thị theo tháng sau
# cần khắc phục để theo yêu cầu: đổi ngược lại : vòng lặp ngoài để thành chi nhanh vòng lặp ngoài, tháng là vòng lặp trong

branch_count = int(input("Nhập số lượng chi nhánh: "))


for branch in range(1, branch_count + 1):
    print(f"Chi nhánh {branch}:")
    for month in range(1, 4):
        result = int(input(f"Nhập doanh thu tháng {month}: "))
        print(f"chi nhánh {branch}, Tháng {month}: {result} triệu đồng")
        
    print("-------------------------------")