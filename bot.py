"""
WARNING:

Please make sure you install the bot dependencies with `pip install --upgrade -r requirements.txt`
in order to get all the dependencies on your Python environment.

Also, if you are using PyCharm or another IDE, make sure that you use the SAME Python interpreter
as your IDE.

If you get an error like:
```
ModuleNotFoundError: No module named 'botcity'
```

This means that you are likely using a different Python interpreter than the one used to install the dependencies.
To fix this, you can either:
- Use the same interpreter as your IDE and install your bot with `pip install --upgrade -r requirements.txt`
- Use the same interpreter as the one used to install the bot (`pip install --upgrade -r requirements.txt`)

Please refer to the documentation for more information at
https://documentation.botcity.dev/tutorials/python-automations/desktop/
"""

# Import for the Desktop Bot
from botcity.core import DesktopBot
from pathlib import Path
from botcity.plugins.csv import BotCSVPlugin
import random


# Import for integration with BotCity Maestro SDK
from botcity.maestro import *

# Disable errors if we are not connected to Maestro
BotMaestroSDK.RAISE_NOT_CONNECTED = False

def main():
    # Runner passes the server url, the id of the task being executed,
    # the access token and the parameters that this task receives (when applicable).
    maestro = BotMaestroSDK.from_sys_args()
    ## Fetch the BotExecution with details from the task, including parameters
    execution = maestro.get_execution()

    print(f"Task ID is: {execution.task_id}")
    print(f"Task Parameters are: {execution.parameters}")
    desktop = Path.home() / "Desktop"
    caminho = desktop / "BotCity" / "bot-fakturama"

    
    planilha = BotCSVPlugin()
    dados = planilha.read(rf"{caminho}\resources\produtos\items.csv").as_list()
    

    bot = DesktopBot()
    
    # Implement here your logic...
    bot.execute(fr"{caminho}\Fakturama2.exe")
    #Esperar o programa abrir
    bot.wait(10000)
    
    for item in dados:
        
        # Searching for element 'new_product'
        if not bot.find("new_product", matching=0.97, waiting_time=10000):
            not_found("new_product")
        bot.click()
        
        # Searching for element 'item_number'
        if not bot.find("item_number", matching=0.97, waiting_time=10000):
            not_found("item_number")
            
        # Campo: itemnr
        bot.click_relative(134, 7)
        bot.paste(item[1])
        bot.tab()

        # Campo: name 
        bot.paste(item[2])
        bot.tab()

        # Campo: category 
        bot.paste(item[3])
        bot.tab()

        # Campo: GTIN 
        bot.paste(item[4])
        bot.tab()

        # Campo: supcode
        bot.paste(item[5])
        bot.tab()

        # Campo: description 
        bot.paste(item[6])
        bot.tab()

        # Campo: price 
        bot.control_a()
        bot.paste(item[7])
        bot.tab()

        # Campo: costprice
        bot.control_a()
        bot.paste(item[8])
        bot.tab()

        # Pulando campos intermediários da tela
        bot.tab()
        bot.tab()

        # Campo: quantity
        bot.control_a()
        bot.paste(item[14])

        # Searching for element 'select_picture'
        if not bot.find("select_picture", matching=0.97, waiting_time=10000):
            not_found("select_picture")
        bot.click()
    
        bot.paste(fr"{caminho}\resources\produtos\imagens_produtos\{item[13]}")
        bot.enter()

        # Searching for element 'save'
        if not bot.find("save", matching=0.97, waiting_time=10000):
            not_found("save")
        bot.click()
    
    bot.alt_f4()

    
    # Uncomment to mark this task as finished on BotMaestro
    # maestro.finish_task(
    #     task_id=execution.task_id,
    #     status=AutomationTaskFinishStatus.SUCCESS,
    #     message="Task Finished OK.",
    #     total_items=0,
    #     processed_items=0,
    #     failed_items=0
    # )

def not_found(label):
    print(f"Element not found: {label}")


if __name__ == '__main__':
    main()