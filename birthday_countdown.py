"""
Birthday Countdown Script
Calculates the number of days remaining until three specific birthdays.
"""

from datetime import date

# =============================================================================
# CONFIGURATION: Define birth dates here (month, day)
# =============================================================================
MY_BIRTHDAY = (5, 1)         # May 1
DADS_BIRTHDAY = (7, 5)       # July 5
MOMS_BIRTHDAY = (5, 5)       # May 5


def get_days_until_birthday(birthday_month: int, birthday_day: int) -> int:
    """
    Calculate the number of days until a birthday.

    If the birthday has already occurred this year, calculates the days
    until the birthday in the next year.

    Args:
        birthday_month: The month of the birthday (1-12)
        birthday_day: The day of the birthday (1-31)

    Returns:
        Number of days until the next occurrence of the birthday
    """
    today = date.today()
    current_year = today.year

    # Create this year's birthday date
    birthday_this_year = date(current_year, birthday_month, birthday_day)

    # Check if the birthday has already passed this year
    if birthday_this_year < today:
        # Birthday passed, calculate for next year
        birthday_next_year = date(current_year + 1, birthday_month, birthday_day)
        days_remaining = (birthday_next_year - today).days
    else:
        # Birthday is still coming up this year
        days_remaining = (birthday_this_year - today).days

    return days_remaining


def display_countdown(person_name: str, birthday_month: int, birthday_day: int) -> None:
    """
    Display the countdown for a specific person's birthday.

    Args:
        person_name: The name to display (e.g., "My", "Dad's", "Mom's")
        birthday_month: The month of the birthday (1-12)
        birthday_day: The day of the birthday (1-31)
    """
    days = get_days_until_birthday(birthday_month, birthday_day)

    # Handle special case when birthday is today
    if days == 0:
        print(f"Today is {person_name} Birthday!")
    else:
        print(f"Days until {person_name} Birthday: {days} days")


def main():
    """
    Main function to calculate and display all birthday countdowns.
    """
    print("=" * 45)
    print("        BIRTHDAY COUNTDOWN CALCULATOR")
    print("=" * 45)
    print()

    # Display countdown for each birthday
    display_countdown("My", *MY_BIRTHDAY)
    display_countdown("Dad's", *DADS_BIRTHDAY)
    display_countdown("Mom's", *MOMS_BIRTHDAY)

    print()
    print("=" * 45)


if __name__ == "__main__":
    main()
