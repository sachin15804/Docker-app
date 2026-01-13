import os

def get_data():
    base_dir = os.path.dirname(__file__)   # backend/
    file_path = os.path.join(base_dir, 'names.txt')

    with open(file_path, 'r') as f:
        names = f.read().split()
        return names
