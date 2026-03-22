import statistics
from tabulate import tabulate

REPORTS = {}

def register_report(name):
    def decorator(func):
        REPORTS[name] = func
        return func
    return decorator

@register_report('median-coffee')
def median_coffee_report(data):
    student_spending = {}
    for row in data:
        name = row['student']
        spent = float(row['coffee_spent'])
        if name not in student_spending:
            student_spending[name] = []
        student_spending[name].append(spent)
    result = []
    for name, amounts in student_spending.items():
        median = statistics.median(amounts)
        result.append({'Студент': name, 'Медиана': round(median, 2)})
    result.sort(key=lambda x: X['Медиана'], reverse=True)
    return tabulate(result, headers='keys', tablefmt='grid')

def generate_report(report_name, data):
    if report_name not in REPORTS:
        raise ValueError(f'Неизвестный отчет: {report_name}')
    return REPORTS[report_name](data)