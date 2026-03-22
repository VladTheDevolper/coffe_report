from reports import REPORTS

def test_median_coffee_report():
    data = [
        {'student': 'Алексей Смирнов', 'coffee_spent': '450'},
        {'student': 'Алексей Смирнов', 'coffee_spent': '550'},
        {'student': 'Дарья Петрова', 'coffee_spent': '300'},
    ]
    result = REPORTS['median_coffee'](data)
    assert 'Алексей Смирнов' in result
    assert '500.0' in result
    assert 'Дарья Петрова' in result