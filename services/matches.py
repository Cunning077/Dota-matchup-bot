import json
from itertools import combinations

import pullData as pd
import services.calculations as calc
from heroList import hero_roles_synergy, roles_to_lane

"""
match_details = {
    'allies': [23, 8],
    'enemies': [27, 20, 29],
    'position': 1 #carry, midlane, offlane, support, hs 
}
"""


def analyse_draft(match_details):
    print(match_details)
    print(match_details['position'])
    print(type(match_details['position']))
    allies = match_details['allies']
    enemies = match_details['enemies']
    packet = {}
    for e_hero in enemies:
        packet[e_hero] = {}
        matchups = pd.pullHeroDataWithId(e_hero)
        winrates = calc.calc_winrate(matchups)
        packet[e_hero]['winrate'] = winrates
    averages = calc.calc_avgs(packet)
    bestPicks = calc.find_bestPick(averages)

    with open('hero_synergy.json', 'r') as file:
        synergy_data = json.load(file)

    #for team synergy only allies looked this is done after heroes chosen from wins
    for pack in bestPicks:
        synergys = []
        for hero_id in allies:
            a, b = sorted((hero_id, pack['hero']))
            key = f"{a},{b}"
            synergy = synergy_data.get(key, {}).get('synergy', 0.0)
            synergys.append(synergy)
        tot_synergy = (
            sum(synergys) / len(synergys)
            if synergys else 0.0
        )
        pack['synergy'] = tot_synergy
    
    lane = roles_to_lane[match_details['position']]
    for pack in bestPicks:
        role_suitability = hero_roles_synergy[pack['hero']][lane]
        pack['role-suitability'] = role_suitability
    for pack in bestPicks:
        score = (
            (pack['winrate'] * 0.33) +
            (pack['synergy'] * 0.33) +
            (pack['role-suitability'] * 0.33)
        )
        pack['score'] = score
    bestPicks.sort(key=lambda x: x['score'], reverse=True)
    return bestPicks

        

   

