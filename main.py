import argparse
from utils import read_csv_file
from reports import generate_report

def main():
    parser = argparse.ArgumentParser(description='Генерация отчетов.')
    parser.add_argument('--files', nargs='+', required=True, help='Пути к CSV файлам.')
    parser.add_argument('--report', required=True, help='Название отчета.')
    args = parser.parse_args()

    try:
        data = read_csv_file(args.files)
        report_data = generate_report(args.report, data)
        print(report_data)
    except Exception as e:
        print(f'Ошибка: {e}')
        exit()

if __name__ == '__main__':
    main()