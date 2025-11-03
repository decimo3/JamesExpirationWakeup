''' Module to wrap calls to external programs '''
import subprocess
from .logs_handler import show_popup_error, show_popup_debug

def execute(*args: str) -> str:
    ''' Function to execute and return code and stdout '''
    if not args:
        show_popup_error(ValueError, 'Não foram passados argumentos para a função!')
    command = ' '.join(args)
    try:
        result = subprocess.run(
            args=command,
            capture_output=True,
            text=True,
            shell=False,
            check=True
            )
        show_popup_debug(result.stdout)
        return result.stdout
    except subprocess.CalledProcessError as e:
        show_popup_error(
            subprocess.CalledProcessError,
            e.stderr or f'O programa {args[0]} retornou com erro desconhecido!', False)
        return ''
    except FileNotFoundError as e:
        show_popup_error(
            subprocess.CalledProcessError,
            e.strerror or f'O sistema não pode encontrar o programa {args[0]}!', False)
        return ''
