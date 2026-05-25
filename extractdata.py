import pandas as pd
import teamtoid

def extract_csv(file_path):
    # Read the CSV file
    df = pd.read_csv(file_path)
    
    # Convert the DataFrame to a list of dictionaries
    data_list = df.to_dict(orient='records')
    return data_list

if __name__ == "__main__":
    file_path = './dataset/games.csv' 
    extracted_data = extract_csv(file_path)
    team_id_mapping = teamtoid.team_id_mapping()
    
    a=1
    for item in extracted_data:
        print(f"Game Date: {item['GAME_DATE_EST']}")
        #print games with team names instead of team ids using the team_id_mapping 
        home_team_name = team_id_mapping.get(item['HOME_TEAM_ID'], 'Unknown')
        visitor_team_name = team_id_mapping.get(item['VISITOR_TEAM_ID'], 'Unknown')
        print(f"Game {item['GAME_ID']}:  {home_team_name} vs {visitor_team_name}")
    #print(extracted_data)