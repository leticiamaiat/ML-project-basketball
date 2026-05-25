import pandas as pd

def team_id_mapping():
    """
    Extracts data from a CSV file and returns team nicknames keyed by team ID.
    Args:
        file_path (str): The path to the CSV file containing team data.
    Returns:
        dict: A dictionary mapping team IDs to their corresponding team nicknames.
    """
    # Read the CSV file into a DataFrame
    df = pd.read_csv("./dataset/teams.csv")
    
    # Create a dictionary to map team IDs to team nicknames
    return dict(zip(df["TEAM_ID"], df["NICKNAME"]))
    