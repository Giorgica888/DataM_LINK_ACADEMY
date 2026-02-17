class Log:
    def __init__(self, creation_date : str, max_temp : float, min_temp : float):
        self.creation_date = creation_date
        self.max_temp = max_temp
        self.min_temp = min_temp
    
    def __str__(self):
        return f"This Log has these information associated with it:\
            {self.creation_date} ,MAX {self.max_temp} ,MIN {self.min_temp}"