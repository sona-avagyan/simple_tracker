class Tracker:
    def __init__(self):
        self.count = 0
        self.file_path = "simple_tracker/data.txt"

    def increment(self):
        self.count+=1
    
    def save_to_file(self):
        with open(self.file_path, "w") as f:
            f.write(str(self.count))
    
    def __str__(self):
        return f"Current count: {self.count}"
    
    def reset(self):
        self.count = 0
