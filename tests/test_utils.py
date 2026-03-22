import pytest
from utils import read_csv_file
import tempfile
import os

@pytest.fixture
def sample_csv():
    content = """student,date,coffee_spent,sleep_hours,study_hours,mood,exam
Алексей Смирнов,2024-06-01,450,4.5,12,норм,Математика
Дарья Петрова,2024-06-01,200,7.0,6,отл,Математика"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.csv') as f:
        f.write(content)
        f.flush()
        yield f.name
    os.unlink(f.name)

def test_read_csv_file(sample_csv):
    data = read_csv_file([sample_csv])
    assert len(data) == 2
    assert data[0]['student'] == 'Алексей Смирнов'
    assert data[1]['coffee_spent'] == '200'

def test_read_csv_files_file_not_found():
    with pytest.raises(FileNotFoundError):
        read_csv_file(['nonexistent.csv'])