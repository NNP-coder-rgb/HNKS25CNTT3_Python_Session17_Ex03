# Khởi tạo kho lưu trữ dữ liệu toàn cục
teams_list = []
match_schedule = []


def input_teams():
    """Nhận danh sách đội tuyển từ bàn phím, làm sạch dữ liệu và lọc trùng.

    Trả về:
        list: Danh sách tên các đội tuyển đã chuẩn hóa (viết hoa, không trùng).
    """
    print("\n--- NHẬP DANH SÁCH ---")
    input_str = input("Nhập các đội (cách nhau bởi dấu phẩy): ")

    if not input_str.strip():
        print("Dữ liệu nhập vào trống!")
        return []

    # Cắt chuỗi bằng dấu phẩy
    raw_teams = input_str.split(",")
    unique_teams = []

    for team in raw_teams:
        cleaned_team = team.strip().upper()
        # Edge case: Bỏ qua chuỗi rỗng và bỏ qua nếu đội đó đã tồn tại
        if cleaned_team and (cleaned_team not in unique_teams):
            unique_teams.append(cleaned_team)

    print(f"Đã ghi nhận {len(unique_teams)} đội: {unique_teams}")
    return unique_teams


def generate_schedule(teams):
    """Tạo lịch thi đấu vòng tròn 1 lượt bằng 2 vòng lặp lồng nhau.

    Tham số:
        teams (list): Danh sách các đội thi đấu.
    Trả về:
        list: Danh sách các trận đấu dạng chuỗi 'Đội A vs Đội B'.
    """
    print("\n--- LỊCH THI ĐẤU VÒNG BẢNG ---")

    if len(teams) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return []

    schedule = []
    # Thuật toán vòng lặp lồng nhau tạo cặp đấu không trùng lại chính nó
    for i in range(len(teams)):
        for j in range(i + 1, len(teams)):
            schedule.append(f"{teams[i]} vs {teams[j]}")

    # In lịch thi đấu ra màn hình
    for index, match in enumerate(schedule, start=1):
        print(f"{index}. {match}")

    print(f"Tổng số trận đấu: {len(schedule)} trận.")
    return schedule


def generate_match_ids(schedule):
    """Sinh mã ID tự động cho trận đấu bằng F-String padding và cắt chuỗi.

    Mã ID có dạng: M[STT có padding 2 chữ số]-[3 ký tự Đội 1]-[3 ký tự Đội 2]

    Tham số:
        schedule (list): Danh sách lịch thi đấu hiện tại.
    """
    print("\n--- MÃ TRẬN ĐẤU (MATCH ID) ---")

    # Edge case: Kiểm tra nếu lịch thi đấu chưa được tạo (danh sách rỗng)
    if not schedule:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return

    for index, match in enumerate(schedule, start=1):
        # Tách ngược chuỗi 'TEAM A vs TEAM B' thành 2 đội
        team1, team2 = match.split(" vs ")

        # Cắt lấy 3 ký tự đầu. Nếu thiếu ký tự, tự động bù 'X' vào bên phải (<3)
        code_team1 = f"{team1[:3]:X<3}"
        code_team2 = f"{team2[:3]:X<3}"

        # Padding số thứ tự trận đấu thành 2 chữ số (ví dụ: 01, 02)
        match_id = f"M{index:02d}-{code_team1}-{code_team2}"

        print(f"Trận {index} ({match}) -> ID: {match_id}")


def main():
    """Hàm chạy chính điều khiển toàn bộ menu hệ thống."""
    global teams_list, match_schedule

    while True:
        print("\n================ ESPORTS MATCHMAKER ================")
        print("1. Nhập danh sách Đội tuyển")
        print("2. Tạo lịch thi đấu (Vòng lặp thuần)")
        print("3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)")
        print("4. Đóng hệ thống")
        print("====================================================")

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            teams_list = input_teams()
        elif choice == "2":
            match_schedule = generate_schedule(teams_list)
        elif choice == "3":
            generate_match_ids(match_schedule)
        elif choice == "4":
            print("\nHệ thống đã đóng. Tạm biệt!")
            break
        else:
            print("Chức năng không hợp lệ! Vui lòng chọn lại từ 1 đến 4.")


# Chạy chương trình
if __name__ == "__main__":
    main()
