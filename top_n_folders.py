"""
This script prompts for a Folding@Home team name and the number of top team users to display.

The script then
1. Looks up the team ID based on name
2. Gets the team users info based on the team ID
3. Prints the top n users' team rank, name, points, and work units completed
"""

import requests # type: ignore
import sys

MAIN_URL = "https://api2.foldingathome.org"
    
def main() -> None:
    # Prompt user for team name
    team: str = input("Folding@Home team name? ")

    # validate top_n value
    try:
        top_n: int = int(input("How many top users to display? "))
        if top_n < 0:
            raise ValueError
    except ValueError:
        sys.exit("Number of users must be a positive integer")

    try:
        # Lookup the team number
        team_id = get_team_id(team)

        # Get a list of top n team members
        top_n, team_users = get_team_users(team_id, top_n)
    except Exception as e:
        sys.exit(f"Error: {e}")

    # Display the top n users along with the WUs completed and score
    print(f"\nHere are the top {top_n} users for team {team}:")
    display_users(team_users)


def get_team_id(name: str) -> int:
    """
    Returns the team ID based on the specified team name
    """
    url: str = f"{MAIN_URL}/team/find"
    params: dict =  {"name": name}

    # call the API
    response: requests.Response = requests.get(url, params=params)

    # handle error
    if response.status_code == 404:
        raise Exception(f"Unable to find team with name: {name}.")
    elif response.status_code != 200:
        raise Exception(f"Error getting info for team: {name}.  Status code: {response.status_code}")

    # return the team ID
    response_json = response.json()
    return response_json["id"]

def get_team_users(team_id: int, top_n: int) -> tuple[int, list]:
    """
    Returns a list of the top n team users based on the team ID
    """
    url: str = f"{MAIN_URL}/team/{team_id}/members"

    # call the API 
    response: requests.Response = requests.get(url)

    # handle error
    if response.status_code != 200:
        raise Exception(f"Error getting user list for team ID: {team_id}. Status code: {response.status_code}")

    # verify there are results
    response_json = response.json()
    if response_json == []:
        raise Exception(f"No team members found for team ID: {team_id}.")

    # limit results based on lesser of team users or top_n
    user_count = len(response_json) - 1 # ignore header row
    actual_top_n = top_n
    if user_count < top_n:
        print(f"Note: Only the top {user_count} team users are available.")
        actual_top_n = user_count

    headers = response_json[0]
    return actual_top_n, [dict(zip(headers, row)) for row in response_json[1:actual_top_n+1]]
    
def display_users(top_users: list) -> None:
    """
    Displays each user's team rank, name, points, and work units completed
    """
    for i, user in enumerate(top_users):
        print(f"{i+1}. {user["name"]} - {user["score"]:,} points - {user["wus"]:,} work units")

if __name__ == "__main__":
    main()