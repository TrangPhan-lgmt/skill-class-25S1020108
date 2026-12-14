HOC_PHI = 90000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]



def dang_ky(ma_lop, ma_sv):
    # Kiem tra ma lop va ma sinh vien rong
    if not ma_lop or not ma_sv:
        return False

    # Loai bo khoang trang dau va cuoi
    ma_lop = ma_lop.strip()
    ma_sv = ma_sv.strip()

    # Kiem tra lai sau khi loai bo khoang trang
    if not ma_lop or not ma_sv:
        return False

    # Tim lop can dang ky
    for l in lop:
        if l["ma"] == ma_lop:
            # Kiem tra sinh vien da dang ky chua
            if ma_sv in l["ds_sv"]:
                return False

            # Kiem tra lop da day chua
            if len(l["ds_sv"]) >= l["si_so"]:
                return False

            # Them sinh vien vao danh sach
            l["ds_sv"].append(ma_sv)
            return True

    return False




def xem_lop():
    tong_hoc_phi = 0
    tong_sinh_vien = 0

    for l in lop:
        so_sv = len(l["ds_sv"])
        tong_sinh_vien += so_sv

        print("Ma lop:", l["ma"])
        print("Ten lop:", l["ten"])
        print("Si so:", so_sv, "/", l["si_so"])
        print("----------------------")

        tong_hoc_phi += so_sv * HOC_PHI

    print("Tong sinh vien:", tong_sinh_vien)
    print("Tong hoc phi thu duoc:", tong_hoc_phi)

    return tong_hoc_phi





def chuyen_lop(ma_sv, lop_cu, lop_moi):
    if not ma_sv or not lop_cu or not lop_moi:
        return False

    ma_sv = ma_sv.strip()
    lop_cu = lop_cu.strip()
    lop_moi = lop_moi.strip()

    if not ma_sv or not lop_cu or not lop_moi:
        return False
    if lop_cu == lop_moi:
        return False
    lop_cu_obj = None
    lop_moi_obj = None

    for l in lop:
        if l["ma"] == lop_cu:
            lop_cu_obj = l

        if l["ma"] == lop_moi:
            lop_moi_obj = l

    if lop_cu_obj is None or lop_moi_obj is None:
        return False

    if ma_sv not in lop_cu_obj["ds_sv"]:
        return False

    if ma_sv in lop_moi_obj["ds_sv"]:
        return False

    if len(lop_moi_obj["ds_sv"]) >= lop_moi_obj["si_so"]:
        return False

    lop_cu_obj["ds_sv"].remove(ma_sv)
    lop_moi_obj["ds_sv"].append(ma_sv)

    return True



if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")