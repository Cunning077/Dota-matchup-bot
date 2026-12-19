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
    bottom_five = sorted(avgs.items(), key=lambda x: x[1], reverse=True)[:5]
    best_picks = []
    for hero, winrate in bottom_five:
        pick = {'hero': hero, 'winrate': winrate}
        best_picks.append(pick)
    return best_picks
