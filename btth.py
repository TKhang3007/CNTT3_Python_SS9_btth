branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] #(Đơn vị: VNĐ)
target_achieved = [True, True, False, True, False] #(True là Đạt chỉ tiêu, False là Không đạt)

while True:
    choice = int(input("""\n\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4): """))
    
    match choice:
        case 1:
            print(' --- BÁO CÁO DOANH THU TỔNG HỢP --- ')
            print(f'{'Tên Cơ Sở':<30}| {'Doanh Thu':<15}| {'Trạng Thái':<10}')
            print("-"*65)
            for i,branch in enumerate(branch_names):
                print(f'{branch:<30}| {daily_revenues[i]:<15}| {'Đạt' if target_achieved[i] else 'Không đạt':<10}')
            print("-"*65)
            print(f"Tong doanh thu toan vung: {sum(daily_revenues)} VND")
        case 2:
            max_revune = max(daily_revenues)
            min_revune = min(daily_revenues)
            max_branch = branch_names[daily_revenues.index(max_revune)]
            min_branch = branch_names[daily_revenues.index(min_revune)]
            print("THỐNG KE CO SO NOI BAT")
            print(f"\n- Cơ so co doanh thu CAO NHAT: {max_branch} ({max_revune} VND)")
            print(f"\n- Cơ so co doanh thu THAP NHAT: {min_branch} ({min_revune} VND)")
        case 3:
            failed_branches = []
            for i, target in enumerate(target_achieved):
                if not target:
                    failed_branches.append(branch_names[i])
            print(f"\nDANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC\n{failed_branches}")
        case 4:
            print("Thoat chuong trinh")
            break
        case _:
            print("Lua chon khong hop le, vui long nhap lai")