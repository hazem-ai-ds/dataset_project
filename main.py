from datatool.datasets import Dataset,CSVDataset,APIDataset

ds1 = CSVDataset("students.csv")
ds2 = CSVDataset("students.csv")

ds1.rows = [{"name": "Ahmed", "age": 20}]
#ds2.rows = [{"name": "Ahmed", "age": 20}]
ds2.rows = [{"name": "Mona", "age": 22}]
print(ds1 == ds2)

if __name__ == "__main__":

    datasets = [
        CSVDataset("students.csv"),
        APIDataset("https://example.com/students")
    ]

    for ds in datasets:
        ds.load()
        print(ds)