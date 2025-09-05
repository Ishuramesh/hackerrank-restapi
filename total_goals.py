import requests

def get_total_goals(team, year):
    total_goals = 0
    
    # Check goals as home team
    page = 1
    while True:
        url = f"https://jsonmock.hackerrank.com/api/football_matches?year={year}&team1={team}&page={page}"
        res = requests.get(url).json()
        
        for match in res['data']:
            total_goals += int(match['team1goals'])
        
        if page >= res['total_pages']:
            break
        page += 1

    # Check goals as away team
    page = 1
    while True:
        url = f"https://jsonmock.hackerrank.com/api/football_matches?year={year}&team2={team}&page={page}"
        res = requests.get(url).json()
        
        for match in res['data']:
            total_goals += int(match['team2goals'])
        
        if page >= res['total_pages']:
            break
        page += 1
    
    return total_goals


# Example usage
if __name__ == "__main__":
    team = "Barcelona"
    year = 2011
    print(get_total_goals(team, year))
