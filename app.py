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
    pass


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    pass


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")