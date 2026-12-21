import json
from itertools import combinations

import pullData as pd
import services.calculations as calc
from heroList import hero_roles_synergy, roles_to_lane, hero_descriptions, roles_required_tags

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
    with open('hero_tags.json', 'r') as file:
        hero_tags = json.load(file)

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
        pack['tags'] = hero_tags[str(pack['hero'])]
        pack['description'] = hero_descriptions[str(pack['hero'])]


    lane = roles_to_lane[match_details['position']]
    required_tags = roles_required_tags[match_details['position']]
    for pack in bestPicks:
        role_suitability = hero_roles_synergy[pack['hero']][lane]
        pack['role-suitability'] = role_suitability
    for pack in bestPicks:
        score = (
            (pack['winrate'] * 0.4) +
            (pack['synergy'] * 0.4) +
            (pack['role-suitability'] * 0.2)
        )
        pack['score'] = score
    bestPicks.sort(key=lambda x: x['score'], reverse=True)
    sel_heroes = []
    sel_heroes.append(allies)
    sel_heroes.append(enemies)
    bestPicks = [
        pick for pick in bestPicks
        if pick['hero'] not in sel_heroes
    ]
    bestPicks = calc.pop_tags(bestPicks, allies, required_tags)   
    print(bestPicks)
    return bestPicks

        

   

