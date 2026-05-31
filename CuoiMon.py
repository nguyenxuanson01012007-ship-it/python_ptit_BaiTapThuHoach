player_list = [
    {
        "ma_ct": "CR7",
        "ten_ct": "Ronaldo",
        "so_tran": 20,
        "ban_thang": 15,
        "kien_tao": 5,
        "diem_thanh_tich": 35,
        "danh_hieu": "Bạc"
    }
]

while True:

    print("\n===== QUẢN LÝ CẦU THỦ =====")
    print("1. Hiển thị danh sách cầu thủ")
    print("2. Thêm mới cầu thủ")
    print("3. Cập nhật thông tin cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Sắp xếp danh sách cầu thủ")
    print("7. Thống kê danh hiệu")
    print("8. Thống kê số lượng cầu thủ theo danh hiệu")
    print("9. Hiển thị cầu thủ có điểm thành tích cao nhất và thấp nhất")
    print("0. Thoát")

    choice = input("Nhập lựa chọn: ")

    # CASE 1
    if choice == "1":

        if len(player_list) == 0:
            print("Danh sách cầu thủ rỗng")

        else:

            print("{:<10}{:<25}{:<10}{:<12}{:<12}{:<12}{:<12}".format(
                "Mã CT", "Tên cầu thủ", "Số trận", "Bàn thắng", "Kiến tạo", "Điểm", "Danh hiệu"
            ))

            for player in player_list:
                print("{:<10}{:<25}{:<10}{:<12}{:<12}{:<12}{:<12}".format(
                    player["ma_ct"], player["ten_ct"], player["so_tran"],player["ban_thang"], player["kien_tao"],player["diem_thanh_tich"], player["danh_hieu"]
                ))

    elif choice == "2":

        player_id = input("Nhập mã cầu thủ: ")
        duplicate_id = False

        for player in player_list:

            if player["ma_ct"] == player_id:
                duplicate_id = True
                break

        if duplicate_id:
            print("Mã cầu thủ đã tồn tại")

        else:

            player_name = input("Nhập tên cầu thủ: ")
            matches = int(input("Nhập số trận: "))
            goals = int(input("Nhập số bàn thắng: "))
            assists = int(input("Nhập số kiến tạo: "))

            if matches >= 0 and goals >= 0 and assists >= 0:
                achievement_score = (goals * 2) + assists
                
                if achievement_score > 40:
                    title = "Vàng"
                elif achievement_score > 20:
                    title = "Bạc"
                else:
                    title = "Đồng"

                player_list.append({
                    "ma_ct": player_id,
                    "ten_ct": player_name,
                    "so_tran": matches,
                    "ban_thang": goals,
                    "kien_tao": assists,
                    "diem_thanh_tich": achievement_score,
                    "danh_hieu": title
                })
                print("Thêm cầu thủ thành công")

            else:
                print("Dữ liệu không hợp lệ")

    elif choice == "3":

        player_id = input("Nhập mã cầu thủ cần cập nhật: ")
        found_player = False

        for player in player_list:

            if player["ma_ct"] == player_id:

                found_player = True

                player["ban_thang"] = int(input("Nhập số bàn thắng mới: "))
                player["kien_tao"] = int(input("Nhập số kiến tạo mới: "))

                player["diem_thanh_tich"] = (player["ban_thang"] * 2 + player["kien_tao"])

                if player["diem_thanh_tich"] > 40:
                    player["danh_hieu"] = "Vàng"
                elif player["diem_thanh_tich"] > 20:
                    player["danh_hieu"] = "Bạc"
                else:
                    player["danh_hieu"] = "Đồng"

                print("Cập nhật thành công")
                break

        if found_player == False:
            print("Không tìm thấy cầu thủ")

    elif choice == "4":

        player_id = input("Nhập mã cầu thủ cần xóa: ")
        found_player = False

        for player in player_list:

            if player["ma_ct"] == player_id:

                found_player = True
                confirm_delete = input("Bạn có chắc muốn xóa? (y/n): ")

                if confirm_delete.lower() == "y":

                    player_list.remove(player)
                    print("Đã xóa cầu thủ")

                break
        if found_player == False:
            print("Không tìm thấy cầu thủ")

    elif choice == "5":

        search_keyword = input("Nhập mã hoặc tên cầu thủ: ").lower()
        search_results = []

        for player in player_list:

            if (
                search_keyword in player["ma_ct"].lower() or search_keyword in player["ten_ct"].lower()
            ):
                search_results.append(player)

        if len(search_results) > 0:

            print(f"Tìm thấy {len(search_results)} kết quả phù hợp:")
            print("{:<10}{:<25}{:<10}{:<12}{:<12}{:<12}{:<12}".format(
                "Mã CT", "Tên cầu thủ", "Số trận", "Bàn thắng", "Kiến tạo", "Điểm", "Danh hiệu"
            ))

            for player in search_results:
                print("{:<10}{:<25}{:<10}{:<12}{:<12}{:<12}{:<12}".format(
                    player["ma_ct"], player["ten_ct"], player["so_tran"],
                    player["ban_thang"], player["kien_tao"],
                    player["diem_thanh_tich"], player["danh_hieu"]
                ))
        else:
            print("Không tìm thấy cầu thủ")

    elif choice == "6":

        print("1. Sắp xếp theo điểm thành tích giảm dần")
        print("2. Sắp xếp theo bàn thắng giảm dần")

        sort_choice = input("Nhập lựa chọn: ")
        sorted_list = player_list.copy()

        if sort_choice == "1":

            for i in range(len(sorted_list) - 1):
                for j in range(len(sorted_list) - i - 1):
                    if sorted_list[j]["diem_thanh_tich"] < sorted_list[j + 1]["diem_thanh_tich"]:
                        sorted_list[j], sorted_list[j + 1] = sorted_list[j + 1], sorted_list[j]

            print("\nDanh sách sau khi sắp xếp theo điểm thành tích giảm dần:")

            print("{:<10}{:<25}{:<10}{:<12}{:<12}{:<12}{:<12}".format(
                "Mã CT", "Tên cầu thủ", "Số trận", "Bàn thắng", "Kiến tạo", "Điểm", "Danh hiệu"
            ))

            for player in sorted_list:
                print("{:<10}{:<25}{:<10}{:<12}{:<12}{:<12}{:<12}".format(
                    player["ma_ct"], player["ten_ct"], player["so_tran"],player["ban_thang"], player["kien_tao"],player["diem_thanh_tich"], player["danh_hieu"]
                ))

        elif sort_choice == "2":

            for i in range(len(sorted_list) - 1):
                for j in range(len(sorted_list) - i - 1):
                    if sorted_list[j]["ban_thang"] < sorted_list[j + 1]["ban_thang"]:
                        sorted_list[j], sorted_list[j + 1] = sorted_list[j + 1], sorted_list[j]

            print("Danh sách sau khi sắp xếp theo bàn thắng giảm dần:")

            print("{:<10}{:<25}{:<10}{:<12}{:<12}{:<12}{:<12}".format(
                "Mã CT", "Tên cầu thủ", "Số trận", "Bàn thắng", "Kiến tạo", "Điểm", "Danh hiệu"
            ))

            for player in sorted_list:
                print("{:<10}{:<25}{:<10}{:<12}{:<12}{:<12}{:<12}".format(
                    player["ma_ct"], player["ten_ct"], player["so_tran"],player["ban_thang"], player["kien_tao"],player["diem_thanh_tich"], player["danh_hieu"]
                ))
        else:
            print("Lựa chọn không hợp lệ")

    elif choice == "7":
        gold_count = 0
        silver_count = 0
        bronze_count = 0

        for player in player_list:

            if player["danh_hieu"] == "Vàng":
                gold_count += 1
            elif player["danh_hieu"] == "Bạc":
                silver_count += 1
            else:
                bronze_count += 1

        print("Số cầu thủ đạt danh hiệu Vàng:", gold_count)
        print("Số cầu thủ đạt danh hiệu Bạc:", silver_count)
        print("Số cầu thủ đạt danh hiệu Đồng:", bronze_count)

    elif choice == "8":
        gold_count = 0
        silver_count = 0
        bronze_count = 0

        for player in player_list:

            if player["danh_hieu"] == "Vàng":
                gold_count += 1
            elif player["danh_hieu"] == "Bạc":
                silver_count += 1
            else:
                bronze_count += 1

        print("\n===== THỐNG KÊ =====")
        print("Vàng:", gold_count)
        print("Bạc:", silver_count)
        print("Đồng:", bronze_count)

    elif choice == "9":
        if len(player_list) == 0:
            print("Danh sách cầu thủ rỗng")
        else:
            highest_player = player_list[0]
            lowest_player = player_list[0]

            for player in player_list:

                if player["diem_thanh_tich"] > highest_player["diem_thanh_tich"]:
                    highest_player = player
                if player["diem_thanh_tich"] < lowest_player["diem_thanh_tich"]:
                    lowest_player = player

            print("\nCầu thủ có điểm thành tích cao nhất:")
            print(highest_player)

            print("\nCầu thủ có điểm thành tích thấp nhất:")
            print(lowest_player)

    elif choice == "0":
        print("Thoát chương trình thành công!")
        break
    else:
        print("Lựa chọn không hợp lệ")