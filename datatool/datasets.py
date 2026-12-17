from abc import ABC, abstractmethod

class Dataset(ABC):

    def __init__(self, source):
        self.source = source
        self.rows = []
    def __str__(self):
       return f"dataset({self.source} /{len(self.rows)}rows)"
    def __len__(self):
     return len(self.rows)


    @abstractmethod
    def load(self):
        pass