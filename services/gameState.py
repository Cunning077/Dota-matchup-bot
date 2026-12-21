class GameState:
    def __init__(self):
        self.game_time = None
        self.prev_time = 0
        self.player = {}
        self.allies = {}
        self.enemies = {}
        self.polling_pos = False
        self.secTick = False
        self.pending_updates = {}

    def convertRawGsi(self, gsi_data):
        self.game_time = gsi_data.get("map", {}).get("clock_time")
        if (self.game_time - self.prev_time) >= 1:
            self.secTick = True
            self.prev_time = self.game_time
        print(self.game_time)
        player = gsi_data.get('player', {})
        hero = gsi_data.get('hero', {})
        player_data = {
            'hero_id': hero.get('id'),
            'gold': player.get('gold', 0),
            'level': hero.get('level', 0),
            'abilities': {},
            'items': []
        }
        for ability in gsi_data.get("abilities", {}).values():
            player_data['abilities'][ability['name']] = ability['level']
        for item in gsi_data.get("items", {}).values():
            if item['name'] != 'empty':
                player_data['items'].append(item['name'])
        self.player = player_data
        if self.polling_pos:
            if self.game_time >= 100:
                print('det lanes')
                self.determine_lane()
                print(self.allies)
                print(self.enemies)
                self.polling_pos = False
                self.secTick = False
                self.pending_updates = {
                    'update_type': 'lanes_update',
                    'allies': self.allies,
                    'enemies': self.enemies
                }
            if self.secTick:
                allied_data, enemies_data = self.update_minimap(gsi_data)
                print(allied_data)
                print(enemies_data)
                self.track_lanes(allied_data, enemies_data)
                print(self.allies)
                print(self.enemies)
                print('----------')
        if not self.polling_pos and 30 <= self.game_time <= 35:
            team_name = player.get('team_name')
            if team_name == 'radiant':
                self.team_id = 2
                self.enemy_id = 3
            elif team_name == 'dire':
                self.team_id = 3
                self.enemy_id = 2 
            self.polling_pos = True
        if self.secTick:
            self.secTick = False


    def update_minimap(self, gsi_data):
        allied_data = {}
        enemies_data = {}
        #gonna return positon of everyone that can be seen
        for unit in gsi_data.get('minimap', {}).values():
            if unit.get('image') in (
                'minimap_herocircle',
                'minimap_herocircle_self'
            ):
                name = unit.get('unitname', '').removeprefix("npc_dota_hero_")
                hero_data = {
                    'x': unit['xpos'],
                    'y': unit['ypos'],
                    'yaw': unit['yaw'],
                    'vision': unit['visionrange']
                }
                allied_data[name] = hero_data
            elif unit.get('image') in (
                'minimap_enemyicon'
            ):
                name = unit.get('unitname', '').removeprefix("npc_dota_hero_")
                hero_data = {
                    'x': unit['xpos'],
                    'y': unit['ypos'],
                    'yaw': unit['yaw'],
                    'vision': unit['visionrange']
                }
                enemies_data[name] = hero_data
        return allied_data, enemies_data

    def track_lanes(self, ally_data, enemy_data):
        enemy_team = 3 if self.team_id == 2 else 2
        for data, storage, team in [
            (ally_data, self.allies, self.team_id),
            (enemy_data, self.enemies, enemy_team)
        ]:
            for hero, info in data.items():
                if hero not in storage:
                    storage[hero] = {}
                if "time_spent" not in storage[hero]:
                    storage[hero]['time_spent'] = {
                        'safelane': 0, 'midlane': 0, 'offlane': 0
                    }
                print(hero)
                lane = self.identify_lane(info['x'], info['y'], team)
                if lane is not None:
                    storage[hero]['time_spent'][lane] += 1

    def identify_lane(self, x, y, team):
        if 4000 <= x <= 8000 and -6000 <= y <= -2000:
            return 'safelane' if team == 2 else 'offlane'
        elif -8000 <= x <= -4000 and 1000 <= y <= 5000:
            return 'offlane' if team == 2 else 'safelane'
        elif (
            -2000 <= x <= 2000 
            and -2000 <= y <= 2000
            and abs(x - y) <= 700
        ):
            return 'midlane'
        print(x, y)
        return None

    def determine_lane(self):
        for team in [self.allies, self.enemies]:
            for hero, info in team.items():
                time_spent = info['time_spent']
                if sum(time_spent.values()) == 0:
                    continue
                lane = max(time_spent, key=time_spent.get)
                team[hero] = {'lane': lane}


game_state = GameState()
