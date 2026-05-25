description = ''
video_hashtags = []
choice = ""

while choice != 5:
    print('''
+===================================================+
|         HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK          |
+===================================================+
| 1. Nhập và phân tích thông tin video              |
| 2. Chuẩn hóa tên tài khoản                        |
| 3. Kiểm tra tính hợp lệ của hashtag               |
| 4. Tìm kiếm và thay thế từ khóa                   |
| 5. Thoát chương trình                             |
+===================================================+
''')

    choice = int(input("Mời bạn chọn chức năng (1-5): ")).strip()

    if choice == 1:
        username = input('Tên tài khoản: ').strip()

        if username == '':
            print('Tên tài khoản không được rỗng\n')
            continue

        title = input('Tiêu đề video: ').strip()

        description = input('Mô tả video: ').strip()

        if description == '':
            print('Mô tả video không được rỗng\n')
            continue

        hashtags = input('Nhập hashtag (cách nhau dấu phẩy): ')
            
        title = title.title()

        hashtag_list = []

        for item in hashtags.split(','):
            item = item.strip()

            if item != '':
                hashtag_list.append(item)

        video_hashtags = hashtag_list

        description_length = 0
        for char in description:
            description_length += 1

        word_count = 0
        for word in description.split():
            word_count += 1

        hashtag_count = 0
        for tag in video_hashtags:
            hashtag_count += 1

        print('\n===== BÁO CÁO =====')
        print(f'Tên tài khoản: {username}')
        print(f'Tiêu đề: {title}')
        print(f'Mô tả: {description}')
        print(f'Độ dài mô tả: {description_length}')
        print(f'Số từ: {word_count}')
        print(f'Danh sách hashtag: {video_hashtags}')
        print(f'Số lượng hashtag: {hashtag_count}')
        print(f'Mô tả chữ thường: {description.lower()}')
        print(f'Mô tả chữ hoa: {description.upper()}')

    elif choice == 2:
        username = input('Nhập tài khoản: ').strip()
        if username == '':
            print('Tên tài khoản không được rỗng\n')

        else:
            original = username
            username = username.lower()
            if username[0] != "@":
                username = "@" + username

            print(f'Ban đầu: {original}')
            print(f"Sau chuẩn hóa: {username}")

    elif choice == 3:
        hashtag = input('Nhập hashtag: ').strip()
        if hashtag == '':
            print('Hashtag không được rỗng\n')

        elif hashtag[0] != '#':
            print('Hashtag phải bắt đầu bằng #\n')
        
        elif '' in hashtag:
            print('Hashtag không được chứa khoảng trắng\n')

        else:
            valid = True
            for char in hashtag[1:]:
                if not ('a' <= char <= 'z' or 'A' <= char <= 'Z' or '0' <= char <= '9' or char == '_'):
                    valid = False

            if valid:
                video_hashtags.append(hashtag)
                print('Hashtag hợp lệ')
                print(video_hashtags)

            else:
                print('Hashtag chứa ký tự không hợp lệ')
            print()

    elif choice == 4:
        if description == '':
            print('Chưa có mô tả video\n')
            
        else:
            keyword = input('Từ khóa cần tìm: ')
            new_keyword = input('Từ thay thế: ')
            count = 0
            for word in description.split():
                if word == keyword:
                    count += 1

            if count == 0:
                print('Không tìm thấy từ khóa\n')

            else:
                description = (description.replace(keyword,new_keyword))
                print(f'Mô tả mới: {description}')
                print(f'Số lần xuất hiện: {count}')
    
    else:
        print("Lựa chọn không hợp lệ\n")

print("Thoát chương trình")