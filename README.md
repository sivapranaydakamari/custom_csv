# Custom CSV Reader and Writer in Python

## 📌 Project Overview

This project implements a **custom CSV (Comma-Separated Values) reader and writer from scratch in Python**, without relying on Python’s built-in `csv` module for parsing logic. The goal is to understand the **low-level mechanics of CSV parsing and serialization**, including correct handling of complex edge cases commonly found in real-world datasets.

The project also benchmarks the custom implementation against Python’s standard `csv.reader` and `csv.writer` to analyze performance differences.

---

## 🎯 Objectives

- Build a CSV reader using **manual character-by-character parsing**
- Correctly handle quoted fields, escaped quotes, and embedded newlines
- Implement a standards-compliant CSV writer
- Stream data row-by-row without loading the entire file into memory
- Benchmark custom implementation against Python’s built-in CSV module

---

## 📂 Project Structure

```bash
custom_csv_project/
│
├── custom_csv.py 
├── benchmark.py 
├── test.csv 
├── README.md 
```

---

## ⚙️ Setup Instructions

### Prerequisites

- Python **3.8 or higher**
- No third-party libraries required

### Running the Project

```bash
python benchmark.py
```

---

## Usage Examples
## Custom CSV Reader

```bash
from custom_csv import CustomCsvReader

reader = CustomCsvReader("test.csv")

for row in reader:
    print(row)

reader.close()
```
### Supported Features
- Comma-delimited fields
- Fields enclosed in double quotes
- Escaped quotes ("" → ")
- Newlines inside quoted fields
- Streaming row-by-row iteration

## Custom CSV Writer

```bash
from custom_csv import CustomCsvWriter

data = [
    ["Name", "Age", "Comment"],
    ["Alice", "23", "Hello, world"],
    ["Bob", "30", 'He said "Hi"']
]

writer = CustomCsvWriter("output.csv")
writer.writerows(data)
writer.close()
```
### Writer Behavior
- Automatically quotes fields containing commas, quotes, or newlines
- Escapes double quotes according to CSV rules
- Produces CSV files readable by standard CSV tools

---

## Benchmark Analysis
| Implementation | Read Speed | Write Speed |
| -------------- | ---------- | ----------- |
| Built-in CSV   | Very Fast  | Very Fast   |
| Custom CSV     | Slower     | Moderate    |

### Observations
- Python’s built-in CSV module is significantly faster because it is implemented in optimized C
- The custom implementation is written in pure Python, prioritizing correctness and clarity

---

## Conclusion
This project demonstrates a strong understanding of Python file I/O, iterators, string parsing, and performance benchmarking. While Python’s built-in csv module should be preferred for production systems, implementing a custom CSV parser provides valuable insight into how data ingestion systems work internally.