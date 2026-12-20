from worlds.gstla.game_data.loader import load_game_data
from worlds.gstla.gstla_types import ItemCategory
from worlds.gstla.names import ItemName
from worlds.gstla.test import GSTestBase


class TestGearScoring(GSTestBase):
    def test_all_relevant_gear_is_scored(self):
        game_data = load_game_data()
        for item in game_data.equipment.values():
            if item.category == ItemCategory.rusty_items or item.name == ItemName.Shamans_Rod:
                self.assertIsNone(item.score)
            else:
                self.assertIsNotNone(item.score)
