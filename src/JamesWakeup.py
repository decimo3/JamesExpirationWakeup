''' Module to get information about an Excel file and send e-mails as alerts '''
import sys
import datetime
import pandas
from .conf_loader import CONFIGS
from .logs_handler import show_popup_info
from .init_banner import print_header_presentation
from .task_handler import check_and_create_task_if_it_not_exists
from .xlsx_viewer import get_dataframe_from_excel_file
from .mail_sender import EmailHandler

if __name__ == '__main__':
    print_header_presentation()
    check_and_create_task_if_it_not_exists()
    xlsx_path = str(CONFIGS.get('EXCEL_FILE', ''))
    sheet_name = str(CONFIGS.get('EXCEL_SHEET', ''))
    column_name = str(CONFIGS.get('EXCEL_COLUMN', ''))

    table = get_dataframe_from_excel_file(xlsx_path, sheet_name)
    table[column_name] = pandas.to_datetime(table[column_name])
    # Use a pandas Timestamp for comparisons so we don't compare datetime64[ns] with datetime.date
    term_ini = pandas.to_datetime(datetime.date.today())
    term_end = term_ini + datetime.timedelta(days=7)
    expired_df = table[table[column_name] <= term_ini]
    weekly_df = table[(table[column_name] > term_ini) & (table[column_name] <= term_end)]
    term_ini = term_end
    term_end = term_ini + datetime.timedelta(days=7)
    biweekly_df = table[(table[column_name] > term_ini) & (table[column_name] <= term_end)]
    term_ini = term_end
    term_end = term_ini + datetime.timedelta(days=14)
    monthly_df = table[(table[column_name] > term_ini) & (table[column_name] <= term_end)]

    subject = ''
    htmlbody = ''
    if not monthly_df.empty:
        pass

    if not biweekly_df.empty:
        subject = 'Testes dieletrico - Vencimentos da quinzena!'
        htmlbody = '<br>' + htmlbody
        htmlbody = biweekly_df.to_html(index=False).replace('\n', '').strip() + htmlbody
        htmlbody = '<h3>' + subject + '</h3>' + htmlbody
        show_popup_info(subject + '\n' + biweekly_df.to_markdown(index=False), False)

    if not weekly_df.empty:
        subject = 'Testes dieletrico - Vencimentos da semana!'
        htmlbody = '<br>' + htmlbody
        htmlbody = weekly_df.to_html(index=False).replace('\n', '').strip() + htmlbody
        htmlbody = '<h3>' + subject + '</h3>' + htmlbody
        show_popup_info(subject + '\n' + weekly_df.to_markdown(index=False), False)

    if not expired_df.empty:
        subject = 'Testes dieletrico - Violação de vencimento!'
        htmlbody = '<br>' + htmlbody
        htmlbody = expired_df.to_html(index=False).replace('\n', '').strip() + htmlbody
        htmlbody = '<h3>' + subject + '</h3>' + htmlbody
        show_popup_info(subject + '\n' + expired_df.to_markdown(index=False), False)

    if not subject:
        show_popup_info('Sem vencimentos para enviar hoje!', False)
        sys.exit(0)

    htmlbody += '<p>Esse alerta será enviado diáriamente até que seja atualizada a situação na planilha!</p>'

    server = str(CONFIGS.get('MAIL_SERVER', ''))
    port = int(str(CONFIGS.get('MAIL_PORT', '0')))
    username = str(CONFIGS.get('MAIL_USERNAME', ''))
    password = str(CONFIGS.get('MAIL_PASSWORD', ''))
    with EmailHandler(server, port, username, password) as mailer:
        receivers = str(CONFIGS.get('MAIL_RECEIVERS', '')).split(',')
        mailer.send_mail(receivers, subject, htmlbody)
    show_popup_info('Programa finalizado. Até a próxima verificação!', False)
