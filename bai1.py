

'''
Phần tích lỗi : 
    ta thấy vòng lặp đang có lỗi : 
        lòng lặp ngoài lại duyệt tháng trước sau đó mới đến chi nhánh 
        --> dữ liệu sẽ hiển thị theo kiểu tháng 1: 
                                                cn: 1
                                                cn: 2.....
    mà ta đang gần gom nhóm dữ liệu doanh thu 
    --> theo nghiệp vụ vòng lặp ngoài nên duyệt theo chi nhánh trước 
                                                
'''
branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(
            input(f"Nhập doanh thu chi nhánh {branch}, tháng {month}: ")
        )
        print(
            f"Chi nhánh {branch}, "
            f"tháng {month}: "
            f"{revenue} triệu đồng"
            )