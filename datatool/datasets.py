from abc import ABC, abstractmethod
import csv
import requests
class Dataset(ABC):

    def __init__(self, source):
        self.source = source
        self.rows = []
    def __str__(self):
       return f"Dataset({self.source} ,{len(self.rows)}rows)"
    def __len__(self):
     return len(self.rows)

    def __eq__(self, other):
       return self.source == other.source and self.rows == other.rows
    
    def __add__(self, other):
        return self.source + other.source
    @abstractmethod
    def load(self):
       pass


class CSVDataset(Dataset):
   def __init__(self, source):
      super().__init__(source)

   def load(self):
      with open(self.source,"r",encoding="utf-8") as f:
         reader = csv.DictReader(f)
         
         self.rows =list(reader)


class APIDataset(Dataset):

   def __init__(self, source):
      super().__init__(source)

   def load(self):

      response = requests.get(self.source,timeout=10)
      response.raise_for_status()
      data = response.json()
      self.rows = data


