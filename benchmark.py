import csv
import timeit
import random
import string
from custom_csv import CustomCsvReader, CustomCsvWriter

TEST_FILE = "test.csv"
ROWS = 10_000
COLS = 5


def generate_csv(file_path, rows=ROWS, cols=COLS):
    """
    Generate a synthetic CSV file for benchmarking.
    """
    with open(file_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for _ in range(rows):
            row = [
                "".join(
                    random.choices(
                        string.ascii_letters + ' ,"\\n', k=10
                    )
                )
                for _ in range(cols)
            ]
            writer.writerow(row)



def benchmark_builtin_reader():
    with open(TEST_FILE, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for _ in reader:
            pass


def benchmark_custom_reader():
    reader = CustomCsvReader(TEST_FILE)
    for _ in reader:
        pass
    reader.close()


def benchmark_builtin_writer():
    with open("builtin_out.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for _ in range(ROWS):
            writer.writerow(["data"] * COLS)


def benchmark_custom_writer():
    writer = CustomCsvWriter("custom_out.csv")
    for _ in range(ROWS):
        writer.writerow(["data"] * COLS)
    writer.close()



if __name__ == "__main__":
    print("Generating test.csv...")
    generate_csv(TEST_FILE)

    print("Running benchmarks...\n")

    time_builtin_read = timeit.timeit(
        benchmark_builtin_reader, number=3
    )
    time_custom_read = timeit.timeit(
        benchmark_custom_reader, number=3
    )

    time_builtin_write = timeit.timeit(
        benchmark_builtin_writer, number=3
    )
    time_custom_write = timeit.timeit(
        benchmark_custom_writer, number=3
    )

    print(f"Built-in CSV Reader: {time_builtin_read:.4f} sec")
    print(f"Custom CSV Reader : {time_custom_read:.4f} sec\n")

    print(f"Built-in CSV Writer: {time_builtin_write:.4f} sec")
    print(f"Custom CSV Writer : {time_custom_write:.4f} sec")
