import requests

def get_num_draws(year):
    draws = 0
    page = 1
    
    while True:
        url = f"https://jsonmock.hackerrank.com/api/football_matches?year={year}&page={page}"
        res = requests.get(url).json()
        
        for match in res['data']:
            if match['team1goals'] == match['team2goals']:
                draws += 1
        
        if page >= res['total_pages']:
            break
        page += 1
    
    return draws


# Example usage
if __name__ == "__main__":
    year = 2011
    print(get_num_draws(year))   # prints total draws in that year
