from .base import read_json


def load_enemy_mapping() -> dict[int, str]:
    """
    enemies.json ID -7 == ingame ID
    """
    raw_enemy_data = read_json('data/enemies.json')
    enemy_mapping: dict[int, str] = {}  # WIP, just the expected names pls

    for enemy, enemy_data in raw_enemy_data.items():
        # print(enemy, enemy_data, type(enemy_data))
        if len(enemy_data) > 1:
            print(f'{enemy} has more than one entry. Like Karst')
        enemy_data = enemy_data[0]
        enemy_mapping[enemy_data['id']] = enemy_data['name']

    return enemy_mapping
