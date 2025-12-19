from typing import List, Dict
import csv
from pathlib import Path

class Series:
    def __init__(self, data: List):
        self._data = list(data)
    def to_numpy(self):
        return NDArray(self._data)

class NDArray:
    def __init__(self, arr):
        self._arr = list(arr)
    def astype(self, t):
        return NDArray([t(x) for x in self._arr])
    def __sub__(self, other):
        return NDArray([x - other for x in self._arr])
    def __truediv__(self, other):
        return NDArray([x / other for x in self._arr])
    def __getitem__(self, s):
        return self._arr[s]
    def __iter__(self):
        return iter(self._arr)
    def __repr__(self):
        return repr(self._arr)

class DataFrame:
    def __init__(self, data: Dict[str, List]):
        # data is dict of columns -> lists
        self._cols = list(data.keys())
        self._data = data
        self.columns = self._cols
        self.empty = len(next(iter(data.values()))) == 0 if data else True
    def to_csv(self, path, index=False):
        with open(path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(self._cols)
            rows = list(zip(*(self._data[c] for c in self._cols)))
            writer.writerows(rows)
    def __getitem__(self, key):
        return Series(self._data[key])

def read_csv(path: str) -> DataFrame:
    file = Path(path)
    if not file.exists():
        raise FileNotFoundError(path)
    with open(path, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        rows = list(reader)
        if not rows:
            return DataFrame({})
        cols = rows[0]
        data = {c: [] for c in cols}
        for r in rows[1:]:
            for c, v in zip(cols, r):
                data[c].append(v)
        return DataFrame(data)
