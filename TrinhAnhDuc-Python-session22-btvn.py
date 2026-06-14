import logging


def show_devices(devices_list):
    """Hiển thị danh sách thiết bị."""

    if not devices_list:
        print("\n[Thông báo]: Hệ thống chưa có thiết bị nào!")
        return

    print("\n{:<10} {:<25} {:>12} {:>12} {:<12}".format(
        "MÃ TB",
        "VỊ TRÍ",
        "CHỈ SỐ CŨ",
        "CHỈ SỐ MỚI",
        "TRẠNG THÁI"
    ))

    print("-" * 75)

    for device in devices_list:
        print(
            f"{device['id']:<10}"
            f"{device['location']:<25}"
            f"{device['old_index']:>12}"
            f"{device['new_index']:>12}"
            f"{device['status']:<12}"
        )


def update_indices(devices_list):
    """Cập nhật chỉ số điện."""

    device_id = input("Nhập mã thiết bị: ").strip()

    for device in devices_list:

        if device["id"] == device_id:

            while True:

                try:
                    old_index = int(input("Nhập chỉ số cũ: "))
                    new_index = int(input("Nhập chỉ số mới: "))

                    if old_index < 0 or new_index < 0:
                        print("[Lỗi] ERR-E02: Chỉ số phải >= 0!")
                        continue

                    if new_index < old_index:
                        print("[Lỗi] ERR-E02: Chỉ số mới không được nhỏ hơn chỉ số cũ!")
                        continue

                    device["old_index"] = old_index
                    device["new_index"] = new_index

                    logging.info(
                        f"Cap nhat chi so cho thiet bi {device_id}"
                    )

                    print("\n[Thành công]: Cập nhật chỉ số thành công!")
                    return

                except ValueError:
                    print("[Lỗi] ERR-E02: Dữ liệu không hợp lệ!")

    print(f"[Lỗi] ERR-E01: Không tìm thấy thiết bị {device_id}!")


def activate_overload(devices_list):
    """Kích hoạt cảnh báo quá tải."""

    device_id = input("Nhập mã thiết bị: ").strip()

    for device in devices_list:

        if device["id"] == device_id:

            if device["status"] == "Overload":
                print("[Lỗi] ERR-E04: Thiết bị đã ở trạng thái Overload!")
                return

            consumption = (
                device["new_index"] -
                device["old_index"]
            )

            if consumption > 5000:

                device["status"] = "Overload"

                logging.warning(
                    f"THIET BI {device_id} VUOT NGUONG TIEU THU!"
                )

                print(
                    f"[Thành công]: Thiết bị {device_id} đã chuyển sang Overload."
                )

            else:
                print("Thiết bị vẫn hoạt động bình thường.")

            return

    print(f"[Lỗi] ERR-E01: Không tìm thấy thiết bị {device_id}!")


def calculate_energy_financials(devices_list):
    """
    Trả về:
    (
        tong_dien,
        phan_tram_chiet_khau,
        tong_tien_sau_giam
    )
    """

    total_consumption = 0

    for device in devices_list:
        total_consumption += (
            device["new_index"] -
            device["old_index"]
        )

    total_cost = total_consumption * 3000

    if total_consumption >= 50000:
        discount_percent = 3
    else:
        discount_percent = 0

    discount_amount = (
        total_cost * discount_percent / 100
    )

    final_cost = total_cost - discount_amount

    return (
        total_consumption,
        discount_percent,
        final_cost
    )


def main():

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s"
    )

    devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload"
        }
    ]

    while True:

        print("\n========== SMART ENERGY MONITOR ==========")
        print("1. Xem danh sách thiết bị")
        print("2. Cập nhật chỉ số điện")
        print("3. Kích hoạt cảnh báo quá tải")
        print("4. Tính điện năng & chi phí")
        print("5. Thoát")
        print("==========================================")

        try:
            choice = int(input("Chọn chức năng (1-5): "))

            match choice:

                case 1:
                    show_devices(devices)

                case 2:
                    update_indices(devices)

                case 3:
                    activate_overload(devices)

                case 4:

                    total_consumption, discount_percent, final_cost = (
                        calculate_energy_financials(devices)
                    )

                    print("\n===== BÁO CÁO NĂNG LƯỢNG =====")

                    print(
                        f"Tổng điện tiêu thụ : {total_consumption:,} kWh"
                    )

                    print(
                        f"Chiết khấu áp dụng : {discount_percent}%"
                    )

                    print(
                        f"Tổng tiền phải trả : {final_cost:,.0f} VND"
                    )

                case 5:
                    print("\nTạm biệt!")
                    break

                case _:
                    print("Lựa chọn không hợp lệ!")

        except ValueError:
            print("Vui lòng nhập số từ 1 đến 5!")


if __name__ == "__main__":
    main()

    