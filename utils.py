import csv
import os

def read_csv_file(file_paths):
    data = []
    for file_path in file_paths:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f'Файл не найден: {file_path}')
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                data.append(row)
    return data