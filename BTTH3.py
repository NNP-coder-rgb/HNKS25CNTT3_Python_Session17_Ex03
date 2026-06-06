teams_list = []
match_schedule = []

while True:
    print("\n================ ESPORTS MATCHMAKER ================")
    print("1. Nhập danh sách Đội tuyển")
    print("2. Tạo lịch thi đấu (Không dùng import)")
    print("3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)")
    print("4. Đóng hệ thống")
    print("====================================================")
    
    choice = input("Chọn chức năng (1-4): ").strip()
    
    if choice == '1':
        print("\n--- NHẬP DANH SÁCH ---")
        input_str = input("Nhập các đội (cách nhau bởi dấu phẩy): ")
        
        if input_str.strip():
            raw_teams = input_str.split(',')
            cleaned_teams = [team.strip().upper() for team in raw_teams if team.strip()]
            
            teams_list = []
            for team in cleaned_teams:
                if team not in teams_list:
                    teams_list.append(team)
                    
            print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")
        else:
            print("Dữ liệu nhập vào trống!")
            
    elif choice == '2':
        print("\n--- LỊCH THI ĐẤU VÒNG BẢNG ---")
        
        if len(teams_list) < 2:
            print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
            match_schedule = []
        else:
            match_schedule = []
            for i in range(len(teams_list)):
                for j in range(i + 1, len(teams_list)):
                    match_schedule.append(f"{teams_list[i]} vs {teams_list[j]}")
            
            for index, match in enumerate(match_schedule, start=1):
                print(f"{index}. {match}")
            print(f"Tổng số trận đấu: {len(match_schedule)} trận.")
            
    elif choice == '3':
        if not match_schedule:
            print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        else:
            print("\n--- MÃ TRẬN ĐẤU (MATCH ID) ---")
            for index, match in enumerate(match_schedule, start=1):
                team1, team2 = match.split(' vs ')
                
                code_team1 = f"{team1[:3]:X<3}"
                code_team2 = f"{team2[:3]:X<3}"
                
                match_id = f"M{index:02d}-{code_team1}-{code_team2}"
                
                print(f"Trận {index} ({match}) -> ID: {match_id}")
                
    elif choice == '4':
        print("\nHệ thống đã đóng. Tạm biệt!")
        break
    else:
        print("Chức năng không hợp lệ! Vui lòng chọn lại từ 1 đến 4.")