from pathlib import Path

def calculate_salary_stats(file_path): # Функція аналізує файл і повертає загальну та середню зарплату
    try: # блок обробки помилок
        file_path = Path(file_path) #шлях до файлу

        with open(file_path, 'r', encoding='utf-8') as file: # безпечне відкриття файлу на читання
            total=0.0
            count=0

            for line in file: #цикл для читання кожного рядка
                line=line.strip() # прибирає пробіли та \n
                if not line: # пропускає порожні рядки
                    continue
           
                try:
                    name, salary=line.split(',') #розділяє ім’я і зарплату за комою

                    if not name.strip() or not salary.strip():
                        raise ValueError("Порожнє ім'я або зарплата")
                    
                    total += float(salary) # додає зарплату до суми
                    count += 1 # додає зарплату до суми

                except ValueError as e:
                    print(f"Некоректний рядок: {line}. Помилка: {e}")
                    return (0, 0)

        if count == 0: #у файлі немає правильних рядків
            return (0, 0) # повертає нульові значення

        average = total / count #обчислює середнє
        return total, average

    except FileNotFoundError:
        print(f"Файл '{file_path}' не знайдено.") # файл відсутній
        return (0, 0) # повертає нульові значення
    
    except UnicodeDecodeError:
        print("Помилка кодування файлу.")
        return (0, 0)
    
    except OSError as e:
        print(f"Помилка читання файлу: {e}")
        return (0, 0)
    
if __name__=="__main__":
    total,average = calculate_salary_stats(Path(__file__).parent / 'salary.txt')
    print(f'Sum:{total},avg:{average}')