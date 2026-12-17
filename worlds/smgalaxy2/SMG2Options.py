from dataclasses import dataclass
from typing import Dict, Any
from collections import Counter


from Options import Choice, Range, PerGameCommonOptions, OptionSet, Toggle, OptionCounter, OptionDict, OptionGroup, \
    DefaultOnToggle, DeathLinkMixin
from .items import trap_filler_items, powerup_consumables


class Goal(Choice):
    """
    Determine goal for your world

    Galaxy Generator: Beating Bowser's Fortified Fortress in Bowser's Galaxy Generator

    Green Star Cutscene: Getting 120 stars and beating Bowser's Fortified Fortress a 2nd time

    Grandmaster: Collecting all the Green Stars and beating The Ultimate Test

    Perfect Run: Beating the Perfect Run in Grandmaster Galaxy
    """
    display_name = "Goal"
    internal_name = "goal"
    option_Galaxy_Generator = 0
    option_Green_Star_Cutscene = 1
    option_Grandmaster = 2
    option_Perfect_Run = 3
    option_All_Bowsers = 4
    slot_req = True

class GalaxyShuffle(OptionSet):
    """
    Determine what kinds of galaxies should be added to the shuffle pool. Leave empty to disable shuffling

    Goal galaxy will be left in its original position

    Full: Any galaxy in any galaxy position

    World Majors: Add Major (3 star) galaxies to shuffle pool

    World Minors: Add Minor (2 star) galaxies to shuffle pool

    Hungry Lumas: Add Hungry Luma galaxies to shuffle pool

    World S Specials: Add World S galaxies to shuffle pool, excluding Grandmaster and Boss Blitz

    Grandmaster: Allow Grandmaster Galaxy to be shuffled if it is not your goal, with other World S Galaxies

    Bosses: Add Boss galaxies to shuffle pool, including Boss Blitz Galaxy. Galaxy Generator will only be randomized if
    it is not the goal
    """
    display_name = "Galaxy Shuffle"
    internal_name = "galaxy_shuffle"
    valid_keys = {"Full", "World Majors", "World Minors", "Hungry Lumas", "World S Specials", "Bosses", "Grandmaster"}
    slot_req = True


class GalaxyShuffleType(Choice):
    """
    Choose how galaxies are shuffled between slots. Does nothing if no galaxies are randomized

    By Type - Galaxies will only be shuffled between slots of the same kind. Major galaxies on major galaxies,
    Boss galaxies on Boss galaxies, Luma Galaxies on Luma galaxies

    Major Separately - Major galaxies will only be shuffled among themselves, but all other galaxies can go anywhere

    Full - Any galaxy can go on any Galaxy slot
    """
    display_name = "Galaxy Shuffle Type"
    internal_name = "galaxy_shuffle_type"
    option_By_Type = 0
    option_Major_Separate = 1
    option_Full = 2
    slot_req = True

class WorldShuffle(Choice):
    """
    How World order is shuffled

    Progressive means each Grand Star will unlock the next world

    Keyed Grand Stars means each Grand Star unlocks a specific world map for you to access.
    You will receive one at random in your starting inventory

    Open means that all world maps are open from the start
    """
    display_name = "World Shuffle"
    internal_name = "world_shuffle"
    option_Progressive = 0
    option_Keyed_Grand_Stars = 1
    option_Open = 2
    slot_req = True

class EnableGreenStars(Choice):
    """
    Add Green Star locations and items. Items are not added if Green Star Behavior is set to Disabled

    Off: No Green Stars items or locations are added to the pool

    Unlocked: Green Star Locations are added to the multiworld with no extra logical requirements

    Require Galaxy Generator: Require beating Galaxy Generator with 120 other stars before Green Star locations are in logic

    Green Star Comet: Must receive the Green Star Comet Key before Green Star locations are unlocked

    Require World Green key: Each World has a Green Star key needed before the Green Star Locations in that world are available
    """
    display_name = "Enable Green Stars"
    internal_name = "enable_green_stars"
    option_Off = 0
    option_Unlocked = 1
    option_Require_Galaxy_Generator = 2
    option_Require_Green_Star_Comet = 3
    option_Require_World_Green_Key = 4
    slot_req = True

class StarstoFinish(Range):
    """
    This will set the number of stars required to reach your chosen goal galaxy

    This will be capped to a percentage if Green Star locations are not enabled and this option is set to over 120 stars.
    The same will happen if Green Stars are not set to count as Power Stars
    """
    display_name = "Stars to finish"
    internal_name = "stars_to_finish"
    range_start = 0
    range_end = 240
    default = 60
    slot_req = True

class GreenStarBehavior(Choice):
    """
    Choose how Green Stars are applied in logic

    Power Stars: Count as Power Stars for goal

    Green Stars: Changes goal to require both Green and Power stars seperately

    Disabled: Don't count towards any logical requirements or be in item pool
    """
    display_name = "Green Star Behavior"
    internal_name = "green_star_behavior"
    option_Power_Stars = 0
    option_Green_Stars = 1
    option_Disabled = 2
    slot_req = True

class GreenStarstoFinish(Range):
    """
    If Green Star Behavior is set to Green Stars, choose the amount required for goal.
    """
    display_name = "Green Stars to Finish"
    internal_name = "green_stars_to_finish"
    range_start = 0
    range_end = 120
    default = 60
    slot_req = True

class FinalStarBlocks(OptionCounter):
    value: Counter
    """
    Set the star requirements for the final Star Block in each world.
    
    Adding 'Random: XXX' will roll ALL values somewhere between 0 and XXX

    If the world has multiple blocks, the others will be set based on your choice for the final block.

    Counts may be reduced if it is determined not enough levels would be available.
    """
    display_name = "Final Star Blocks"
    internal_name = "final_star_blocks"
    min = 0
    max = 236
    valid_keys = ["Final Star Block 1", "Final Star Block 2", "Final Star Block 3", "Final Star Block 4",
                  "Final Star Block 5", "Final Star Block 6", "Final Star Block 7", "Random"]
    default = {
        "Final Star Block 1": 7, # -4 for other block
        "Final Star Block 2": 16,
        "Final Star Block 3": 28,
        "Final Star Block 4": 40,
        "Final Star Block 5": 55,
        "Final Star Block 6": 70, # -5 and -10 for other blocks
        "Final Star Block 7": 110 # -10, -20, -30, -35 for other blocks
    }
    slot_req = True


class  MarioColors(OptionDict):
    """
    Choose new colors for part of Mario's Outfit! (These will also be applied to Luigi)
    4 pieces are changeable: 'Hat & Shirt' , 'Overalls', 'Shoes', 'Gloves'

    The following predetermined colors are available:
    "Red", "Orange", "Yellow", "Green", "Blue", "Purple", "Black", "Brown", "White", "Pink", "Gray"
    """
    display_name = "Mario Colors"
    internal_name = "mario_colors"
    valid_keys = ["Hat & Shirt", "Overalls", "Shoes", "Gloves"]
    valid_values = ["Red", "Orange", "Yellow", "Green", "Blue", "Purple", "Black", "Brown", "White", "Pink", "Gray"]
    default = {
        "Hat & Shirt": "Red",
        "Overalls": "Blue",
        "Shoes": "Brown",
        "Gloves": "White"
    }

class GalaxyLock(Toggle): # comment out for now
    """
    Apply an extra requirement that each galaxy requires a specific item to open.
    """
    display_name = "Galaxy Locks"
    internal_name = "galaxy_lock"
    slot_req = True

class ActiveCometsGame(Range): # doesn't affect logic
    """
    How many comets are allowed to be active at a time across all worlds
    """
    display_name = "Active Comets in Game"
    internal_name = "active_comets_game"
    range_start = 1
    range_end = 39
    default = 1
    slot_req = True

class ActiveCometsWorld(Range): # doesn't affect logic
    """
    How many comets are allowed to be active in a single world at a time.
    """
    display_name = "Active Comets per World"
    internal_name = "active_comets_world"
    range_start = 1
    range_end = 7
    default = 1
    slot_req = True

class PowerupRando(Toggle):
    """
    Requires you to receive an item before you can use the related power-up
    """
    display_name = "Power-Up Rando"
    internal_name = "powerup_rando"
    slot_req = True

class PowerUpFiller(Toggle):
    """
    Add consumable Power-Ups as filler items to the itempool. Use the Consumable Weights option to determine how
    frequently you get power-ups of a certain type.

    Ice Mario/Flower from Super Mario Galaxy 1 is only included as a consumable if you confirm you have your own copy of
    SMG1, so that the models can be imported from that game. You will need to turn on that option separately.
    """
    display_name = "Power-Up Consumables"
    internal_name = "powerup_consumables"
    slot_req = True

class ConsumableWeights(OptionCounter):
    """
    Set Consumable Weights for power-ups chosen as filler items.
    Each weight represents a number of balls in a lottery roller with that power-up on it.
    So if you had Consumable Cloud Flower set to 3, and Consumable Fire Flower set to 7, and the rest set to 0,
    you would have a 3/10 chance for a Consumable Cloud Flower to be chosen when rolling for power-up fillers
    Must be between 0 and 100

    Ice Flower and Flight Star are disabled by default.
    """
    display_name = "Consumable Weights"
    internal_name = "consumable_weights"
    min = 0
    max = 100
    valid_keys = powerup_consumables.keys()
    default = {item: data.default_weight for item, data in powerup_consumables.items()}
    all_on_dict = {item: 100 for item in powerup_consumables.keys()}
    all_off_dict = {item: 0 for item in powerup_consumables.keys()}
    slot_req = True

class MoveRando(Choice):
    """
    Lock Mario's movement abilities until they have been received. Basic Jump and Ground Spin are never removed.

    Progressive jumps: Unlock Double Jump then Triple Jump.

    Separate jumps: unlock Double and Triple jump separately
    """
    display_name = "Move Rando"
    internal_name = "move_rando"
    option_Off = 0
    option_Progressive_Jumps = 1
    option_Separate_Jumps = 2
    slot_req = True

class YoshiRando(Toggle):
    """
    Lock Yoshi and his fruits until you receive a related item.
    """
    display_name = "Yoshi Rando"
    internal_name = "yoshi_rando"
    slot_req = True

class ObjectRando(Toggle):
    """
    Lock various kinds of items until you receive a related item
    """
    display_name = "Object Rando"
    internal_name = "object_rando"
    slot_req = True

class StarbitLumaLocks(Choice):
    """
    Determine if Starbit lumas require extra items, in addition to starbits, to unlock

    Global: One key opens all Starbit Lumas

    Individual: Each Luma requires their own key to open.
    """
    display_name = "Starbit Luma Locks"
    internal_name = "starbit_luma_locks"
    option_Off = 0
    option_Global = 1
    option_Individual = 2
    slot_req = True

class StarbitLumaCounts(OptionCounter):
    """
    Determine how many starbits are required for each Starbit Luma. Maximum is 9999

    Adding 'Random: XXX' will roll ALL values somewhere between 50 and XXX
    """
    display_name = "Starbit Luma Counts"
    internal_name = "starbit_luma_counts"
    min = 50
    max = 9999
    valid_keys = ["World 1 Starbit Luma", "World 2 Starbit Luma", "World 3 Starbit Luma","World 4 Starbit Luma",
                  "World 5 Starbit Luma", "World 6 Starbit Luma", "World 7 Starbit Luma", "Random"]
    default = {
        "World 1 Starbit Luma": 300,
        "World 2 Starbit Luma": 700,
        "World 3 Starbit Luma": 1000,
        "World 4 Starbit Luma": 1200,
        "World 5 Starbit Luma": 1500,
        "World 6 Starbit Luma": 1800,
        "World 7 Starbit Luma": 2000
    }
    slot_req = True

class CoinLumaLocks(Choice):
    """
    Determine if Coin Lumas require extra items, in addition to coins, to unlock

    Global: One key opens all Coin Lumas

    Individual: Each Luma requires their own key to open.
    """
    display_name = "Coin Luma Locks"
    internal_name = "coin_luma_locks"
    option_Off = 0
    option_Global = 1
    option_Individual = 2
    slot_req = True


class CoinLumaCounts(OptionCounter):
    """
    Determine how many coins are required for each Coin Luma. Maximum is 9999

    Adding 'Random: XXX' will roll ALL values somewhere between 0 and XXX
    """
    display_name = "Coin Luma Counts"
    internal_name = "Coin_luma_counts"
    min = 0
    max = 9999
    valid_keys = ["Fluffy Bluff Coin Luma", "Puzzle Plank Coin Luma", "Hightail Falls Coin Luma","Cosmic Cove Coin Luma",
                  "Cloudy Court Coin Luma", "Clockwork Ruins Coin Luma", "Battle Belt Coin Luma", "Random"]
    default = {
        "Fluffy Bluff Coin Luma": 100,
        "Puzzle Plank Coin Luma": 70,
        "Hightail Falls Coin Luma": 30,
        "Cosmic Cove Coin Luma": 15,
        "Cloudy Court Coin Luma": 30,
        "Clockwork Ruins Coin Luma": 30,
        "Battle Belt Coin Luma": 20
    }
    slot_req = True

class CometItems(Choice):
    """
    Choose whether comet stars require an item to unlock them.

    Unlocked: All comet star missions are unlocked from the start

    Global: All comets unlock after receiving a single item

    Type: Comets unlock based on what kind of comet star they are
    """
    display_name = "Comet Items"
    internal_name = "comet_items"
    option_Unlocked = 0
    option_Global = 1
    option_Type = 2
    slot_req = True

class CometMission(Choice):
    """
    Choose whether comets require the galaxy's Comet medal or the vanilla mission to be beaten first

    Off: Neither is required

    Medal: Requires you to get the Comet Medal for the galaxy before the Comet Star mission appears

    Mission: Requires the vanilla mission to be cleared before the comet version can be completed

    Both: Requires both the Comet Medal and vanilla mission to be completed before the Comet Star unlocks
    """
    display_name = "Comet Missions"
    internal_name = "comet_mission"
    option_Off = 0
    option_Medal = 1
    option_Mission = 2
    option_Both = 3
    slot_req = True

class LogicDifficulty(Choice):
    """
    Set required difficulty for logic. This makes a difference primarily with move randomization on

    Vanilla: Only vanilla expected requirements are expected for jumps and item usage.

    Medium: Requires some skips that could be found through repeated gameplay.

    Hard: Requires more difficult, obscure, and precise skips.

    Hell: Requires time consuming, glitched, and very difficult/obscure tricks.
    """
    display_name = "Logic Difficulty"
    internal_name = "logic_difficulty"
    option_Vanilla = 0
    option_Medium = 1
    option_Hard = 2
    option_Hell = 3
    slot_req = True

class MailtoadLetters(Toggle):
    """
    Turns Mailtoad's letters into locations that will also give you an item when you receive them.
    """
    display_name = "Mailtoad Letters"
    internal_name = "mailtoad_letters"
    slot_req = True

class Passengers(Toggle):
    """
    Speak to each new passenger on Starship Mario for an item!
    """
    display_name = "Passengers"
    internal_name = "passengers"
    slot_req = True

class TrapWeights(OptionCounter):
    """
    Set Trap Weights for traps chosen as filler items, if Trap Percentage is greater than 0.
    Each weight represents a number of balls in a lottery roller with that trap on it.
    So if you had Daredevil Trap set to 3, and Joy Trap set to 7, and the rest set to 0,
    you would have a 3/10 chance for a Daredevil Trap to be chosen when rolling for trap fillers
    Must be between 0 and 100
    """
    display_name = "Trap Weights"
    internal_name = "trap_weights"
    min = 0
    max = 100
    valid_keys = trap_filler_items.keys()
    default = {item: data.default_weight for item, data in trap_filler_items.items()}
    all_on_dict = {item: 100 for item in trap_filler_items.keys()}
    all_off_dict = {item: 0 for item in trap_filler_items.keys()}
    slot_req = True

class TrapPercentage(Range):
    """
    Set the percentage of filler items that are traps. Default percentage is 0%
    """
    display_name = "Trap Percentage"
    internal_name = "trap_percentage"
    range_start = 0
    range_end = 100
    default = 0
    slot_req = True

class LaunchStars(Toggle):
    """
    Add Launch and Sling Stars as locations to the pool. You must be able to use the star to get the locations
    """
    display_name = "Launch Stars"
    internal_name = "launch_stars"
    slot_req = True

class Pipesanity(Toggle):
    """
    Add Pipes as locations to the pool. You must be able to use the pipe to get the locations
    """
    display_name = "Pipesanity"
    internal_name = "pipesanity"
    slot_req = True

class BonusTeleporters(Toggle):
    """
    Add clearing the bonus teleporters as locations to the pool
    """
    display_name = "Bonus Teleporters"
    internal_name = "bonus_teleporters"
    slot_req = True

class MusicRando(Toggle):
    """
    Randomize music played in each stage or area.
    """
    display_name = "Music Rando"
    internal_name = "music_rando"

class GreenBoot(Toggle):
    """
    If this option is on, Green Stars will boot the player out of the stage when collected

    If it is off, you will be able to continue the level after collecting the green star. If you would normally fall as
    a result, you will instead be returned to your last stable position.
    """
    display_name = "Green Star Boot-Out"
    internal_name = "green_star_boot_out"

class SMG1Confirm(Toggle):
    """
    Only turn this option on if you, the player, have your own legally acquired ISO of Super Mario Galaxy (1). A popup
    window will ask you for your copy during the patching process later.

    This option must be on in order for Ice Flower to exist as filler items. If you are unable to provide an SMG1 iso
    during patching, any Ice Flowers created will be ignored.
    """
    display_name = "Confirm Super Mario Galaxy 1"
    internal_name = "confirm_smg1"

class StarSpoiler(Choice):
    """
    None: This option causes items in the world to be color-coded according to the type of AP item you will find in the
    location.

    Traps: As 'None', but trap items will be disguised as other items.

    All: All items will all have the same color, so you won't know what kind of item is in that location.
    """
    display_name = "Star Spoiler"
    internal_name = "star_spoiler"
    option_None = 0
    option_Traps = 1
    option_All = 2

class ScaleGalaxyModels(DefaultOnToggle):
    """
    Turning this option off will cause galaxy models on the world map to keep their original scaling when shuffled,
    meaning some galaxies may look very small or very large depending on where they were shuffled to.
    """
    display_name = "Scale Galaxy Models"
    internal_name = "scale_galaxy_models"


# class Bossanity(Toggle):
#     """
#     Each boss is added to the location pool, such that defeating a boss grants an additional item on top of the star
#     spawning, or grants an item even if it didn't before.
#     """
#     display_name = "Bossanity"
#     internal_name = "bossanity"

# Comet medals in pool, provide galaxy "order", 1 comet to one level


# this defines all the options.
@dataclass
class SMG2Options(PerGameCommonOptions, DeathLinkMixin):
    goal: Goal
    enable_green_stars: EnableGreenStars
    green_star_behavior: GreenStarBehavior
    stars_to_finish: StarstoFinish
    green_stars_to_finish: GreenStarstoFinish
    green_star_boot_out: GreenBoot
    mario_colors: MarioColors
    final_star_blocks: FinalStarBlocks
    world_shuffle: WorldShuffle
    galaxy_shuffle: GalaxyShuffle
    galaxy_shuffle_type: GalaxyShuffleType
    # galaxy_lock: GalaxyLock
    active_comets_world: ActiveCometsWorld
    active_comets_game: ActiveCometsGame
    powerup_rando: PowerupRando
    powerup_consumables: PowerUpFiller
    move_rando: MoveRando
    yoshi_rando: YoshiRando
    object_rando: ObjectRando
    starbit_luma_locks: StarbitLumaLocks
    starbit_luma_counts: StarbitLumaCounts
    coin_luma_locks: CoinLumaLocks
    coin_luma_counts: CoinLumaCounts
    comet_items: CometItems
    comet_mission: CometMission
    logic_difficulty: LogicDifficulty
    mailtoad_letters: MailtoadLetters
    passengers: Passengers
    consumable_weights: ConsumableWeights
    trap_weights: TrapWeights
    trap_percentage: TrapPercentage
    launch_stars: LaunchStars
    pipesanity: Pipesanity
    bonus_teleporters: BonusTeleporters
    music_rando: MusicRando
    confirm_smg1:SMG1Confirm
    star_spoiler:StarSpoiler
    scale_galaxy_models:ScaleGalaxyModels
    #bossanity: Bossanity

option_groups = [
    OptionGroup("Map Options", [
        Goal,
        StarstoFinish,
        WorldShuffle,
        FinalStarBlocks,
        GalaxyShuffle,
        GalaxyShuffleType,
        # GalaxyLock,
        StarSpoiler,
        StarbitLumaLocks,
        StarbitLumaCounts,
        ActiveCometsWorld,
        ActiveCometsGame,
    ]),
    OptionGroup("Green Stars", [
        EnableGreenStars,
        GreenStarBehavior,
        GreenStarstoFinish,
        GreenBoot,
    ]),
    OptionGroup("Logic Options", [
        LogicDifficulty,
        PowerupRando,
        MoveRando,
        YoshiRando,
        ObjectRando,
        CoinLumaLocks,
        CoinLumaCounts,
        CometMission,
        CometItems,
    ]),
    OptionGroup("Extra Locations", [
        MailtoadLetters,
        Passengers,
        LaunchStars,
        Pipesanity,
        BonusTeleporters,
        #Bossanity,
    ]),
    OptionGroup("Itempool Changes", [
        PowerUpFiller,
        ConsumableWeights,
        TrapPercentage,
        TrapWeights,
    ]),
    OptionGroup("Cosmetics", [
        MarioColors,
        MusicRando,
        ScaleGalaxyModels,
    ]),
]


option_presets: dict[str, dict[str, Any]] = {

}
