import pandas as pd
from typing import Dict

class DataBase:
    df: pd.DataFrame
    df_columns: list
    
    def __init__(self, path: str):
        self.df = pd.read_csv(path).iloc[:, -3:]
        self.df_columns = self.df.columns.tolist()

    def _filter_rows(self, column_identifier, value: str) -> pd.DataFrame:
        if isinstance(column_identifier, str):
            column_name = column_identifier

        elif isinstance(column_identifier, int):
            if 0 <= column_identifier <= len(self.df_columns):
                column_name = self.df_columns[column_identifier]
            else:
                raise IndexError(f"Column index {column_identifier} is invalid. Index should be between 0 and {len(self.df_columns) - 1}.")
            
        else:
            raise TypeError("Input should be either an integer (index) or a string (name).")
        
        if column_name not in self.df_columns:
            raise KeyError(f"Column name {column_name} is not found in columns.")
        
        return self.df[self.df[column_name] == value]
    
    def get_yes_by_column_name(self, column_name: str) -> pd.DataFrame:
        return self._filter_rows(column_name, "Evet")
    
    def get_yes_by_column_index(self, column_index: int) -> pd.DataFrame:
        return self._filter_rows(column_index, "Evet")
    
    def get_no_by_column_name(self, column_name: str) -> pd.DataFrame:
        return self._filter_rows(column_name, "Hayır")
    
    def get_no_by_column_index(self, column_index: int) -> pd.DataFrame:
        return self._filter_rows(column_index, "Hayır")
    
    def getGenderRates(self, data: pd.DataFrame) -> Dict:
        girl_count = 0
        boy_count = 0
        for i, person_gender in enumerate(data[self.df_columns[0]]):
            if person_gender == "Kız":
                girl_count += 1
            elif person_gender == "Erkek":
                boy_count += 1
            else:
                print(f"Person {i} is undefined: {person_gender}")

        return {"Kız" : girl_count/len(data),
                "Erkek" : boy_count/len(data),
                "Attendee" : len(data)}

    

'''
db = DataBase("database.csv")
wangted = db.get_yes_by_column_name(1)
print(wangted)
print(db.getGenderRates(wangted))
'''