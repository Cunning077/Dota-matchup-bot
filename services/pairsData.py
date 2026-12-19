from itertools import chain, combinations
from collections import Counter

def count_heros(matches):
    pulled_matches_heros = Counter()
    pulled_matches_wins = Counter()
    for match in matches:
        pulled_matches_heros.update(match['dire_team'])
        pulled_matches_heros.update(match['radiant_team'])
        if match['radiant_win']:
            pulled_matches_wins.update(match['radiant_team'])
        else:
            pulled_matches_wins.update(match['dire_team'])
    win_rates = {
        hero: pulled_matches_wins[hero] / games
        for hero, games in pulled_matches_heros.items()
    }
    return pulled_matches_heros, win_rates

def sort_winning_pairs(matches):
    pulled_winning_pairs = []
    pair_wins = Counter()
    pair_games = Counter()
    for match in matches:
            radiant_team = match['radiant_team']
            dire_team = match['dire_team']
            radiant_pairs = list(
                combinations(sorted(radiant_team), 2)
            )
            dire_pairs = list(
                combinations(sorted(dire_team), 2)
            )
            pair_games.update(radiant_pairs)
            pair_games.update(dire_pairs)
            if match['radiant_win']:
                pair_wins.update(radiant_pairs)
            else:
                pair_wins.update(dire_pairs)
    return pair_wins, pair_games
