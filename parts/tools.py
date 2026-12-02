import datetime
import sys

money_path = "store/money.txt"
saved_path = "store/saved.txt"

def Fround(num: float):
    # "financial round" that ensures a number is rounded to two digits and that those digits show

    new = round(num, 2)
    if new - round(new, 1) == 0:
        return str(new) + "0"

    return str(new)

    pass

def GetMoney():
    # get current week money

    with open(money_path, "r") as money:
        return float(money.readlines()[0])

    pass

def GetDay():
    # get current day, easier than doing all that datetime bs

    day = datetime.datetime.now().weekday()
    return ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"][day]

    pass

def GetRuntimeStatus():
    # returns true if running from startup

    is_startup = "--startup" in sys.argv
    if is_startup: 
        return True

    return False

    pass

def SetWeeklyMoney(base: float, extra: float):
    # set weekly money

    day = datetime.datetime.now().weekday()

    # Add a command line parameter to the startup shortcut (in its Properties box), e.g. --startup
    is_startup = "--startup" in sys.argv

    if is_startup and day == 0:
        with open(money_path, "w") as money:
            money.write(str(base + extra))

    pass

def SetWeeklyMoneyOverride(base: float, extra: float):
    # bypass day and startup requirement to test money functionality

    with open(money_path, "w") as money:
        money.write(str(base + extra))

    pass

def RemoveMoney(deduct: float):
    # remove money

    current = GetMoney()
    with open(money_path, "w") as money:
        money.write(str(current - deduct))

    pass

def GetSavedMoney():
    # get current week money

    with open(saved_path, "r") as saved:
        return float(saved.readlines()[0])

    pass

def UpdateSavedMoney(add: float):
    # sets the total amount of money saved

    current = GetSavedMoney()
    with open(saved_path, "w") as saved:
        saved.write(str(current - add))

    pass