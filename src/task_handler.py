''' Module to create and check if task exists '''
import sys
from .conf_loader import APPNAME
from .exec_handler import execute
from .logs_handler import show_popup_error, show_popup_info

# schtasks /Query /TN "Nome da Tarefa"
# schtasks /Create /TN "MinhaTarefa" /TR "c:\script.bat" /SC DAILY /ST 09:00

class TaskCreationError(Exception):
    ''' Custon exeption to indicate when  '''

def check_task(task_name: str) -> bool:
    ''' Function to check a task '''
    show_popup_info(f'Verificando se a tarefa {task_name} está agendada...', False)
    result = execute('schtasks', '/Query', '/TN', task_name)
    return bool(result)

def create_task(task_name: str) -> None:
    ''' Function to create a task '''
    show_popup_info(f'Cadastrando {task_name} no gerenciador de tarefas...', False)
    result = execute('schtasks', '/Create', '/TN', task_name,
                    '/TR', sys.argv[0], '/SC', 'DAILY', '/ST', '09:00')
    if not result:
        show_popup_error(TaskCreationError, 'A tarefa não pode ser agendada!')
    show_popup_info(f'Tarefa {task_name} agendada com sucesso!', False)

def check_and_create_task_if_it_not_exists() -> None:
    ''' Main function to check and create task if not exists '''
    if not check_task(APPNAME):
        create_task(APPNAME)
