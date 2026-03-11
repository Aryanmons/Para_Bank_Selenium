import xlrd

path = r'C:\Users\KIIT\Desktop\SELENIUM\para_pom\test_data\demo_testdata.xlsx'

def read_excel():

    workbook = xlrd.open_workbook(path)
    worksheet = workbook.sheet_by_name("Sheet1")

    rows = worksheet.get_rows()

    next(rows)

    data = {}

    for row in rows:
        key = row[0].value
        value = row[1].value
        data[key] = value

    return data