import json

class JSONLoader:
    def load_to_tuples(self, file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        if not data:
            return [], []

        keys = list(data[0].keys())
        
        tuples_data = [tuple(item[key] for key in keys) for item in data]
        
        return tuples_data, keys