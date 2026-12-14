from typing import TYPE_CHECKING

from BaseClasses import Item
from worlds.generic.Rules import add_item_rule
from .game_data.coins import COIN_ID_OFFSET
from .game_data.loader import load_game_data
from .gstla_types import LocationRestriction, LocationType
from .items import GSTLAItem, ItemType
from .names import ItemName, LocationName

if TYPE_CHECKING:
    from .world import GSTLAWorld


class _RestrictionRule:
    summon_names = {summon.name for summon in load_game_data().summons.values()}

    def __init__(self, player: int, loc_restrictions: LocationRestriction):
        self.player = player
        self.loc_restrictions = loc_restrictions

    def __call__(self, item: Item) -> bool:
        if item.player != self.player or not isinstance(item, GSTLAItem):
            return True
        ret = True
        if self.loc_restrictions & LocationRestriction.NoMimic > 0:
            ret &= item.item_data.type != ItemType.Mimic
        if self.loc_restrictions & LocationRestriction.NoEmpty > 0:
            ret &= item.name != ItemName.Empty
        if self.loc_restrictions & LocationRestriction.NoSummon > 0:
            ret &= (
                item.item_data.type != ItemType.Character
                and item.item_data.type != ItemType.Mimic
                and item.name not in _RestrictionRule.summon_names
            )
        if self.loc_restrictions & LocationRestriction.NoMoney > 0:
            ret &= item.item_data.id < COIN_ID_OFFSET
        return ret


def set_item_rules(world: 'GSTLAWorld'):
    player = world.player
    game_data = load_game_data()
    characters: set[str] = {item.name for item in game_data.characters.values()}
    djinn: set[str] = {item.name for item in game_data.djinn.values()}

    for loc in game_data.locations_by_type[LocationType.Djinn]:
        add_item_rule(world.get_location(loc.name), lambda item: item.player == player and item.name in djinn)

    if world.options.shuffle_characters < 2:
        for loc in game_data.locations_by_type[LocationType.Character]:
            add_item_rule(
                world.get_location(loc.name),
                lambda item: item.player == player and item.name in characters,
            )
    else:
        add_item_rule(
            world.get_location(LocationName.Idejima_Jenna),
            lambda item: item.player == player and item.name in characters,
        )

    def is_gstla_item(item: Item) -> bool:
        return item.player == player and isinstance(item, GSTLAItem)

    # Starting character inventories can't handle remote items right now
    starter_items = [
        LocationName.Idejima_Shamans_Rod,
        LocationName.Idejima_Growth,
        LocationName.Idejima_Whirlwind,
        LocationName.Idejima_Mind_Read,
        LocationName.Kibombo_Douse_Drop,
        LocationName.Kibombo_Frost_Jewel,
        LocationName.Contigo_Catch_Beads,
        LocationName.Contigo_Carry_Stone,
        LocationName.Contigo_Lifting_Gem,
        LocationName.Contigo_Orb_of_Force,
    ]
    for starter_item in starter_items:
        add_item_rule(world.get_location(starter_item), is_gstla_item)

    for loc in [
        x.location_data
        for x in world.multiworld.get_locations(world.player)
        if x.location_data.type != LocationType.Event
    ]:
        if loc.restrictions > 0:
            add_item_rule(world.get_location(loc.name), _RestrictionRule(player, loc.restrictions))
