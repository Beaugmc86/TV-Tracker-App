#******************************************************************************
# Author:           Beau McClain
# Assignment:       Assignment 01
# Date:             10/07/2025
# Description:      This program wil ask the user for the name of a TV show
#                   they are watching, the number of episodes in the season,
#                   how many episodes they have watched, and the length per
#                   episode in minutes. The program will then calculate both
#                   the percentage completed for each season and total time
#                   watched converted to hours and minutes.
# Revisions:        A01.1 - initial assignment
#                   A02.1 - second submission for assignment 2, refactored to
#                           include functions and docstrings as detailed in 
#                           the APD.
#                   A03.1 - third submission for assignment 3, refactored to
#                           include constants, while loops, if-statements, and
#                           input validation.
#                   A03.2 - Updated assignment 3 submission to include
#                           validitation of episodes watched to be less than
#                           or equal to the number of episodes in that season
#                           and pass the argument season_eps to 
#                           the function get_eps_watched.
#                   A04.1 - Added an option to print all shows, all show
#                           information will be stored in lists.
#******************************************************************************
ADD_SHOW = 1
PRINT_SHOW_LIST = 2
QUIT = 3

def main():
    show_list = []
    szn_eps_list = []
    eps_watched_list = []
    ep_length_list = []
    percent_watched = 0.0
    hours = 0
    mins = 0    
    count = 0
    menu_choice = 0
    total_percent_watched = 0.0


    print_welcome()
    print_menu()

    menu_choice = get_menu_choice()
    while menu_choice != QUIT:
        if menu_choice == ADD_SHOW:
            show_list.append(get_show())
            szn_eps_list.append(get_season_eps())
            eps_watched_list.append(get_eps_watched(szn_eps_list[count]))
            ep_length_list.append(get_ep_length())
            percent_watched = calc_percent_watched(eps_watched_list[count],
                                                   szn_eps_list[count])
            hours = calc_total_hours(eps_watched_list[count],
                                     ep_length_list[count])
            mins = calc_mins_rem(eps_watched_list[count],
                                 ep_length_list[count])
            print_results(percent_watched, show_list[count], hours, mins)
            count += 1
        elif menu_choice == PRINT_SHOW_LIST:
            print_show_list(show_list, szn_eps_list, eps_watched_list,
                            ep_length_list)
        print_menu()
        menu_choice = get_menu_choice()

    if count == 0:
        print("\nNo shows were entered.")
    else:
        total_percent_watched = calc_total_percent_watched(szn_eps_list,
                                                        eps_watched_list)
        print_total_percent_watched(count, total_percent_watched)

    print_goodbye()


def get_menu_choice():
    """
    Get menu_choice 1, 2, or 3
    :param none
    :return menu_choice, int
    """
    menu_choice = int(input("Enter a menu choice: "))
    while menu_choice != 1 and menu_choice != 2 and menu_choice !=3:
      print("Invalid menu choice. Enter 1, 2, or 3.")
      menu_choice = int(input("Enter a menu choice: "))
    return menu_choice


def get_show():
    """
    Prompt user for TV show name
    :param none
    :return tv_show, the TV show input by user, str
    """
    tv_show = input("Enter TV show name: ")
    while len(tv_show) == 0:
        print("Invalid name. Enter at least one character.")
        tv_show = input("Enter TV show name: ")
    return tv_show


def get_season_eps():
    """
    Prompt user for number of episodes in the season
    :param none
    :return num_eps_season, the number of episodes input by user, int
    """
    num_eps_season = int(input("Enter number of episodes in the season: "))
    while num_eps_season <= 0:
          print("Invalid number. Enter a number greater than 0.")
          num_eps_season = int(input("Enter number of episodes in the "
          + "season: "))
    return num_eps_season


def get_eps_watched(season_eps):
    """
    Prompt user for number of episodes watched
    :param season_eps, number of episodes in a season, int
    :return eps_watched, number of episodes watched input by user, int
    """
    eps_watched = int(input("Enter number of episodes watched: "))
    while eps_watched < 0 or eps_watched > season_eps:
        print("Invalid number. Enter a number greater than or equal to 0 "
              + "\nand less than or equal to the number of episodes in a "
              + "season.")
        eps_watched = int(input("Enter number of episodes watched: "))
    return eps_watched


def get_ep_length():
    """
    Prompt user for episode length
    :param none
    :return ep_length, length of episodes input by user, int
    """
    ep_length = int(input("Enter length of episodes in minutes: "))
    while ep_length < 0:
        print("Invalid number. Enter a number greater than or equal to 0.")
        ep_length = int(input("Enter length of episodes in minutes: "))
    return ep_length


def calc_percent_watched(watched_eps, season_eps):
    """
    Calculate percent of season watched
    :param watched_eps, number of episodes watched, int
    :param season_eps, number of episodes in the season, int
    :return percent_watched, float
    """
    percent_watched = (watched_eps / season_eps) * 100
    return percent_watched


def calc_total_hours(watched_eps, ep_length):
    """
    Calculate total hours of show watched
    :param watched_eps, number of episodes watched, int
    :param ep_length, length of episodes in mins, int
    :return total_hours, int
    """
    total_hours = (watched_eps * ep_length) // 60
    return total_hours


def calc_mins_rem(watched_eps, ep_length):
    """
    Calculate mins remaining after hours calculated.
    :param watched_eps, number of episodes watched, int
    :param ep_length, length of episodes in mins, int
    :return mins_rem, int
    """
    mins_rem = (watched_eps * ep_length) % 60
    return mins_rem


def calc_total_percent_watched(total_eps_list, total_watched_list):
    """
    Calculate total percent watched of all shows
    :param total_eps_list, total episodes of all shows, int
    :param total_watched_list, total episodes watched across all shows, int
    :return percent, float
    """
    episodes = 0
    watched = 0
    percent = 0.0
    i = 0
    while i < len(total_eps_list):
        episodes += total_eps_list[i]
        watched += total_watched_list[i]
        i += 1
    percent = watched / episodes * 100
    return percent


def print_welcome():
    """
    Print welcome message
    :param none
    :return none
    """
    print("TV Tracker App")


def print_menu():
    """
    Print menu
    :param none
    :param none
    """
    print("\n1. Add a show")
    print("2. Print show list")
    print("3. Quit\n")


def print_results(percent_watched, show, hours, mins):
    """
    Print results message
    :param percent_watched, percent of total season watched, float
    :param show, tv show name, str
    :param hours, total hours watched, int
    :param mins, total mins remaining after hours, int
    :return none
    """
    if hours == 1 and mins == 1:
        print(f"\nYou have watched {percent_watched:.2f}% of {show} for "
              + f"{hours} hour and {mins} minute.")
    elif hours == 1 and mins != 1:
        print(f"\nYou have watched {percent_watched:.2f}% of {show} for "
              + f"{hours} hour and {mins} minutes.")
    else:
        print(f"\nYou have watched {percent_watched:.2f}% of {show} for "
        + f"{hours} hours and {mins} minutes.")


def print_total_percent_watched(count, total_percent_watched):
    """
    Print total percent watched for all shows
    :param show count, all shows entered by user
    :param total_percent_watched, float
    :return none
    """
    if count == 0:
        print("No shows entered.")
    elif count == 1:
        print(f"You have entered {count} show and watched "
        + f"{total_percent_watched:.2f}% of your catalog.")
    else:
        print(f"You have entered {count} shows and watched "
        + f"{total_percent_watched:.2f}% of your catalog.")


def print_show_list(show_list, szn_eps_list, eps_watched_list,
                    ep_length_list):
    """
    Print a formatted list of all shows entered, including:
    - Season episodes
    - Episodes watched
    - Total time watched (hours and minutes)
    - Percent of season watched
    :param show_list: list of TV show names
    :param szn_eps_list: list of total episodes per show
    :param eps_watched_list: list of episodes watched per show
    :param ep_length_list: list of episode lengths in minutes
    :return: none
    """
    i = 0
    hours = 0
    mins = 0
    percent = 0.0
    if len(show_list) == 0:
        print("\nNo shows were entered.")
    else:
        print(f"\n{'TV Show':<18} {'Season Eps':<12} {'Eps Watched':<13} "
              + f"{'Total Time':<15} {'% Complete':<10}")
        print(f"{'-'*18} {'-'*12} {'-'*13} {'-'*15} {'-'*10}")

    while i < len(show_list):
        hours = (eps_watched_list[i] * ep_length_list[i]) // 60
        mins = (eps_watched_list[i] * ep_length_list[i]) % 60
        percent = calc_percent_watched(eps_watched_list[i], szn_eps_list[i])

        hr_text = "hr" if hours == 1 else "hrs"
        min_text = "min" if mins == 1 else "mins"
        total_time_str = f"{hours} {hr_text} {mins} {min_text}"
        total_time_formatted = f"{total_time_str:<15}"

        print(f"{show_list[i]:<18} {szn_eps_list[i]:<12} "
            + f"{eps_watched_list[i]:<13} "
            + f"{total_time_formatted} "
            + f"{percent:>9.2f}%")
        i += 1


def print_goodbye():
    """
    Print goodbye message
    :param none
    :return none
    """
    print("\nEnjoy the show!")


main()