from __future__ import annotations

from enum import IntFlag, StrEnum
from typing import TYPE_CHECKING, NamedTuple

if TYPE_CHECKING:
    from collections.abc import Sequence


class MemoryDomain(StrEnum):
    EWRAM = 'EWRAM'
    ROM = 'ROM'


class MemoryRange(NamedTuple):
    """We can pass an instance of this directly into the BizHawk client"""

    address: int
    length: int  # in bytes
    domain: MemoryDomain

    def to_write(self, value: int) -> MemoryWrite:
        return MemoryWrite(self.address, value.to_bytes(self.length, 'little'), self.domain)


class MemoryWrite(NamedTuple):
    address: int
    data: bytes
    domain: MemoryDomain = MemoryDomain.EWRAM

    @classmethod
    def u16(cls, address: int, value: int) -> MemoryWrite:
        return cls(address, value.to_bytes(2, 'little'))


class FlagArray:
    """
    The full block of game flags as read by the bizhawk client every tick.

    The client reads the whole array once (via FLAG_ARRAY_RANGE), we put it in self._data,
    and we just check the flags we actually need directly.

    Example:
        "Doom Dragon Defeated" = is_set(0x778)
        "Collected Sol Blade Chest" = is_set(0xE02)
        (djinns are handled a bit different. See game_data/djinns.py)
    """

    def __init__(self, data: bytes) -> None:
        self._data = data

    def is_set(self, flag: int) -> bool:
        byte_idx, bit_idx = divmod(flag, 8)
        return bool(self._data[byte_idx] & (1 << bit_idx))


class GameState(NamedTuple):
    map_id: int
    entrance_id: int
    pending_item_id: int
    next_item_index: int
    flags: FlagArray

    @classmethod
    def from_read_result(cls, results: Sequence[bytes]) -> GameState:
        map_id, entrance_id, pending_item_id, next_item_index, flags = results
        return cls(
            map_id=int.from_bytes(map_id, 'little'),
            entrance_id=int.from_bytes(entrance_id, 'little'),
            pending_item_id=int.from_bytes(pending_item_id, 'little'),
            next_item_index=int.from_bytes(next_item_index, 'little'),
            flags=FlagArray(flags),
        )

    @property
    def is_in_game(self) -> bool:
        # Map ID 0x00 and 0x01 are Title Screen and Clear Data respectively, everything greater is safe
        return self.map_id > 0x01


class APFeatureFlag(IntFlag):
    """
    These are the AP-specific ROM flags starting at 0xFA0280.

    The plan here is to use 0xFA0280-0xFA0283 for these feature flags and 0xFA0284 to 0xFA028F for any other AP-specific
    data we might want to store.
    """

    BASIC_DJINN_DELIVERY = 1 << 0  # supports delivery of 46 djinns that aren't brought by characters
    FULL_DJINN_DELIVERY = 1 << 1  # let AP handle *all* djinns, including the ones brought by characters. Unused for now


FLAG_START = 0x40
FLAG_ARRAY_RANGE = MemoryRange(FLAG_START, 0x200, MemoryDomain.EWRAM)  # not sure if 0x200 is enough?

MAP_ID = MemoryRange(0x428, 2, MemoryDomain.EWRAM)
ENTRANCE_ID = MemoryRange(0x42A, 2, MemoryDomain.EWRAM)
AP_ITEM_SLOT = MemoryRange(0xA96, 2, MemoryDomain.EWRAM)
AP_ITEMS_RECEIVED = MemoryRange(0xA72, 2, MemoryDomain.EWRAM)  # two unused bytes in save data
GAME_STATE_READS: tuple[MemoryRange, ...] = (
    MAP_ID,
    ENTRANCE_ID,
    AP_ITEM_SLOT,
    AP_ITEMS_RECEIVED,
    FLAG_ARRAY_RANGE,
)

RECRUITMENT_ADDR = FLAG_START
CHARACTER_BLOCK_SIZE = 0x14C
CHARACTER_BLOCK_START = 0x520

IN_BATTLE_ADDR = 0x60
IN_BATTLE_BIT = 0x08

SYSTEM_EVENT_ADDR = 0x3016A
SYSTEM_EVENT_FIELD_DEATH = 0xFFFF

FORCE_ENCOUNTER_ADDR = 0x30164
PREVENT_FLEEING_ADDR = 0x48B

FIELD_DEATH_NARRATION_COUNT_ADDR = 0x3016C
FIELD_DEATH_SURVIVOR_COUNT_ADDR = 0x3016E
FIELD_DEATH_NARRATION_LIST_ADDR = 0x30170

HP_RATIO_OFFSET = 0x14
MAX_HP_OFFSET = 0x34
CURRENT_HP_OFFSET = 0x38

MAX_PP_RATIO_OFFSET = 0x16
MAX_PP_OFFSET = 0x36
CURRENT_PP_OFFSET = 0x3A
CHARACTER_STATUS_BYTE_OFFSET = 0x131  # 0 = none, 1 = poison, 2 = venom, ...

ROM_GAME_NAME = MemoryRange(0xA0, 0x12, MemoryDomain.ROM)
ROM_SLOT_NAME = MemoryRange(0xFFF000, 64, MemoryDomain.ROM)
# ROM_RANDO_FEATURE_FLAGS = MemoryRange(0xFA0200, X, MemoryDomain.ROM)  # unused until the rando rewrite is done
ROM_AP_FEATURE_FLAGS = MemoryRange(0xFA0280, 4, MemoryDomain.ROM)
AUTO_RUN_PATCH_ADDRESSES = (0x26361, 0x270A5, 0x279DD, 0x1007900)
