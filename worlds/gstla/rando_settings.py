from dataclasses import dataclass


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
    """
    pass
