from bs4 import BeautifulSoup
from bs4 import XMLParsedAsHTMLWarning
import requests
from heroList import herolist, hero_id
import json

def pullheros():
    url = 'https://api.opendota.com/api/heroes'
    response = requests.get(url)
    response.raise_for_status()
    print(response.json())

    return {
        hero['localized_name'].lower(): hero['id']
        for hero in response.json()
    }
    
def pullHeroData(hero):
    hero = hero.lower()
    if hero in herolist:
        hId = hero_id[hero] 
        url = f"https://api.opendota.com/api/heroes/{hId}/matchups"
        response = requests.get(url)
        response.raise_for_status()
        matchups = response.json()
        return matchups

def pullHeroWinRate(hero):
    response = requests.get(
        'https://api.opendota.com/api/heroStats',
        timeout=30
    )
    response.raise_for_status()
    heroes = response.json()
    win_rates = []
    for hero in heroes:
        picks = sum(
            hero.get(f"{rank}_pick",0)
            for rank in range(1, 9)
        )
        wins = sum(
            hero.get(f'{rank}_win', 0)
            for rank in range(1,9)
        )
        win_rates[hero['id']] = wins / picks if picks else 0.5
    return win_rates
        
def pullHeroDataWithId(hero):
    url = f"https://api.opendota.com/api/heroes/{hero}/matchups"
    response = requests.get(url)
    response.raise_for_status()
    matchups = response.json()
    return matchups


sql_pull_explorer = """
    SELECT
        match_id, radiant_win, radiant_team, dire_team, duration 
    FROM public_matches
    WHERE game_mode = 22
        AND lobby_type = 7
        AND duration >= 600
    ORDER BY match_id DESC
    LIMIT 10000;
"""

def pull_10k_matches():
    response = requests.get(
        'https://api.opendota.com/api/explorer',
        params={'sql': sql_pull_explorer},
        timeout=60
    )
    response.raise_for_status()
    matches = response.json()['rows']
    return matches

def getTags():
    response = requests.get(
        'https://api.opendota.com/api/heroStats',
        timeout=30
    )
    response.raise_for_status()
    heroes = response.json()
    tags = {}
    for hero in heroes:
        tags[hero['id']] = hero['roles']
    return tags

def pull_basicHeroData():
    response = requests.get(
        'https://api.opendota.com/api/heroStats',
        timeout=30
    )
    response.raise_for_status()
    heroes = response.json()
    formatted = {
        hero['id']: {
            'id': hero['id'],
            'name': hero['localized_name'],
            'img': hero['img'],
        } for hero in heroes
    }
    return formatted

