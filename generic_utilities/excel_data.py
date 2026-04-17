from xlrd import *
def read_data_excel():
    wb=open_workbook(r"C:\Users\admin\PycharmProjects\PythonProject\Final_Mark\generic_utilities\mobile_data.xlsx")
    sheet=wb.sheet_by_name('Sheet1')
    row=sheet.row_values(1)
    mobile_number=row[0]
    return mobile_number