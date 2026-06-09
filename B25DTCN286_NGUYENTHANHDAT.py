list_giao_dich = [
    {
        'ID': 'TX001',
        'noi_dung_thu_chi': 'Thu tien ban hang thang 5',
        'loai_giao_dich': 'Thu',
        'tien_phat_sinh': 25000000,
        'ti_le_thue': 10,
        'tien_thuc_te': 27500000,
        'phan_loai': 'Lớn'
    }
]

def hien_thi(danh_sach):
    if not danh_sach:
        print("Danh sách trống !")
        return
    print("\n" + " " * 53 + "NHẬT KÝ GIAO DỊCH")
    print("-"*142)
    print(f"{'ID':<7} | {'Nội dung':<30} | {'Loại GD':<10} | {'Số tiền phát sinh':<18} | {'Thuế suất (%)':<15} | {'Số tiền thực tế':<18} | {'Quy mô'}")
    print("-"*142)
    for value in danh_sach:
        print(f"{value['ID']:<7} | {value['noi_dung_thu_chi']:<30} | {value['loai_giao_dich']:<10} | {value['tien_phat_sinh']:<18,} | {value['ti_le_thue']:<15} | {value['tien_thuc_te']:<18,} | {value['phan_loai']}")
    print("-"*142)

def them_giao_dich(danh_sach):
    while True:
        ID = input("Vui lòng nhập vào ID bạn muốn thêm : ").strip().upper()
        if ID == "":
            print("[Lỗi] : Id không được để trống vui lòng nhập lại.")
            continue
        trung_lap = False
        for value in danh_sach:
            if ID == value['ID']:
                trung_lap = True
                break
        if trung_lap:
            print("[Lỗi] : ID đã có trong danh sách vui lòng nhập lại.")
            continue
        break

    noi_dung_thu_chi = input("Nhập vào nội dung bạn muốn thêm : ").strip()
    while noi_dung_thu_chi == "":
        noi_dung_thu_chi = input("[Lỗi] : Nội dung không được để trống vui lòng nhập lại : ").strip()

    loai_giao_dich = input("Nhập vào loại giao dịch (Thu/Chi): ").strip()
    while loai_giao_dich == "":
        loai_giao_dich = input("[Lỗi] : Loại giao dịch không được để trống vui lòng nhập lại : ").strip()

    while True:
        tien_phat_sinh = input("Nhập số tiền phát sinh : ").strip()
        if tien_phat_sinh.isdigit() and int(tien_phat_sinh) >= 0:
            tien_phat_sinh = int(tien_phat_sinh)
            break
        print("[Lỗi] : Vui lòng nhập số tiền hợp lệ (chỉ chứa số và lớn hơn hoặc bằng 0) : ")

    while True:
        ti_le_thue = input("Nhập vào tỉ lệ thuế áp dụng (%) : ").strip()
        if ti_le_thue.isdigit() and int(ti_le_thue) >= 0:
            ti_le_thue = int(ti_le_thue)
            break
        print("[Lỗi] : Vui lòng nhập số thuế hợp lệ dạng số : ")

    tien_thuc_te = round(tien_phat_sinh * (1 + ti_le_thue / 100), 2)
    
    if tien_thuc_te >= 50000000:
        phanloai = 'Rất lớn'
    elif 10000000 <= tien_thuc_te < 50000000:
        phanloai = 'Lớn'
    elif 2000000 <= tien_thuc_te < 10000000:
        phanloai = 'Vừa'
    else: 
        phanloai = 'Nhỏ'

    list_new = {
        'ID': ID,
        'noi_dung_thu_chi': noi_dung_thu_chi,
        'loai_giao_dich': loai_giao_dich,
        'tien_phat_sinh': tien_phat_sinh,
        'ti_le_thue': ti_le_thue,
        'tien_thuc_te': tien_thuc_te,
        'phan_loai': phanloai
    }
    
    danh_sach.append(list_new)
    print("Thêm giao dịch thành công!")

def cap_nhat_chung_tu(danh_sach):
    ID = input("Vui lòng nhập vào ID bạn muốn cập nhật : ").strip().upper()
    while ID == "":
        ID = input("[Lỗi] : Id không được để trống vui lòng nhập lại : ").strip().upper()
        
    found = False
    for value in danh_sach:
        if ID == value['ID']:
            found = True
            noi_dung_thu_chi = input("Nhập vào nội dung mới : ").strip()
            while noi_dung_thu_chi == "":
                noi_dung_thu_chi = input("[Lỗi] : Nội dung không được để trống : ").strip()

            loai_giao_dich = input("Nhập vào loại giao dịch mới : ").strip()
            while loai_giao_dich == "":
                loai_giao_dich = input("[Lỗi] : Loại giao dịch không được để trống : ").strip()

            while True:
                tien_phat_sinh = input("Nhập số tiền phát sinh mới : ").strip()
                if tien_phat_sinh.isdigit() and int(tien_phat_sinh) >= 0:
                    tien_phat_sinh = int(tien_phat_sinh)
                    break
                print("[Lỗi] : Vui lòng nhập số tiền hợp lệ : ")

            while True:
                ti_le_thue = input("Nhập vào tỉ lệ thuế áp dụng mới : ").strip()
                if ti_le_thue.isdigit() and int(ti_le_thue) >= 0:
                    ti_le_thue = int(ti_le_thue)
                    break
                print("[Lỗi] : Vui lòng nhập số thuế hợp lệ : ")

            tien_thuc_te = round(tien_phat_sinh * (1 + ti_le_thue / 100), 2)
            if tien_thuc_te >= 50000000:
                phanloai = 'Rất lớn'
            elif 10000000 <= tien_thuc_te < 50000000:
                phanloai = 'Lớn'
            elif 2000000 <= tien_thuc_te < 10000000:
                phanloai = 'Vừa'
            else: 
                phanloai = 'Nhỏ'

            value['noi_dung_thu_chi'] = noi_dung_thu_chi
            value['loai_giao_dich'] = loai_giao_dich
            value['tien_phat_sinh'] = tien_phat_sinh
            value['ti_le_thue'] = ti_le_thue
            value['tien_thuc_te'] = tien_thuc_te
            value['phan_loai'] = phanloai
            print("Cập nhật chứng từ thành công!")
            break
            
    if not found:
        print("Không tìm thấy Id bạn muốn cập nhật !")

def xoa_giao_dich(danh_sach):
    ID = input("Nhập ID giao dịch muốn xóa: ").strip().upper()
    for i in range(len(danh_sach)):
        if danh_sach[i]['ID'] == ID:
            del danh_sach[i]
            print(f"Đã xóa thành công giao dịch {ID}!")
            return
    print("Không tìm thấy giao dịch cần xóa!")

def tim_kiem_giao_dich(danh_sach):
    tu_khoa = input("Nhập ID hoặc Nội dung cần tìm kiếm: ").strip().upper()
    ket_qua = []
    for value in danh_sach:
        if tu_khoa in value['ID'].upper() or tu_khoa in value['noi_dung_thu_chi'].upper():
            ket_qua.append(value)
    
    print("\n--- KẾT QUẢ TÌM KIẾM ---")
    hien_thi(ket_qua)

def thong_ke_dong_tien(danh_sach):
    tong_thu = 0
    tong_chi = 0
    for value in danh_sach:
        loai = value['loai_giao_dich'].lower()
        if 'thu' in loai:
            tong_thu += value['tien_thuc_te']
        elif 'chi' in loai:
            tong_chi += value['tien_thuc_te']
            
    print(f"\nTổng tiền THU thực tế: {tong_thu:,} VND")
    print(f"Tổng tiền CHI thực tế: {tong_chi:,} VND")
    print(f"Thặng dư dòng tiền thuần: {tong_thu - tong_chi:,} VND")

def so_luong_giao_dich(danh_sach):
    count_rat_lon = 0
    count_lon = 0 
    count_vua = 0 
    count_nho = 0 
    for value in danh_sach:
        if value['phan_loai'] == 'Rất lớn':
            count_rat_lon += 1
        elif value['phan_loai'] == 'Lớn':
            count_lon += 1
        elif value['phan_loai'] == 'Vừa':
            count_vua += 1
        elif value['phan_loai'] == 'Nhỏ':
            count_nho += 1

    print(f"Phân loại quy mô hệ thống: {count_rat_lon} Rất lớn | {count_lon} Lớn | {count_vua} Vừa | {count_nho} Nhỏ")


while True:
    choice = input(f"""
{'-'*50}
            QUẢN LÝ DANH SÁCH GIAO DỊCH
{'-'*50}
1. Hiển thị nhật ký giao dịch
2. Ghi nhận giao dịch mới
3. Cập nhật chứng từ giao dịch
4. Xóa giao dịch lỗi
5. Tìm kiếm giao dịch
6. Thống kê tổng dòng tiền
7. Phân loại quy mô tự động
8. Thoát chương trình
{'-'*50}
Mời bạn chọn chức năng từ 1 đến 8 : """)
    
    match choice:
        case '1': hien_thi(list_giao_dich)
        case '2': them_giao_dich(list_giao_dich)
        case '3': cap_nhat_chung_tu(list_giao_dich)
        case '4': xoa_giao_dich(list_giao_dich)
        case '5': tim_kiem_giao_dich(list_giao_dich)
        case '6': thong_ke_dong_tien(list_giao_dich)
        case '7': so_luong_giao_dich(list_giao_dich)
        case '8': 
            print("Thoát chương trình thành công")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại!")