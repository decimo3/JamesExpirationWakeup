''' Module to get Pandas DataFrame from Excel file '''
import os
import pandas
import openpyxl
from .logs_handler import show_popup_error, show_popup_info

class WorkbookNotFoundError(Exception):
    ''' Custon Exception to tell that workbook could not be defined '''

def get_dataframe_from_excel_file(excel_path: str, sheet_name: str) -> pandas.DataFrame:
    ''' Function to get a DataFrame object from Excel file values '''
    if not os.path.exists(excel_path):
        show_popup_error(FileNotFoundError, 'O arquivo Excel não está acessível!')
    workbook = openpyxl.load_workbook(excel_path)
    if sheet_name not in workbook.sheetnames:
        show_popup_error(WorkbookNotFoundError, 'A planilha informada não foi encontrada!')
    worksheet = workbook[sheet_name]
    rows = worksheet.iter_rows(values_only = True)
    head = next(rows)
    body = list(rows)
    dataframe = pandas.DataFrame(data=body, columns=head)
    show_popup_info('Planilha carregada para a memória com sucesso!', False)
    return dataframe
