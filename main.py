# requirements
# - display weekly money
# - add money on a monday
# - allow money to be taken away

import parts.tools as Tools
import parts.visuals as Visuals


def HelpQuery():
    print(f"""
{Visuals.DisplayMessage("positive", False, "Help menu")}
Welcome to the help menu. Below are all the commands that are currently available in this version.

help [h]

remove [r]
    Moves you to the money removal menu.
    This is where you enter how much you've spent.

save [s] -s
    Allows you to interact with money saved.

    -s
        If passed, the saved money will be shown.
    
    flagless
        If no flags are passed, you'll be prompted to enter an amount of money you want to save.

{Visuals.DisplayMessage("info", False, "To get back to the main finance menu, please rerun this program.")}
    """)


def RemoveQuery(zones):
    print(f"""
{Visuals.DisplayMessage("positive", False, "Removal menu")}
Welcome to the removal menu. Every day, make sure you've kept track of how much you have spent.
    """)

    safe = zones[0]
    warning = zones[1]
    critical = zones[2]

    deduct = float(input(Visuals.DisplayMessage("", True, "Please enter the amount you have spent")))
    Tools.RemoveMoney(deduct)

    print(f"\nThanks for the update! You now have £{Tools.Fround(Tools.GetMoney())} remaining.")
    next_zone = ""
    if Tools.GetMoney() > safe: zone = "safe"
    elif Tools.GetMoney() > warning: zone = "warning"
    elif Tools.GetMoney() > critical: zone = "critical"
    else: zone = "urgent"
    print(Visuals.DisplayMessage("alert", False, f"Heads up ! \tYour next zone is the {zone} zone.\n"))


def SaveQuery(query):

    if len(query.split()) == 1:
        # default save menu
        print(f"""
{Visuals.DisplayMessage("positive", False, "Save menu")}
Welcome to the saving menu. 
Whenever you like, make a bet for how much you think you can save this week, and when you make the save, record it here.
It's advised you only do this once a week. This save gets recorded the same as any other removal.
            """)
        
        deduct = float(input(Visuals.DisplayMessage("", True, "Please enter the amount you want to save")))
    
        Tools.RemoveMoney(deduct)
        Tools.UpdateSavedMoney(deduct)
    
        print(f"\nGood job saving money! You now have £{Tools.Fround(Tools.GetMoney())} remaining.")

    else:
        flag = query.split()[1]

        if flag == "-s":
            # show money
            print(f"\nYou have saved £{Tools.Fround(Tools.GetSavedMoney())} so far.")

        else:
            print("The provided flag isn't recognised. Refer to the help menu for valid flags.")


if __name__ == "__main__":

    while True:
        standing_order, extra = 50.0, 61.5
        safe, warning, critical = 80, 61.5, 30
        zones = [safe, warning, critical]

        print("")

        # welcome message
        Tools.SetWeeklyMoney(standing_order, extra)
        if Tools.GetDay() == "Monday" and Tools.GetRuntimeStatus():
            print(Visuals.DisplayMessage("info", False, "It's a new week! Money has been set to your weekly maximum."))
        else:
            print(Visuals.DisplayMessage("info", False, "Welcome back!"))

        # message for money remaining
        print(f"\nYou currently have £{Tools.Fround(Tools.GetMoney())}.")
        if Tools.GetMoney() > safe:
            print("This puts you in the safe zone. Nice work!")
        elif Tools.GetMoney() > warning:
            print("This puts you in the warning zone. You're approaching your advised weekly budget, so be careful.")
        elif Tools.GetMoney() > critical:
            print("This puts you in the critical zone. Make future purchases only if completely necessary.")
        else:
            print("You've surpassed your critical limit. Please re-evaluate what you are spending your money on for next week.")

        # main menu query
        query = input(Visuals.DisplayMessage("query", True, "What would you like to do? [h for help]")).strip().lower()
        query_command = query.split()[0]
        match query_command:

            case "h":
                # help case short
                HelpQuery()

            case "help":
                # help case long
                HelpQuery()

            case "r":
                # remove money case short
                RemoveQuery(zones)

            case "remove":
                # remove money case long
                RemoveQuery(zones)

            case "s":
                # save case short
                SaveQuery(query)

            case "save":
                # save case long
                SaveQuery(query)

            case "exit":
                break
