''' Module to handle sending e-mails '''
from types import TracebackType
from typing import Optional, Type
import smtplib
from email.mime.text import MIMEText
from .logs_handler import show_popup_debug, show_popup_info, show_popup_error

class EmailHandler:
    ''' Class to handle with email connection sending '''
    def __init__(
        self,
        server: str,
        port: int,
        email: str,
        password: str
        ) -> None:
        show_popup_debug('Tentando conectar com o servidor de e-mail...')
        show_popup_debug(f'Servidor: {server}, Porta: {port}')
        self.server = smtplib.SMTP_SSL(server, port)
        show_popup_debug('Conexão realizada com sucesso!')
        show_popup_debug('Autenticando conta do remetente do e-mail...')
        self.server.login(email, password)
        show_popup_debug('Autenticação realizada com sucesso!')
        self.email = email
    def __enter__(self) -> 'EmailHandler':
        return self
    def __exit__(
            self,
            exception_type: Optional[Type[Exception]],
            exception_value: Optional[Exception],
            traceback: Optional[TracebackType]
            ) -> Optional[bool]:
        if exception_type:
            exception_details = (
                ', '.join(exception_value.args)
                if exception_value and len(exception_value.args) > 0 else
                '')
            show_popup_error(exception_type, f'Ocorreu um erro: {exception_details}')
        self.server.quit()
        return False # Return True to suppress the exception
    def send_mail(
            self,
            receivers: str | list[str],
            subject: str,
            message: str
            ) -> None:
        ''' Function to send e-mails '''
        msg = MIMEText(message, 'html', 'utf-8')
        msg['Subject'] = subject
        msg['From'] = self.email
        msg['To'] = (
            ', '.join(receivers)
            if isinstance(receivers, list) else
            receivers
        )
        self.server.sendmail(
            from_addr = self.email,
            to_addrs = (
                receivers
                if isinstance(receivers, list) else
                [receivers]
            ),
            msg = msg.as_string())
        show_popup_info('E-mail enviado com sucesso!', False)
