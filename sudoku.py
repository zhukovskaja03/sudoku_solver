def read_sudoku(filename):
    """Читает судоку из файла и возвращает 2D массив."""
    with open(filename, "r", encoding="utf-8") as file:
        return [[int(num) for num in line.strip().split()] for line in file if line.strip()]

def print_sudoku(board):
    """Вывод судоку в консоль."""
    for i, row in enumerate(board):
        if i % 3 == 0 and i != 0:
            print('-' * 21)
        row_str = " ".join(str(x) if x != 0 else "." for x in row)
        print(row_str[:5] + " | " + row_str[6:11] + " | " + row_str[12:])

def write_sudoku(filename, board):
    """Запись решенного судоку в файл."""
    with open(filename, "w", encoding="utf-8") as file:
        for i, row in enumerate(board):
            if i % 3 == 0 and i != 0:
                file.write('-' * 21 + '\n')
            row_str = " ".join(str(x) for x in row)
            file.write(row_str[:5] + " | " + row_str[6:11] + " | " + row_str[12:] + '\n')

def solve(board):
    """Основной алгоритм решения судоку"""

    # 1. Подготовка: создаем множества для быстрого поиска
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    empty_cells =[]

    # 2. Заполняем множества и собираем все нули
    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val != 0:
                rows[r].add(val)
                cols[c].add(val)
                boxes[(r // 3) * 3 + c // 3].add(val)
            else:
                empty_cells.append((r, c))

    # 3. Внутренняя рекурсивная функция
    def backtrack(index):
        if index == len(empty_cells):
            return True

        r, c = empty_cells[index]
        box_idx = (r // 3) * 3 + c // 3

        for val in range(1, 10):
            # Мгновенная проверка: есть ли уже такая цифра в строке, столбце или квадрате
            if val not in rows[r] and val not in cols[c] and val not in boxes[box_idx]:

                board[r][c] = val
                rows[r].add(val)
                cols[c].add(val)
                boxes[box_idx].add(val)

                if backtrack(index + 1):
                    return True

                board[r][c] = 0
                rows[r].remove(val)
                cols[c].remove(val)
                boxes[box_idx].remove(val)

        return False

    return backtrack(0)

# --- Запуск программы ---

input_file = "input1.txt"
output_file = "output.txt"

print("Исходное судоку:")
sudoku_board = read_sudoku(input_file)
print_sudoku(sudoku_board)
print("\nРешаем...\n")

# Функция solve меняет массив напрямую и возвращает True, если смогла решить
if solve(sudoku_board):
    print("Судоку успешно решено! Результат:")
    print_sudoku(sudoku_board)
    write_sudoku(output_file, sudoku_board)
    print(f"\nОтвет также сохранен в файл: {output_file}")
else:
    print("Impossible. Это судоку не имеет решения.")
    with open(output_file, 'w', encoding="utf-8") as f:
        f.write('А тут ничегошеньки( Решения нет.')