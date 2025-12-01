import os

def save_statistics(winner, size):
    filename = "statistics.txt"
    
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as file:
            lines = file.readlines()
    else:
        lines = []
    
    if winner == "Ничья":
        new_record = f"Ничья | Размер поля: {size}x{size}"
    else:
        new_record = f"Победитель: {winner} | Размер поля: {size}x{size}"
    
    lines.append(new_record)
    
    with open(filename, 'w', encoding='utf-8') as file:
        file.writelines(lines)
    
    print(f"Статистика сохранена в файл: {filename}")

def print_field(field):
    print()
    for row in field:
        for cell in row:
            print(f"{cell:>3}", end=" ")
        print()

def make_move(field, row, col, player_symbol):
    if 0 <= row < len(field) and 0 <= col < len(field[0]):
        if field[row][col] not in ['X', 'O']:
            field[row][col] = player_symbol
            return True
        else:
            print("Эта ячейка уже занята.")
            return False
    else:
        print("Неверные координаты.")
        return False

def check_win(field, player):
    size = len(field)
    
    for i in range(size):
        if all(field[i][j] == player for j in range(size)):
            return True
    
    for j in range(size):
        if all(field[i][j] == player for i in range(size)):
            return True
    
    if all(field[i][i] == player for i in range(size)):
        return True
    if all(field[i][size-1-i] == player for i in range(size)):
        return True
    
    return False

def is_board_full(field):
    return all(cell in ['X', 'O'] for row in field for cell in row)

def game_board():
    while True:
        try:
            size = int(input("Введите размер поля (от 3 до 9): "))
            if 3 <= size <= 9:
                break
            else:
                print("Размер должен быть от 3 до 9.")
        except ValueError:
            print("Введите целое число.")
    
    field = []
    counter = 1
    for i in range(size):
        row = []
        for j in range(size):
            row.append(str(counter))
            counter += 1
        field.append(row)
    
    current_player = "X"
    moves_count = 0
    max_moves = size * size
    
    while moves_count < max_moves:
        print(f"Текущее поле (игрок {current_player}):")
        print_field(field)
        
        try:
            move = int(input(f"Игрок {current_player}, выберите номер ячейки: "))
            
            row = (move - 1) // size
            col = (move - 1) % size
            
            if make_move(field, row, col, current_player):
                moves_count += 1
                
                if check_win(field, current_player):
                    print_field(field)
                    print(f"Игрок {current_player} победил.")
                    save_statistics(current_player, size)
                    break
                
                if moves_count == max_moves:
                    print_field(field)
                    print("Ничья.")
                    save_statistics("Ничья", size)
                    break
                
                current_player = "O" if current_player == "X" else "X"
        
        except ValueError:
            print("Пожалуйста, введите число.")
        except KeyboardInterrupt:
            print("Игра завершена.")
            break
game_board()