from BaseClasses import Item
from BaseClasses import ItemClassification as IC
from typing import NamedTuple, Optional, Dict, Set
from .Constants.Names import item_names as itemname


class SMG2ItemData(NamedTuple):
    type: list[str]
    classification: IC
    item_id: int
    default_count: int = 1
    default_weight: int = 0

class SMG2Item(Item):
    game: str = "Super Mario Galaxy 2"

    def __init__(self, name: str, classification: IC, code: Optional[int], player: int):
        super(SMG2Item, self).__init__(name, classification, all_items_table[name].item_id, player)
        self.data = all_items_table[name] if name in all_items_table.keys() else None

# TODO Replace this item table
item_table: dict[str, SMG2ItemData] = {
  itemname.POWER: SMG2ItemData(["Power Stars"], IC.progression_deprioritized_skip_balancing, 0x03080000, 115),
  itemname.GRAND: SMG2ItemData(["Grand Stars", "Power Stars"], IC.progression, 0x03080001, 7),
  itemname.GREEN: SMG2ItemData(["Power Stars", "Green Stars"], IC.progression, 0x03080002, 120),
  itemname.STARBOARD: SMG2ItemData(["Star Board Item"], IC.useful, 0x02120000),
  # Comet Medals
}

filler_items: dict[str, SMG2ItemData] = {
    itemname.ONEUP: SMG2ItemData(["Filler Items"], IC.filler, 0x01100000, default_weight= 25),
    itemname.LIFEUP: SMG2ItemData(["Filler Items"], IC.filler, 0x01100001, default_weight= 25),
    itemname.STARBIT10: SMG2ItemData(["Filler Items"], IC.filler, 0x0110020A, default_weight= 20),
    itemname.STARBIT25: SMG2ItemData(["Filler Items"], IC.filler, 0x01100219, default_weight= 40),
    itemname.STARBIT50: SMG2ItemData(["Filler Items"], IC.filler, 0x01100232, default_weight= 200),
    itemname.STARBI100: SMG2ItemData(["Filler Items"], IC.filler, 0x01100264, default_weight= 10),
    itemname.COINS1: SMG2ItemData(["Filler Items"], IC.filler, 0x01100301, default_weight= 30),
    itemname.COINS5: SMG2ItemData(["Filler Items"], IC.filler, 0x01100305, default_weight= 40),
    itemname.COIN10: SMG2ItemData(["Filler Items"], IC.filler, 0x0110030A, default_weight= 20),
    itemname.COIN20: SMG2ItemData(["Filler Items"], IC.filler, 0x01100314, default_weight= 10),
}

yoshi_moves: dict[str, SMG2ItemData] = {
    itemname.YOSHI: SMG2ItemData(["Yoshi Move"], IC.progression, 0x03010000),
    itemname.YOSHIBLIMP: SMG2ItemData(["Yoshi Move"], IC.progression, 0x03010001),
    itemname.YOSHIPEPPER: SMG2ItemData(["Yoshi Move"], IC.progression, 0x03010002),
    itemname.YOSHIBULB: SMG2ItemData(["Yoshi Move"], IC.progression, 0x03010003),
    itemname.YOSHIFLOWER: SMG2ItemData(["Yoshi Move"], IC.progression, 0x003010004),
}

separate_jump: dict[str, SMG2ItemData] = {
    itemname.MARIODOUBLE: SMG2ItemData(["Mario Move"], (IC.progression | IC.trap), 0x03000000),
    itemname.MARIOTRIPLE: SMG2ItemData(["Mario Move"], IC.progression, 0x03000001),
}

prog_jumps: dict[str, SMG2ItemData] = {
    itemname.MARIOPROGJUMP: SMG2ItemData(["Mario Move"], IC.progression, 0x03000012, 2),
}

move_rando: dict[str, SMG2ItemData] = {
    itemname.MARIOSWIM:      SMG2ItemData(["Mario Move"], IC.progression, 0x03000008),
    itemname.MARIOLONG:      SMG2ItemData(["Mario Move"], IC.progression, 0x03000002),
    itemname.MARIOBACK:      SMG2ItemData(["Mario Move"], IC.progression, 0x03000003),
    itemname.MARIOSIDE:      SMG2ItemData(["Mario Move"], IC.progression, 0x03000004),
    itemname.MARIOCLIMB:     SMG2ItemData(["Mario Move"], IC.progression, 0x0300000F),
    itemname.MARIOPOUND:     SMG2ItemData(["Mario Move"], IC.progression, 0x03000006),
    itemname.MARIOWALL:      SMG2ItemData(["Mario Move"], IC.progression, 0x03000005),
    itemname.MARIOLEDGE:     SMG2ItemData(["Mario Move"], IC.progression, 0x03000009),
    itemname.MARIOSLIDE:     SMG2ItemData(["Mario Move"], IC.progression, 0x0300000A),
    itemname.MARIOSTARBALL:  SMG2ItemData(["Mario Move"], IC.progression, 0x0300000B),
    itemname.MARIOFLUZZ:     SMG2ItemData(["Mario Move"], IC.progression, 0x0300000C),
    itemname.MARIOSTARBIT:   SMG2ItemData(["Mario Move"], IC.progression, 0x03000011),
    itemname.MARIOAIRSPIN:   SMG2ItemData(["Mario Move"], IC.progression, 0x03000007),
}

move_rando_prog_jump: dict[str, SMG2ItemData] = {**move_rando, **prog_jumps}

move_rando_separate_jump: dict[str, SMG2ItemData] = {**move_rando, **separate_jump}

powerup_consumables: dict[str, SMG2ItemData] = {
    itemname.INVINCIBILITY: SMG2ItemData(["Consumable"], IC.useful, 0x01090001, default_weight= 5),
    itemname.FIREBALLFLO: SMG2ItemData(["Consumable"], IC.useful, 0x01090005, default_weight= 30),
    itemname.BEESHROOM: SMG2ItemData(["Consumable"], IC.useful, 0x01090003, default_weight= 10),
    itemname.SPRINGSHROOM: SMG2ItemData(["Consumable"], IC.useful, 0x01090002, default_weight= 15),
    itemname.BOOSHROOM: SMG2ItemData(["Consumable"], IC.useful, 0x01090004, default_weight= 10),
    itemname.CLOUDFLOW: SMG2ItemData(["Consumable"], IC.useful, 0x01090000, default_weight= 10),
    itemname.ROCKSHROOM: SMG2ItemData(["Consumable"], IC.useful, 0x01090006, default_weight= 30),
    itemname.DRILLHAT: SMG2ItemData(["Consumable"], IC.useful, 0x01090007, default_weight= 30),
    itemname.ICEFLOWER: SMG2ItemData(["Consumable"], IC.useful, 0x01090008),
    itemname.REDSTAR: SMG2ItemData(["Consumable"], IC.useful, 0x01090009),
}

powerup_unlocks: dict[str, SMG2ItemData] = {
    itemname.SUPASTAR: SMG2ItemData(["Power-Up"], IC.progression, 0x03030001),
    itemname.FIREFLOWER: SMG2ItemData(["Power-Up"], IC.progression, 0x03030005),
    itemname.BEEMARIO: SMG2ItemData(["Power-Up"], IC.progression, 0x03030003),
    itemname.SPRING: SMG2ItemData(["Power-Up"], IC.progression, 0x03030002),
    itemname.BOOMARIO: SMG2ItemData(["Power-Up"], IC.progression, 0x003030004),
    itemname.CLOUD: SMG2ItemData(["Power-Up"], IC.progression, 0x03030000),
    itemname.ROCK: SMG2ItemData(["Power-Up"], IC.progression, 0x03030006),
    itemname.SPINDRILL: SMG2ItemData(["Power-Up"], IC.progression, 0x03030007),
}

object_unlocks: dict[str, SMG2ItemData] = {
    itemname.MARIOCANNON:       SMG2ItemData(["Objects"], IC.progression, 0x0300000E),
    itemname.MARIOSHELL:        SMG2ItemData(["Objects"], IC.progression, 0x0300000D),
    itemname.MARIOSWING:        SMG2ItemData(["Objects"], IC.progression, 0x03000010),
    itemname.MARIOSTARCHIPS:    SMG2ItemData(["Objects"], IC.progression, 0x03040000),
    itemname.CHIMPSKATE:    SMG2ItemData(["Objects"], IC.progression, 0x03070002),
    itemname.CHIMPSCORE:    SMG2ItemData(["Objects"], IC.progression, 0x03070000),
    itemname.CHIMPBOWL :    SMG2ItemData(["Objects"], IC.progression, 0x03070001),
}

generic_event_items: dict[str, SMG2ItemData] = {
    "Peach": SMG2ItemData([], IC.progression, 0x00000000),
    "Silver Star": SMG2ItemData([], IC.progression, 0x00000000),
    "Purple Coin": SMG2ItemData([], IC.progression, 0x00000000),
    "Can Farm Coins": SMG2ItemData([], IC.progression, 0x00000000),
    "Can Farm Starbits": SMG2ItemData([], IC.progression, 0x00000000),
}

keyed_grand_stars: dict[str, SMG2ItemData] = {
    itemname.GRAND1: SMG2ItemData(["Grand Stars", "Power Stars"], IC.progression, 0x03020000),
    itemname.GRAND2: SMG2ItemData(["Grand Stars", "Power Stars"], IC.progression, 0x03020001),
    itemname.GRAND3: SMG2ItemData(["Grand Stars", "Power Stars"], IC.progression, 0x03020002),
    itemname.GRAND4: SMG2ItemData(["Grand Stars", "Power Stars"], IC.progression, 0x03020003),
    itemname.GRAND5: SMG2ItemData(["Grand Stars", "Power Stars"], IC.progression, 0x03020004),
    itemname.GRAND6: SMG2ItemData(["Grand Stars", "Power Stars"], IC.progression, 0x03020005),
    itemname.GRAND7: SMG2ItemData(["Grand Stars", "Power Stars"], IC.progression, 0x03020006),
}

green_comet_key: dict[str, SMG2ItemData] = {
    itemname.GREENCOMETKEY: SMG2ItemData(["Green Comet Key"], IC.progression, 0x03020022)
}

starbit_luma_key: dict[str, SMG2ItemData] = {
    itemname.STARBITLUMAKEY: SMG2ItemData(["All Starbit Luma Key"], IC.progression, 0x03020024)
}

comet_all_key: dict[str, SMG2ItemData] = {
    itemname.ALLCOMETSKEY: SMG2ItemData(["All Comets Key"], IC.progression, 0x03020026)
}

comet_type_keys: dict[str, SMG2ItemData] = {
    itemname.SPEEDYCOMET: SMG2ItemData(["Comet Key"], IC.progression, 0x0302001C),
    itemname.DAREDEVILCOMET: SMG2ItemData(["Comet Key"], IC.progression, 0x0302001D),
    itemname.PURPLECOMET: SMG2ItemData(["Comet Key"], IC.progression, 0x0302001E),
    itemname.COSMICCLONE: SMG2ItemData(["Comet Key"], IC.progression, 0x03020020),
    itemname.ROMPCOMET: SMG2ItemData(["Comet Key"], IC.progression, 0x0302001F),
    itemname.DOUBLETIME: SMG2ItemData(["Comet Key"], IC.progression, 0x03020021),
}

starbit_world_keys: dict[str, SMG2ItemData] ={
    itemname.STARBITHL1: SMG2ItemData(["Starbit Luma Key"], IC.progression, 0x0302000E),
    itemname.STARBITHL2: SMG2ItemData(["Starbit Luma Key"], IC.progression, 0x0302000F),
    itemname.STARBITHL3: SMG2ItemData(["Starbit Luma Key"], IC.progression, 0x03020010),
    itemname.STARBITHL4: SMG2ItemData(["Starbit Luma Key"], IC.progression, 0x03020011),
    itemname.STARBITHL5: SMG2ItemData(["Starbit Luma Key"], IC.progression, 0x03020012),
    itemname.STARBITHL6: SMG2ItemData(["Starbit Luma Key"], IC.progression, 0x03020013),
    itemname.STARBITHL7: SMG2ItemData(["Starbit Luma Key"], IC.progression, 0x03020014),
}

coin_luma_key: dict[str, SMG2ItemData] = {
    itemname.COINLUMAKEY: SMG2ItemData(["All Coin Luma Key"], IC.progression, 0x03020025)
}

coin_world_keys: dict[str, SMG2ItemData] = {
    itemname.COINHL1: SMG2ItemData(["Coin Luma Key"], IC.progression, 0x03020015),
    itemname.COINHL2: SMG2ItemData(["Coin Luma Key"], IC.progression, 0x03020016),
    itemname.COINHL3: SMG2ItemData(["Coin Luma Key"], IC.progression, 0x03020017),
    itemname.COINHL4: SMG2ItemData(["Coin Luma Key"], IC.progression, 0x03020018),
    itemname.COINHL5: SMG2ItemData(["Coin Luma Key"], IC.progression, 0x03020019),
    itemname.COINHL6: SMG2ItemData(["Coin Luma Key"], IC.progression, 0x03020020),
    itemname.COINHL7: SMG2ItemData(["Coin Luma Key"], IC.progression, 0x03020021),
}

green_star_all_key: dict[str, SMG2ItemData] = {
    itemname.GREENCOMETKEY: SMG2ItemData(["All Green Star Key"], IC.progression, 0x03020023),
}

world_green_keys: dict[str, SMG2ItemData] = {
    itemname.GREENCOMETW1: SMG2ItemData(["World Green Star Key"], IC.progression, 0x03020007),
    itemname.GREENCOMETW2: SMG2ItemData(["World Green Star Key"], IC.progression, 0x03020008),
    itemname.GREENCOMETW3: SMG2ItemData(["World Green Star Key"], IC.progression, 0x03020009),
    itemname.GREENCOMETW4: SMG2ItemData(["World Green Star Key"], IC.progression, 0x0302000A),
    itemname.GREENCOMETW5: SMG2ItemData(["World Green Star Key"], IC.progression, 0x0302000B),
    itemname.GREENCOMETW6: SMG2ItemData(["World Green Star Key"], IC.progression, 0x0302000C),
    itemname.GREENCOMETW7: SMG2ItemData(["World Green Star Key"], IC.progression, 0x0302000D),
}

# galaxy_keys: dict[str, SMG2ItemData] = {
#    itemname.SKYPOBSKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.FLIPSWAPKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.HONEYBLOOMKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.SWEETMYSKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.FLEETGLIDEKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.FLASHBLACKKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.FLIPOUTKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.GOODEGGKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.SPINDIGKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.FLUFFBLUFFKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.PUZZPLANKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.BEATBLOCKKEY: SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.HIGHTAILKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.BOULBOWLKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.COSMICOKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.TALLTRUNKKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.CLOUCOURKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.HAUNHALLKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.FREEFLAKEKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.SUPMASSKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.FLIPVILLKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.STARBEACHKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.CHOMWORKKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.SPACSTORKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.SLIPSANDKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.SHIVBURNKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.BOOMOONKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.MELTYKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.CLOCKWORKKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.WHOMPFORTKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.BATTLEBELTKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.MARIOKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.ROLLCOASTKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.TWISTTRIKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.STONECYCKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.GRANDMASTERKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.BOWJR1KEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.BOWJR2KEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.BOWJR3KEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.BOWSER1KEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.BOWSER2KEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.BOWSER3KEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.BOSSBLITZKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.RIGHTDOWNKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.WILDGLIDEKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.ROLLMASTKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.HONEYHOPKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.UPDOWNKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#    itemname.SLIMSPRIKEY : SMG2ItemData(["Galaxy Key"], IC.progression),
#}

trap_filler_items: dict[str, SMG2ItemData] = {
    itemname.DARETRAP: SMG2ItemData(["Trap"], IC.trap, 0x04110000, default_weight=10),
    itemname.JOYTRAP: SMG2ItemData(["Trap"], IC.trap, 0x04110006, default_weight=10),
    itemname.BURNTRAP: SMG2ItemData(["Trap"], IC.trap, 0x04110009, default_weight=10),
    itemname.SPRINGTRAP: SMG2ItemData(["Trap"], IC.trap, 0x04110001, default_weight=10),
    itemname.COSMICTRAP: SMG2ItemData(["Trap"], IC.trap, 0x04110003, default_weight=5),
    itemname.NOSPINTRAP: SMG2ItemData(["Trap"], IC.trap, 0x04110005, default_weight=5),
    itemname.CROUCHTRAP: SMG2ItemData(["Trap"], IC.trap, 0x04110008, default_weight=5),
    itemname.COINTRAP: SMG2ItemData(["Trap"], IC.trap, 0x0411000C, default_weight=15),
    itemname.STARBITTRAP: SMG2ItemData(["Trap"], IC.trap, 0x0411000B, default_weight=15),
    itemname.SLOWDOWNTRAP: SMG2ItemData(["Trap"], IC.trap, 0x04110002, default_weight=5),
    itemname.LOWBATT: SMG2ItemData(["Trap"], IC.trap, 0x0411000A, default_weight=15),
    itemname.MOONRUN: SMG2ItemData(["Trap"], IC.trap, 0x04110007, default_weight=10),
    itemname.COMTIME: SMG2ItemData(["Trap"], IC.trap, 0x04110004, default_weight=5),
}

launch_star_all: dict[str, SMG2ItemData] = {
    itemname.LAUNCHSTARALL: SMG2ItemData(["Launch Star All Key"], IC.progression, 0x03050000)
}

pipe_all: dict[str, SMG2ItemData] = {
    itemname.PIPEALL: SMG2ItemData(["All Pipes Key"], IC.progression, 0x03060000)
}

expanded_filler: dict[str, SMG2ItemData] = {**filler_items, **powerup_consumables}

all_items_table: dict[str, SMG2ItemData] = {**keyed_grand_stars, **item_table, #**galaxy_keys,
                                            **world_green_keys, **expanded_filler, **powerup_consumables, **powerup_unlocks,
                                            **starbit_luma_key, **starbit_world_keys, **move_rando_separate_jump,
                                            **prog_jumps, **yoshi_moves, **object_unlocks, **coin_world_keys,
                                            **coin_luma_key, **comet_type_keys, **comet_all_key, **green_star_all_key,
                                            **trap_filler_items, **pipe_all, **launch_star_all}

ITEM_NAME_TO_ID: dict[str, int] =  {
    name: all_items_table[name].item_id for name in list(all_items_table.keys())}

def get_item_names_per_category() -> Dict[str, Set[str]]:
    categories: Dict[str, Set[str]] = {}

    for name, data in item_table.items():
        for category in data.type:
            categories.setdefault(category, set()).add(name)

    return categories

music_map: dict[str, str] = {
    "Starship Mario 1": "MBGM_SMG2_MARIO_SHIP01",
    "Starship Mario 2": "MBGM_SMG2_MARIO_SHIP02",
    "Starship Mario 3": "MBGM_SMG2_MARIO_SHIP03",
    "Mario Meets Luma": "BGM_SMG2_EV_PROLO_03",
    "Star Select": "BGM_SMG2_COURSESELECT02",
    "Credits": "MBGM_SMG2_STAFFROLL",
    "Galaxy Intro": "BGM_JG_START_CAMERA_DEMO",
    "Return with Grand Star": "STM_SMG2_FIRST_ASTRO",
    "Peach returns with Grand Star": "STM_SMG2_EV_EPILOGUE_01",
    "Rosalina with Lumas": "STM_SMG2_EV_ENDING01",
    "Bowser Attacks": "STM_SMG2_EV_PROLOGUE_05",
    "Mushroom Kingdom": "STM_SMG2_EV_PROLOGUE_02",
    "Traveling to next world": "STM_SMG2_FIRST_ASTRO2",
    "Green Star World": "MBGM_SMG2_WORLDMAP_05",
    "Comet Observatory": "STM_SMG_ASTROOUT03",
    "World 1": "MBGM_SMG2_WORLDMAP_06",
    "World 2": "MBGM_SMG2_WORLDMAP_06",
    "World 3": "MBGM_SMG2_WORLDMAP_00",
    "World 4": "MBGM_SMG2_WORLDMAP_04",
    "World 5": "MBGM_SMG2_WORLDMAP_08",
    "World 6": "MBGM_SMG2_WORLDMAP_07",
    "World S": "MBGM_SMG2_WORLDMAP_03",
    "Peewee Piranha": "MBGM_SMG2_BOSS_05A",
    "Peewee Piranha Fast": "STM_SMG2_BOSS_05B",
    "Giga-Lakitu": "BGM_PINCH_01",
    "Giga-Lakitu no intro": "BGM_PINCH_02",
    "Digga-Leg": "MBGM_SMG2_BOSS_08A",
    "Whomp King": "MBGM_SMG2_BOSS_08A",
    "Gobblegut": "MBGM_SMG2_BOSS_01A",
    "Bowser": "MBGM_SMG2_BOSS_07",
    "Bowser Fast": "MBGM_SMG2_BOSS_07B",
    "Megahammer": "MBGM_SMG2_BOSS_03A",
    "Glamdozer": "MBGM_SMG2_BOSS_02A",
    "Squizzard": "BGM_SMG2_BOSS_04A",
    "Boomsday Machine": "MBGM_SMG2_BOSS_06A",
    "Boomsday Machine Fast": "MBGM_SMG2_BOSS_06B",
    "Final Bowser": "MBGM_SMG2_BOSS_10",
    "Dino Piranha": "MBGM_SMG_BOSS_03A",
    "Dino Piranha Fast": "MBGM_SMG_BOSS_03B",
    "King Kaliente":  "MBGM_SMG_BOSS_01A",
    "King Kaliente Fast":  "MBGM_SMG_BOSS_01B",
    "Major Burrows": "MBGM_SMG_BOSS_05A",
    "Major Burrows Fast": "MBGM_SMG_BOSS_05B",
    "Bouldergeist": "MBGM_SMG_BOSS_09A",
    "Bouldergeist Fast": "MBGM_SMG_BOSS_09B",
    "Unknown Star": "MBGM_SMG2_GALAXY_INTER",
    "Speedy Comet": "MBGM_SMG2_GALAXY_HURRY",
    "Daredevil Comet": "MBGM_SMG2_GALAXY_DANGER",
    "Purple Comet": "MBGM_SMG2_GALAXY_26",
    "Pipe Interior": "MBGM_SMG2_GALAXY_18",
    "Bonus Room": "BGM_GAMBLE",
    "Teleporter": "BGM_SMG2_EV_PORTER",
    "Minigame": "MBGM_MINI_GAME",
    "Star Ball Masterpiece": "BGM_TAMAKORO",
    "Star Ball Coaster": "BGM_TAMAKORO_2",
    "Tip Network": "BGM_DREAM01",
    "Captain Toad's Theme": "MBGM_EV_KINOTAN",
    "Star Bunny Theme": "MBGM_EV_RABBIT",
    "Whittle Theme": "MBGM_SMG2_EV_MOKKU",
    "Bowser Appears": "STM_SMG2_EV_KUPPABT01",
    "A Chance to Grab a Star 1": "MBGM_STAR_CHANCE",
    "A Chance to Grab a Star 2": "MBGM_STAR_CHANCE_2",
    "A Chance to Grab a Star 3": "STM_STAR_CHANCE_3",
    "Rainbow Star First Time": "BGM_MUTEKI_B",
    "Rainbow Star": "BGM_MUTEKI_A",
    "Fire Flower First Time": "BGM_FIRE_B",
    "Fire Flower": "BGM_FIRE_A",
    "Sky Station 1": "MBGM_SMG2_GALAXY_06",
    "Sky Station 2": "MBGM_SMG2_GALAXY_05",
    "Sky Station 3": "MBGM_SMG2_GALAXY_06",
    "Yoshi Star 1": "MBGM_SMG2_GALAXY_32",
    "Yoshi Star 2": "MBGM_SMG2_GALAXY_32",
    "Yoshi Star 3": "MBGM_SMG2_GALAXY_32",
    "Spin-Dig 1": "MBGM_SMG2_GALAXY_09",
    "Spin-Dig 2": "MBGM_SMG2_GALAXY_09",
    "Spin-Dig 3": "MBGM_SMG2_GALAXY_09",
    "Fluffy Bluff 1": "MBGM_SMG2_GALAXY_07",
    "Fluffy Bluff 2": "MBGM_SMG2_GALAXY_07",
    "Rightside Down 1": "MBGM_SMG2_GALAXY_03",
    "Flip-Swap 1": "MBGM_SMG2_GALAXY_04",
    "Flip-Swap 2": "MBGM_SMG2_GALAXY_04",
    "Fiery Flotilla 1": "MBGM_SMG2_GALAXY_31",
    "Fiery Flotilla 2": "MBGM_SMG2_GALAXY_31",
    "Puzzle Plank 1": "MBGM_SMG2_GALAXY_29",
    "Puzzle Plank 2": "MBGM_SMG2_GALAXY_29",
    "Hightail Falls 1": "BGM_DASH_YOSHI",
    "Hightail Falls 2": "BGM_DASH_YOSHI",
    "Boulder Bowl 1": "MBGM_SMG2_GALAXY_09",
    "Boulder Bowl 2": "MBGM_SMG2_GALAXY_09",
    "Cosmic Cove 1": "MBGM_SMG2_GALAXY_02",
    "Cosmic Cove 2": "MBGM_SMG2_GALAXY_02",
    "Wild Glide 1": "MBGM_GLIDER",
    "Wild Glide 2": "MBGM_GLIDER",
    "Honeybloom 1": "MBGM_SMG2_GALAXY_13",
    "Lava Lair 1": "MBGM_SMG2_GALAXY_15",
    "Lava Lair 2": "MBGM_SMG2_GALAXY_15",
    "Tall Trunk 1": "MBGM_SMG2_GALAXY_32",
    "Tall Trunk 2": "BGM_SLIDER",
    "Tall Trunk 3": "BGM_SLIDER",
    "Haunty Halls 1": "MBGM_SMG2_GALAXY_11",
    "Haunty Halls 2": "MBGM_SMG2_GALAXY_11",
    "Haunty Halls 3": "MBGM_SMG2_GALAXY_11",
    "Cloudy Court 1": "MBGM_SMG2_GALAXY_07",
    "Cloudy Court 2": "MBGM_SMG2_GALAXY_07",
    "Freezy Flake 1": "MBGM_SMG2_GALAXY_19",
    "Freezy Flake 2": "MBGM_SMG2_GALAXY_19",
    "Beat Block 1": "BGM_REPEAT_TIMER",
    "Beat Block 2": "BGM_REPEAT_TIMER",
    "Fearsome Fleet 1": "MBGM_SMG2_GALAXY_31",
    "Fearsome Fleet 2": "MBGM_SMG2_GALAXY_31",
    "Supermassive 1": "MBGM_SMG2_GALAXY_23",
    "Supermassive 2": "MBGM_SMG2_GALAXY_23",
    "Flipsville 1": "MBGM_SMG2_GALAXY_14",
    "Flipsville 2": "MBGM_SMG2_GALAXY_14",
    "Flipsville 3": "MBGM_SMG2_GALAXY_14",
    "Starshine Beach 1": "MBGM_SMG2_GALAXY_27",
    "Starshine Beach 2": "MBGM_SMG2_GALAXY_27",
    "Starshine Beach 3": "MBGM_SMG2_GALAXY_27",
    "Chompworks 1": "MBGM_SMG2_GALAXY_14",
    "Chompworks 2": "MBGM_SMG2_GALAXY_14",
    "Chompworks 3": "MBGM_SMG2_GALAXY_14",
    "Sweet Mystery 1": "MBGM_SMG2_GALAXY_10",
    "Sweet Mystery 2": "MBGM_SMG2_GALAXY_10",
    "Honeyhop 1": "MBGM_SMG2_GALAXY_13",
    "Honeyhop 2": "MBGM_SMG2_GALAXY_13",
    "Gravity Gauntlet 1": "MBGM_SMG2_GALAXY_15",
    "Gravity Gauntlet 2": "MBGM_SMG2_GALAXY_15",
    "Space Storm 1": "MBGM_SMG2_GALAXY_12",
    "Space Storm 2": "MBGM_SMG2_GALAXY_17",
    "Slipsand 1": "MBGM_SMG2_GALAXY_01",
    "Slipsand 2": "MBGM_SMG2_GALAXY_01",
    "Slipsand 3": "MBGM_SMG2_GALAXY_01",
    "Shiverburn 1": "MBGM_SMG2_GALAXY_16",
    "Shiverburn 2": "MBGM_SMG2_GALAXY_16",
    "Boo Moon 1": "MBGM_SMG2_GALAXY_11",
    "Boo Moon 2": "MBGM_SMG2_GALAXY_11",
    "Upside Dizzy 1": "MBGM_SMG2_GALAXY_03",
    "Fleet Glide 1": "MBGM_SMG2_GALAXY_28",
    "Fleet Glide 2": "MBGM_SMG2_GALAXY_28",
    "Boom Bunker 1": "MBGM_SMG2_GALAXY_31",
    "Boom Bunker 2": "MBGM_SMG2_GALAXY_31",
    "Melty Monster 1": "MBGM_SMG2_GALAXY_30",
    "Melty Monster 2": "MBGM_SMG2_GALAXY_30",
    "Clockwork Ruins 1": "MBGM_SMG2_GALAXY_01",
    "Clockwork Ruins 2": "MBGM_SMG2_GALAXY_01",
    "Throwback 1": "MBGM_SMG2_GALAXY_21",
    "Throwback 2": "MBGM_SMG2_GALAXY_21",
    "Throwback 3": "MBGM_SMG2_GALAXY_21",
    "Battle Belt 1": "MBGM_SMG2_GALAXY_12",
    "Battle Belt 2": "MBGM_SMG2_GALAXY_12",
    "Flash Black 1": "BGM_REPEAT_TIMER",
    "Flash Black 2": "BGM_REPEAT_TIMER",
    "Slimy Spring 1": "MBGM_SMG2_GALAXY_24",
    "Slimy Spring 2": "MBGM_SMG2_GALAXY_24",
    "Slimy Spring Ambience": "MBGM_SMG2_GALAXY_24B",
    "Galaxy Generator 1": "MBGM_SMG2_GALAXY_20",
    "Galaxy Generator 2": "MBGM_SMG2_GALAXY_20",
    "Mario Squared 1": "MBGM_SMG2_GALAXY_23",
    "Mario Squared 2": "MBGM_SMG2_GALAXY_23",
    "Stone Cyclone 1": "MBGM_SMG2_GALAXY_22",
    "Stone Cyclone 2": "MBGM_SMG2_GALAXY_22",
    "Twisty Trials 1": "MBGM_SMG2_GALAXY_23",
    "Twisty Trials 2": "MBGM_SMG2_GALAXY_23",
    "Boss Blitz 1": "BGM_EV_BOSSRUSH",
    "Boss Blitz 2": "BGM_EV_BOSSRUSH",
    "Boss Blitz fade in": "BGM_EV_BOSSRUSH02",
    "Flip-Out 1": "STM_SMG2_GALAXY_04",
    "Flip-Out 2": "STM_SMG2_GALAXY_04",
    "Grandmaster 1": "MBGM_SMG2_GALAXY_32",
    "Grandmaster 2": "MBGM_SMG2_GALAXY_32",
}

all_music_list: set[str] = {
    "BGM_CLEAR",
    "MBGM_SMG2_GALAXY_06",
    "MBGM_SMG2_GALAXY_05",
    "MBGM_SMG2_GALAXY_32",
    "MBGM_SMG2_GALAXY_09",
    "MBGM_SMG2_GALAXY_07",
    "MBGM_SMG2_GALAXY_03",
    "MBGM_SMG2_GALAXY_04",
    "MBGM_SMG2_GALAXY_31",
    "MBGM_SMG2_GALAXY_29",
    "BGM_DASH_YOSHI",
    "MBGM_SMG2_GALAXY_02",
    "MBGM_GLIDER",
    "MBGM_SMG2_GALAXY_13",
    "MBGM_SMG2_GALAXY_15",
    "BGM_SLIDER",
    "MBGM_SMG2_GALAXY_11",
    "MBGM_SMG2_GALAXY_19",
    "BGM_REPEAT_TIMER",
    "MBGM_SMG2_GALAXY_23",
    "MBGM_SMG2_GALAXY_14",
    "MBGM_SMG2_GALAXY_27",
    "MBGM_SMG2_GALAXY_10",
    "MBGM_SMG2_GALAXY_12",
    "MBGM_SMG2_GALAXY_17",
    "MBGM_SMG2_GALAXY_01",
    "MBGM_SMG2_GALAXY_16",
    "MBGM_SMG2_GALAXY_28",
    "MBGM_SMG2_GALAXY_30",
    "MBGM_SMG2_GALAXY_21",
    "MBGM_SMG2_GALAXY_24",
    "MBGM_SMG2_GALAXY_24B",
    "MBGM_SMG2_GALAXY_20",
    "MBGM_SMG2_GALAXY_22",
    "BGM_EV_BOSSRUSH",
    "BGM_EV_BOSSRUSH02",
    "MBGM_SMG_GALAXY_01",
    "MBGM_SMG_GALAXY_14",
    "MBGM_SMG_GALAXY_28",
    "MBGM_SMG2_GALAXY_INTER",
    "MBGM_SMG2_GALAXY_HURRY",
    "MBGM_SMG2_GALAXY_DANGER",
    "MBGM_SMG2_GALAXY_26",
    "MBGM_SMG2_GALAXY_18",
    "BGM_GAMBLE",
    "BGM_SMG2_EV_PORTER",
    "MBGM_MINI_GAME",
    "BGM_TAMAKORO",
    "BGM_TAMAKORO_2",
    "BGM_DREAM01",
    "MBGM_EV_KINOTAN",
    "MBGM_EV_RABBIT",
    "MBGM_SMG2_EV_MOKKU",
    "STM_SMG2_EV_KUPPABT01",
    "MBGM_STAR_CHANCE",
    "MBGM_STAR_CHANCE_2",
    "STM_STAR_CHANCE_3",
    "MBGM_SMG2_BOSS_05A",
    "STM_SMG2_BOSS_05B",
    "BGM_PINCH_01",
    "BGM_PINCH_02",
    "MBGM_SMG2_BOSS_08A",
    "MBGM_SMG2_BOSS_01A",
    "MBGM_SMG2_BOSS_07",
    "MBGM_SMG2_BOSS_07B",
    "MBGM_SMG2_BOSS_03A",
    "MBGM_SMG2_BOSS_02A",
    "BGM_SMG2_BOSS_04A",
    "MBGM_SMG2_BOSS_06A",
    "MBGM_SMG2_BOSS_06B",
    "MBGM_SMG2_BOSS_10",
    "MBGM_SMG_BOSS_03A",
    "MBGM_SMG_BOSS_03B",
    "MBGM_SMG_BOSS_01A",
    "MBGM_SMG_BOSS_01B",
    "MBGM_SMG_BOSS_05A",
    "MBGM_SMG_BOSS_05B",
    "MBGM_SMG_BOSS_09A",
    "MBGM_SMG_BOSS_09B",
    "MBGM_SMG2_WORLDMAP_06",
    "MBGM_SMG2_WORLDMAP_00",
    "MBGM_SMG2_WORLDMAP_04",
    "MBGM_SMG2_WORLDMAP_08",
    "MBGM_SMG2_WORLDMAP_07",
    "MBGM_SMG2_WORLDMAP_03",
    "MBGM_SMG2_WORLDMAP_05",
    "MBGM_SMG2_MARIO_SHIP01",
    "MBGM_SMG2_MARIO_SHIP02",
    "MBGM_SMG2_MARIO_SHIP03",
    "STM_SMG_ASTROOUT03",
    "BGM_MUTEKI_A",
    "BGM_MUTEKI_B",
    "BGM_FIRE_A",
    "BGM_FIRE_B",
    "BGM_FIRST_MORPH_A",
    "BGM_FIRST_MORPH_B",
    "STM_SMG2_EV_PROLOGUE_02",
    "BGM_SMG2_EV_PROLO_03",
    "STM_SMG2_EV_PROLOGUE_05",
    "BGM_SMG2_EV_DEPART01",
    "BGM_SMG2_COURSESELECT02",
    "BGM_JG_START_CAMERA_DEMO",
    "BGM_KOOPA_JR_APPEAR",
    "STM_SMG2_FIRST_ASTRO",
    "STM_SMG2_FIRST_ASTRO2",
    "STM_SMG2_SECOND_ASTRO",
    "STM_SMG2_EV_EPILOGUE_01",
    "STM_SMG2_EV_ENDING01",
    "MBGM_SMG2_STAFFROLL",
    "MBGM_TITLE",
    "BGM_ICE_A",
    "BGM_ICE_B",
    "BGM_FLYING_A",
    "BGM_FLYING_B",
    "MBGM_SMG2_GALAXY_08",
    "MBGM_SMG2_GALAXY_25",
    "STM_SMG2_BOSS08B",
    "STM_SMG2_BOSS_01B",
    "STM_SMG2_BOSS_03B",
    "STM_SMG2_BOSS_02B",
    "STM_SMG2_BOSS10",
    "STM_SMG_ASTROOUT02",
    "BGM_JG_GRAND_STAR_GET",
    "BGM_IN_BUBBLE",
}