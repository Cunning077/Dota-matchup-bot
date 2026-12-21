#This is run every week to refresh hero synergys as day to day this shouldnt change to much

from pullData import pull_10k_matches, getTags , pullheros, pull_basicHeroData
import services.pairsData as services
import json

def get_hero_synergys():
    matches = pull_10k_matches()
    hero_counts, win_rates = services.count_heros(matches)

    pair_wins, pair_games = services.sort_winning_pairs(matches)
    pair_win_rates = {
        pair: pair_wins[pair] / games
        for pair, games in pair_games.items()
    }
    results = {}        
    for pair, pwr in pair_win_rates.items():
        hero_a, hero_b = pair
        expected = (
            win_rates[hero_a] + win_rates[hero_b]
        ) / 2
        synergy = pwr - expected
        results[f"{hero_a},{hero_b}"] = {
            'synergy': round(synergy, 4)
        }
        with open('hero_synergy.json', 'w') as file:
            json.dump(results, file, indent=4)


def get_hero_tags():
    tags = getTags()
    with open('hero_tags.json', 'w') as file:
        json.dump(tags, file, indent=4)

def get_hero_id():
    formatted = pullheros()
    print(formatted)

def get_basicInfo():
    formatted = pull_basicHeroData()
    with open('basic_info.json', 'w') as file:
        json.dump(formatted, file, indent=4)

get_basicInfo()

