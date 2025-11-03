# JamesExpirationWakeup

Program for automatically sending reminders about the expiration of Personal Protective Equipment (PPE) listed in a spreadsheet.

The program checks the list and indicates dielectric tests with deadlines: expired, weekly, and bi-weekly. The alert will be issued every day as long as there is equipment meeting the criteria in the spreadsheet.

## Usage

Fill in the `config.ini` file with the requested information and run the program. It will perform the first check and schedule its execution for every day at 9:00 AM.

## Build

To build an executable, follow the steps below:

1. Check the installation and versions of the requirements:

    ```sh
    # Checks the Python installation and version
    # Version 3.14.0 or higher
    python --version
    # Checks the Pip installation and version
    # Version 25.2 or higher
    pip --version
    ```

    > The target operating system for this project is Windows.

2. It is recommended to create and activate the virtual environment to install the dependencies:

    ```sh
    # Creates the virtual environment
    python -m venv venv
    # Activates the virtual environment
    source venv/Scripts/activate
    # Installs the dependencies
    pip install -r requirements.txt
    ```

3. Use `PyInstaller` to create an executable:

    ```sh
    python -m PyInstaller -F -n JamesWakeup -i JamesWakeup.ico --hidden-import tabulate src/JamesWakeup.py
    ```

    > The executable will be saved in the `dist` folder, in the project's root directory.

## Uninstallation

The program does not have its own installer, but it registers in the Windows Task Manager. Removal must be done manually using the command below.

```sh
schtasks /Delete /TN JamesWakeup
```
