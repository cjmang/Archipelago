from dataclasses import dataclass
from typing import Annotated, NamedTuple, Self

from worlds.gstla.options import GSTLAOptions

# class Flag:
#    def __init__(self, width: int):
#        self.width = width  # in bits


class BitWidth(NamedTuple):
    width: int


BoolFlag = Annotated[int, BitWidth(1)]


@dataclass(frozen=True, kw_only=True)
class RandoSettings:
    """
    first byte:
    item-shuffle - 2 bit, value 2 or 3
    omit - 2 bit, value 1, 2, 3
    gs-1items - 1 bit, value 0 or 1
    show-items - 1 bit, value 0 or 1
    no-learning - 1 bit, value 0 or 1
    class-stats - 1 bit, value 0 or 1

    2nd byte:
    equip-shuffle - 1 bit, value 0 or 1
    equip-cost - 1 bit, value 0 or 1
    equip-stats - 1 bit, value 0 or 1
    # equip-sort - 1 bit, value 0 or 1  # not supported, make weaker equipment appear earlier, part of progression fix
    equip-unleash - 1 bit, value 0 or 1
    equip-effect - 1 bit, value 0 or 1
    equip-curse - 1 bit, value 0 or 1
    psynergy-power - 1 bit, value 0 or 1

    3rd byte:
    djinn-shuffle - 1 bit, value 0 or 1 # rando only needs it to know if they are randomized, not how
    djinn-stats - 1 bit, value 0 or 1
    djinn-power - 1 bit, value 0 or 1
    djinn-aoe - 1 bit, value 0 or 1
    djinn-scale - 1 bit, value 0 or 1
    summon-cost - 1 bit, value 0 or 1
    summon-power - 1 bit, value 0 or 1
    # summon-sort - 1 bit, value 0 or 1  # not supported, make cheaper summons appear earlier

    TODO: 4th+ bytes
    """

    item_shuffle: Annotated[int, BitWidth(2)]
    omit_locations: Annotated[int, BitWidth(2)]
    gs1_items: BoolFlag
    show_items: BoolFlag
    no_learning: BoolFlag
    class_stats: BoolFlag

    equip_shuffle: BoolFlag
    equip_cost: BoolFlag
    equip_stats: BoolFlag
    equip_sort: BoolFlag = 0  # not supported, make weaker equipment appear earlier, part of progression fix
    equip_unleash: BoolFlag
    equip_effect: BoolFlag
    equip_curse: BoolFlag
    psynergy_power: BoolFlag

    djinn_shuffle: BoolFlag  # rando only needs it to know if they are randomized, not how
    djinn_stats: BoolFlag
    djinn_power: BoolFlag
    djinn_aoe: BoolFlag
    djinn_scale: BoolFlag
    summon_cost: BoolFlag
    summon_power: BoolFlag
    summon_sort: BoolFlag = 0    # not supported, make cheaper summons appear earlier

    char_stats: Annotated[int, BitWidth(2)]
    char_element: Annotated[int, BitWidth(2)]
    psynergy_cost: BoolFlag
    psynergy_aoe: BoolFlag
    enemypsy_power: BoolFlag
    enemypsy_aoe: BoolFlag

    class_psynergy: Annotated[int, BitWidth(3)]
    class_levels: Annotated[int, BitWidth(2)]
    qol_cutscenes: BoolFlag = 1
    qol_tickets: BoolFlag
    qol_fastship: BoolFlag = 1


    @classmethod
    def from_options(cls, options: GSTLAOptions) -> Self:
        # TODO: Or rather use some proper mapping? Maybe save option class on fields directly?
        return cls(
            item_shuffle=options.item_shuffle.value,
            omit_locations=options.omit_locations.value,
            gs1_items=options.add_elvenshirt_clericsring.value,
            show_items=options.show_items_outside_chest.value,
            no_learning=options.no_util_psynergy_from_classes.value,
            class_stats=options.randomize_class_stat_boosts.value,
        )
