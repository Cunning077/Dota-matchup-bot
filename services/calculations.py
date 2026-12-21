from heroList import optimal_tags
import json

def calc_winrate(matchups):
    winrates = {}
    for matchup in matchups:
        winrate = matchup['wins'] / matchup['games_played']
        winrates[matchup['hero_id']] = 1 - winrate

    return winrates

def calc_avgs(packet):
    comb_winrates = {}
    for hero in packet:
        for matchup_id, winrate in packet[hero]['winrate'].items():
            comb_winrates.setdefault(matchup_id, []).append(winrate)

    return {
        hero: sum(rates) / len(rates)
        for hero, rates in comb_winrates.items()
    }

def find_bestPick(avgs):
    bottom_five = sorted(avgs.items(), key=lambda x: x[1], reverse=True)
    best_picks = []
    for hero, winrate in bottom_five:
        pick = {'hero': hero, 'winrate': winrate}
        best_picks.append(pick)
    return best_picks

def pop_tags(bestPicks, allies, required_tags):
    #the goal is to essentiall pop heros from best picks starting top to bottom on score who have tags 
    #that are already fullfiled
    optimal_tags_pack = optimal_tags.copy()
    with open('hero_tags.json', 'r') as file:
        hero_tags = json.load(file)
    for h_id in allies:
        for tag in hero_tags[str(h_id)]:
            if optimal_tags_pack.get(tag, 0) > 0:
                optimal_tags_pack[tag] -= 1
    passed_heros = 0 #once this gets to 3 we can return it 
    for pack in bestPicks.copy():
        if passed_heros == 3:
            break
        if any(tag in pack['tags'] for tag in required_tags[1]):
            bestPicks.remove(pack)
            continue
        if not any(tag in pack['tags'] for tag in required_tags[0]):
            bestPicks.remove(pack)
            continue
        if all(optimal_tags_pack.get(tag, 0) <= 0 
               for tag in pack['tags']):
            bestPicks.remove(pack)
            continue
        for tag in pack['tags']:
            optimal_tags_pack[tag] -= 1
        passed_heros += 1
    return bestPicks

        
