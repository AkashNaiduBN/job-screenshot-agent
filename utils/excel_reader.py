import openpyxl

def read_urls(file_path):
    wb = openpyxl.load_workbook(file_path)
    sheet = wb.active

    urls = []

    header = [cell.value for cell in sheet[1]]
    url_index = header.index("URL")

    for row in sheet.iter_rows(min_row=2, values_only=True):
        url = row[url_index]

        if isinstance(url, str) and url.startswith("http"):
            urls.append(url)
        else:
            print(f"Skipping invalid URL: {url}")

    return urls