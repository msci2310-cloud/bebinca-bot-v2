import polars as pl
import os

class MenuManager:
    def __init__(self):
        # This finds the absolute path to your 'data' folder
        self.base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.csv_path = os.path.join(self.base_dir, "data", "menu.csv")

    def get_context_string(self):
        if os.path.exists(self.csv_path):
            try:
                df = pl.read_csv(self.csv_path)
                return df.write_csv()
            except Exception as e:
                return f"Error reading menu: {str(e)}"
        return f"Menu file not found at {self.csv_path}"

menu_manager = MenuManager()
