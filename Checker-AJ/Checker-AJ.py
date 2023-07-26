# Import libraries
import requests
from colorama import Fore, Back, Style

# Define constants for the base URLs of each platform
SNAPCHAT_URL = "https://www.snapchat.com/add/{}"
TIKTOK_URL = "https://www.tiktok.com/@{}"
YOUTUBE_URL = "https://www.youtube.com/{}/"
TWITTER_URL = "https://twitter.com/{}"
INSTAGRAM_URL = "https://www.instagram.com/{}/"

# Define a dictionary to map the platform numbers to the base URLs
PLATFORM_URLS = {1: SNAPCHAT_URL, 2: TIKTOK_URL, 3: YOUTUBE_URL, 4: TWITTER_URL, 5: INSTAGRAM_URL}

# Define the check_username_availability function
def check_username_availability(platform, username):
    # Set the URL for the username
    url = PLATFORM_URLS[platform].format(username)
    # Try to send a GET request to the URL and get the response status code
    try:
        response = requests.get(url)
        # If the status code is 404, the username is available
        if response.status_code == 404:
            return True
        # Otherwise, the username is taken
        else:
            return False
    # Handle any errors that may occur
    except requests.exceptions.RequestException as e:
        print("Error: " + str(e))
        return

# Define the main function
def main():
    # Print the welcome message
    print("""  
     ▄████████    ▄█    █▄       ▄████████  ▄████████    ▄█   ▄█▄    ▄████████    ▄████████ 
    ███    ███   ███    ███     ███    ███ ███    ███   ███ ▄███▀   ███    ███   ███    ███ 
    ███    █▀    ███    ███     ███    █▀  ███    █▀    ███▐██▀     ███    █▀    ███    ███ 
    ███         ▄███▄▄▄▄███▄▄  ▄███▄▄▄     ███         ▄█████▀     ▄███▄▄▄      ▄███▄▄▄▄██▀ 
    ███        ▀▀███▀▀▀▀███▀  ▀▀███▀▀▀     ███        ▀▀█████▄    ▀▀███▀▀▀     ▀▀███▀▀▀▀▀   
    ███    █▄    ███    ███     ███    █▄  ███    █▄    ███▐██▄     ███    █▄  ▀███████████ 
    ███    ███   ███    ███     ███    ███ ███    ███   ███ ▀███▄   ███    ███   ███    ███ 
    ████████▀    ███    █▀      ██████████ ████████▀    ███   ▀█▀   ██████████   ███    ███ 
                                                        ▀                        ███    ███ 
    ----------------------------------------by AJ------------------------------------------
    """)

    # Initialize the answer variable to 'Y'
    answer = 'Y'

    # Keep running the loop until the user enters 'N' for answer
    while answer == 'Y':
        # Print the platform options
        print("[1] " + Back.YELLOW + Fore.WHITE + "SNAPCHAT" + Style.RESET_ALL)
        print("[2] " + Back.BLACK + "TIKTOK" + Style.RESET_ALL)
        print("[3] " + Back.RED + "YOUTUBE" + Style.RESET_ALL)
        print("[4] " + Back.CYAN + "TWITTER" + Style.RESET_ALL)
        print("[5] " + Back.MAGENTA + "INSTAGRAM" + Style.RESET_ALL)

        # Get the platform and username from the user
        platform = int(input("Enter a number (1-5): "))
        username = input("Enter a username: ")

        # Call the check_username_availability function with the user input
        if check_username_availability(platform, username):
            print(Fore.GREEN + f"{username} is available" + Style.RESET_ALL)
        else:
            print(Fore.RED + f"{username} is taken" + Style.RESET_ALL)

        # Ask the user if they want to try again
        answer = input("Do you want to try again? (Y/N): ").upper()

    print("Goodbye!")

# Call the main function when the script is run
if __name__ == "__main__":
    main()