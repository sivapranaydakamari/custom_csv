class CustomCsvReader:
    def __init__(self, file_path):
        self.file = open(file_path, "r", encoding="utf-8")
        self.end_of_file = False

    def __iter__(self):
        return self

    def __next__(self):
        if self.end_of_file:
            raise StopIteration

        row = []
        field = ""
        inside_quotes = False

        while True:
            char = self.file.read(1)

            if char == "":
                self.end_of_file = True
                if field or row:
                    row.append(field)
                    return row
                raise StopIteration

            if char == '"':
                if inside_quotes:
                    next_char = self.file.read(1)
                    if next_char == '"':
                        field += '"'
                    else:
                        inside_quotes = False
                        if next_char == ",":
                            row.append(field)
                            field = ""
                        elif next_char in ["\n", "\r"]:
                            row.append(field)
                            return row
                        elif next_char == "":
                            row.append(field)
                            self.end_of_file = True
                            return row
                else:
                    inside_quotes = True

            elif char == "," and not inside_quotes:
                row.append(field)
                field = ""

            elif char in ["\n", "\r"] and not inside_quotes:
                row.append(field)
                return row

            else:
                field += char

    def close(self):
        self.file.close()


class CustomCsvWriter:
    def __init__(self, file_path):
        self.file = open(file_path, "w", encoding="utf-8", newline="")

    def quote_field(self, field):
        if any(c in field for c in [",", '"', "\n"]):
            field = field.replace('"', '""')
            return f'"{field}"'
        return field

    def writerow(self, row):
        quoted_row = [self.quote_field(str(f)) for f in row]
        self.file.write(",".join(quoted_row) + "\n")

    def writerows(self, rows):
        for row in rows:
            self.writerow(row)

    def close(self):
        self.file.close()
