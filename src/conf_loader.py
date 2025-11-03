''' Module that hold configurations and constants values '''
import os
import sys
from dotenv import dotenv_values

DEV_ENV = not getattr(sys, 'frozen', False)

APPNAME = (
    sys.argv[0].split('\\')[-1].replace('.exe','')
    if not DEV_ENV else
    sys.argv[0].split('\\')[-1].replace('.py','')
)

BASE_FOLDER = (
    os.path.dirname(sys.executable)
    if not DEV_ENV else
    os.path.dirname(os.path.abspath(__file__))
)

# Load configuration file
configuration_filepath = os.path.join(BASE_FOLDER, APPNAME + '.conf')
CONFIGS = dotenv_values(configuration_filepath)
