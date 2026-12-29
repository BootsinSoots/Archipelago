import copy
import json
import math
import os
from dataclasses import fields
from typing import ClassVar, Counter, Mapping, Any
from collections import Counter

from BaseClasses import Item, MultiWorld, Location
from Utils import visualize_regions
from BaseClasses import ItemClassification
from Options import OptionError, PerGameCommonOptions
from entrance_rando import randomize_entrances
from worlds.AutoWorld import World
from worlds.LauncherComponents import Component, SuffixIdentifier, Type, components, launch_subprocess

from . import items, regions, Rules, web_world, SMG2Options, Connect
from .Constants.Names import region_names as regname
from .Constants.Names import item_names as itemname
from .Constants.Names import location_names as locname
from .Constants.constants import AP_WORLD_VERSION_NAME, CLIENT_VERSION, GAME_NAME
from .SMG2Options import WorldShuffle
from .EntranceRando import rules_from_er_placements
from .Patch.Patch import SMG2PlayerContainer
from .locations import LOCATION_NAME_TO_ID, get_location_names_per_category, SMG2Location
from .items import (SMG2Item, ITEM_NAME_TO_ID, get_item_names_per_category, world_green_keys, SMG2ItemData, music_map,
                    all_music_list)
from .regions import disconnect_from_option, region_list, SMG2RegionData
from .SMG2Settings import SuperMarioGalaxy2

# Module-level, computed once
PER_GAME_OPTION_NAMES = {f.name for f in fields(PerGameCommonOptions)}

# def runClient(*args):
#     from .SMG2Client import launch
#     launch_subprocess(launch, name = "SMG2 Client", args = args)
#
# components.append(Component("SMG2 Client", func=runClient, component_type=Type.CLIENT, file_identifier=SuffixIdentifier(".apsmg2")))

class SMG2World(World):
    """
    Super Mario Galaxy 2 allows you to explore the cosmos on Starship Mario.
    Mario must collect Power Stars and Grand Stars to progress through the worlds to reach World 6 in order to save
    Princess Peach from Bowser's clutches.
    """

    game = GAME_NAME
    topology_present = False
    
    web = web_world.SMG2WebWorld()
    
    #option definitions
    options_dataclass = SMG2Options.SMG2Options
    options: SMG2Options.SMG2Options
    settings: ClassVar[SuperMarioGalaxy2]

    item_name_to_id: ClassVar[dict[str, int]] = ITEM_NAME_TO_ID
    location_name_to_id: ClassVar[dict[str, int]] = LOCATION_NAME_TO_ID

    item_name_groups = get_item_names_per_category()
    location_name_groups = get_location_names_per_category()
    required_client_version = (0, 6, 7)

    trap_filler_dict: dict[str, int]
    filler_dict: dict[str, int]
    music_mapping: dict[str, str] = {}

    hint_blacklist = {"Peach"}

    def __init__(self, *args, **kwargs):
        super(SMG2World, self).__init__(*args, **kwargs)
        self.origin_region_name: str = regname.SHIP
        self.shuffled_levels: dict[str, str] = {} # Entrance Name (Galaxy Slot): Region name (Galaxy)
        self.starting_world: str = "World 1"
        self.star_block_counts: dict[str, dict[str, int]] = {}
        self.galaxy_key_items: list[SMG2Item] = []
        self.start_galaxy: str = regname.SKYOBS
        self.music_mapping: dict[int, int] = {ID: ID for ID in (list(range(0x01000000, 0x0100007F)) + list(range(0x01010000, 0x0101004C)) + list(range(0x02000000, 0x0200005E)))}
        # self.music_mapping: dict[str, str] = music_map

    def generate_early(self) -> None:
        start_inv: list[str] = [start_item.name for start_item in self.multiworld.precollected_items[self.player]]
        self.trap_filler_dict: dict[str, int] = self.options.trap_weights.value

        self.filler_dict: dict[str, int] = {k: v.default_weight for k, v in items.filler_items.items()}
        if self.options.powerup_consumables.value:
            if self.options.confirm_smg1.value == 0:
                self.options.consumable_weights.value.update({itemname.ICEFLOWER: 0})
            self.filler_dict = {**self.filler_dict, **self.options.consumable_weights.value}

        if "Random" in self.options.starbit_luma_counts.value.keys():
            random_cap: int = self.options.starbit_luma_counts.value["Random"]
            self.options.starbit_luma_counts.value = {
                "World 1 Starbit Luma": self.random.choice(range(50, random_cap)),
                "World 2 Starbit Luma": self.random.choice(range(50, random_cap)),
                "World 3 Starbit Luma": self.random.choice(range(50, random_cap)),
                "World 4 Starbit Luma": self.random.choice(range(50, random_cap)),
                "World 5 Starbit Luma": self.random.choice(range(50, random_cap)),
                "World 6 Starbit Luma": self.random.choice(range(50, random_cap)),
                "World 7 Starbit Luma": self.random.choice(range(50, random_cap))
            }
        for key in self.options.starbit_luma_counts.valid_keys:
            if key == "Random":
                continue
            if key not in self.options.starbit_luma_counts.value.keys():
                self.options.starbit_luma_counts.value.update({key: 0})

        if "Random" in self.options.coin_luma_counts.value.keys():
            random_cap: int = self.options.coin_luma_counts.value["Random"]
            self.options.coin_luma_counts.value = {
                "Fluffy Bluff Coin Luma": self.random.choice(range(random_cap)),
                "Puzzle Plank Coin Luma": self.random.choice(range(random_cap)),
                "Hightail Falls Coin Luma": self.random.choice(range(random_cap)),
                "Cosmic Cove Coin Luma": self.random.choice(range(random_cap)),
                "Cloudy Court Coin Luma": self.random.choice(range(random_cap)),
                "Clockwork Ruins Coin Luma": self.random.choice(range(random_cap)),
                "Battle Belt Coin Luma": self.random.choice(range(random_cap))
            }
        for key in self.options.coin_luma_counts.valid_keys:
            if key == "Random":
                continue
            if key not in self.options.coin_luma_counts.value.keys():
                self.options.coin_luma_counts.value.update({key: 0})

        if "Random" in self.options.final_star_blocks.value.keys():
            random_cap: int = self.options.final_star_blocks.value["Random"]
            self.options.final_star_blocks.value = Counter({
                "Final Star Block 1": self.random.choice(range(random_cap)),
                "Final Star Block 2": self.random.choice(range(random_cap)),
                "Final Star Block 3": self.random.choice(range(random_cap)),
                "Final Star Block 4": self.random.choice(range(random_cap)),
                "Final Star Block 5": self.random.choice(range(random_cap)),
                "Final Star Block 6": self.random.choice(range(random_cap)),
                "Final Star Block 7": self.random.choice(range(random_cap))
            })
        for key in self.options.final_star_blocks.valid_keys:
            if key == "Random":
                continue
            if key not in self.options.final_star_blocks.value.keys():
                self.options.final_star_blocks.value.update({key: 0})

        if self.options.music_rando.value:
            for key in self.music_mapping.keys(): # Convert to Sound ID to Sound ID table instead
                self.music_mapping[key] = self.random.choice(sorted((list(range(0x01000000, 0x0100007F)) + list(range(0x01010000, 0x0101004C)) + list(range(0x02000000, 0x0200005E)))))

        if self.options.move_rando.value:
            move_list = [move_name for move_name in list(items.move_rando.keys()) if not move_name in start_inv]
            early_move = self.random.choice(move_list)
            self.multiworld.early_items[self.player].update({early_move: 1})

        if self.options.powerup_rando.value:
            move_list = [move_name for move_name in list(items.powerup_unlocks.keys()) if not move_name in start_inv]
            early_move = self.random.choice(move_list)
            self.multiworld.early_items[self.player].update({early_move: 1})

        if self.options.goal.value < 2 and self.options.enable_green_stars.value == 2:
            raise OptionError(f"Green Star Locations cannot be locked behind a Galaxy Generator Goal. This error "
                              f"occurred in {self.player_name}'s Super Mario Galaxy 2 world. Their YAML must be fixed")
        self.star_block_counts = self.get_star_block_counts()

    def create_regions(self):
        regions.create_regions(self)

    def get_star_block_counts(self) -> dict[str, dict[str, int]]:
        """Gets all the required star block counts for each world """
        # Determine world order, whether left progressive or randomized
        star_block_copy = copy.copy(self.options.final_star_blocks.value)
        world_order: list[str] = ["World 1", "World 2", "World 3", "World 4", "World 5", "World 6", "World 7"]
        world_list_tuple: list[tuple[str, int]] = list(reversed(star_block_copy.most_common()))
        world_final_blocks: dict[str, int] = dict(world_list_tuple)
        if self.options.world_shuffle.value in [WorldShuffle.option_Keyed_Grand_Stars, WorldShuffle.option_Open]:
            world_order: list[str] = []
            self.starting_world = ("World " + list(world_final_blocks.keys())[0][17]) # Get world number from string in option
            if self.options.world_shuffle.value == WorldShuffle.option_Keyed_Grand_Stars:
                self.multiworld.push_precollected(self.create_item("Grand Star - " + self.starting_world))
            for i in range(1,6):
                world_order.append("World " + str(list(world_final_blocks.keys())[i][17])) # Get world number from string in option

        block_counts: dict[str, dict[str, int]] = {}

        # put out dict with str star block to int star count
        for world in world_order:
            world_final_block_count = world_final_blocks[f"Final Star Block {world[6]}"]
            dict_entry: dict[str, int] = {}
            match world:
                case "World 1":
                    dict_entry = {"Block 1": (max(world_final_block_count - 4, 0)),
                                  "Block 2": (max(world_final_block_count, 0))}
                case "World 6":
                    dict_entry = {"Block 1": (max(world_final_block_count - 10, 0)),
                                  "Block 2": (max(world_final_block_count - 5, 0)),
                                  "Block 3": (max(world_final_block_count, 0))}
                case "World 7":
                    dict_entry = {"Block 1": (max(world_final_block_count - 35, 0)),
                                  "Block 2": (max(world_final_block_count - 30, 0)),
                                  "Block 3": (max(world_final_block_count - 20, 0)),
                                  "Block 4": (max(world_final_block_count - 10, 0)),
                                  "Block 5": (max(world_final_block_count, 0))}
                case _:
                    dict_entry = {"Block 1": (max(world_final_block_count, 0)), }
            block_counts.update({world: dict_entry})

        return block_counts

    def set_rules(self):
        Connect.set_rules(self, self.player)
    
    def create_item(self, name: str) -> SMG2Item:
        item_data: SMG2ItemData = items.all_items_table[name] if name in items.all_items_table.keys() \
            else items.generic_event_items[name]
        item_id: int | None = self.item_name_to_id[name] if name in self.item_id_to_name else None
        item_class = item_data.classification if item_data else ItemClassification.progression
        item = items.SMG2Item(name, item_class, item_id, self.player)
        
        return item

    def get_filler_item_name(self) -> str:
        filler_weights = dict(sorted(self.filler_dict.items()))
        return self.random.choices(list(filler_weights.keys()), weights=list(filler_weights.values()), k=1)[0]

    def get_trap_item_name(self) -> str:
        filler_traps = dict(sorted(self.trap_filler_dict.items()))
        return self.random.choices(list(filler_traps.keys()), weights=list(filler_traps.values()), k=1)[0]

    def create_items(self):
        exclude = [item.name for item in self.multiworld.precollected_items[self.player]]
        local_pool: list[SMG2Item] = []
        if self.options.enable_green_stars.value > 0 and self.options.green_star_behavior != 2:
            local_pool += self.create_items_from_list([itemname.GREEN], exclude)

        if self.options.enable_green_stars.value == self.options.enable_green_stars.option_Require_Green_Star_Comet:
            local_pool += self.create_items_from_list([itemname.GREENCOMETKEY], exclude)
        elif self.options.enable_green_stars.value == self.options.enable_green_stars.option_Require_World_Green_Key:
            local_pool += self.create_items_from_list(list(world_green_keys.keys()), exclude)

        if self.options.starbit_luma_locks.value == self.options.starbit_luma_locks.option_Global:
            local_pool += self.create_items_from_list([itemname.STARBITLUMAKEY], exclude)
        elif self.options.starbit_luma_locks.value == self.options.starbit_luma_locks.option_Individual:
            local_pool += self.create_items_from_list(list(items.starbit_world_keys.keys()), exclude)

        if self.options.coin_luma_locks.value == self.options.coin_luma_locks.option_Global:
            local_pool += self.create_items_from_list([itemname.COINLUMAKEY], exclude)
        elif self.options.coin_luma_locks.value == self.options.coin_luma_locks.option_Individual:
            local_pool += self.create_items_from_list(list(items.coin_world_keys.keys()), exclude)

        if self.options.world_shuffle.value == self.options.world_shuffle.option_Keyed_Grand_Stars:
            local_pool += self.create_items_from_list(list(items.keyed_grand_stars.keys()), exclude)
        else:
            local_pool += self.create_items_from_list([itemname.GRAND], exclude)

        if self.options.powerup_rando.value:
            local_pool += self.create_items_from_list(list(items.powerup_unlocks.keys()), exclude)

        if self.options.object_rando.value:
            local_pool += self.create_items_from_list(list(items.object_unlocks.keys()), exclude)

        if self.options.move_rando.value == 1:
            local_pool += self.create_items_from_list(list(items.move_rando_prog_jump.keys()), exclude)
        elif self.options.move_rando.value == 2:
            local_pool += self.create_items_from_list(list(items.move_rando_separate_jump.keys()), exclude)

        if self.options.comet_items.value == self.options.comet_items.option_Global:
            local_pool += self.create_items_from_list([itemname.ALLCOMETSKEY], exclude)
        elif self.options.comet_items.value == self.options.comet_items.option_Type:
            local_pool += self.create_items_from_list(list(items.comet_type_keys.keys()), exclude)

        if self.options.yoshi_rando.value:
            local_pool += self.create_items_from_list(list(items.yoshi_moves.keys()), exclude)

        # if self.options.galaxy_lock.value:
        #     local_pool += self.create_items_from_list(list(items.galaxy_keys.keys()), exclude)
        
        # make sure we don't create more stars than locations, somehow
        local_pool += self.create_items_from_list([itemname.POWER], exclude)

        if self.options.launch_stars.value == 1: # defining outright for when this changes from toggle to choice
            local_pool += self.create_items_from_list(list(items.launch_star_all.keys()), exclude)

        if self.options.pipesanity.value == 1: # defining outright for when this changes from toggle to choice
            local_pool += self.create_items_from_list(list(items.pipe_all.keys()), exclude)

        # Calculate the number of additional filler items to create to fill all locations
        n_locations = len(self.multiworld.get_unfilled_locations(self.player))
        n_filler_items = n_locations - len(local_pool)
        n_trap_items = math.ceil(n_filler_items*(self.options.trap_percentage.value/100))
        n_other_filler = n_filler_items - n_trap_items

        if sum(self.trap_filler_dict.values()) > 0:  # Add filler items to the item pool. Add traps if they are on.
            for _ in range(n_trap_items):
                local_pool.append(self.create_item(self.get_trap_item_name()))

            for _ in range(n_other_filler):
                local_pool.append(self.create_item((self.get_filler_item_name())))
        else:
            for _ in range(n_filler_items):
                local_pool.append(self.create_item((self.get_filler_item_name())))

        self.multiworld.itempool += local_pool

    def create_items_from_list(self, item_names: list[str], excluded_items: list[str]) -> list[SMG2Item]:
        created_items: list[SMG2Item] = []
        for item in item_names:
            copies = max(0, items.all_items_table[item].default_count - excluded_items.count(item))
            created_items += [self.create_item(item) for _ in range(copies)]
        return created_items

    def connect_entrances(self) -> None:
        if self.options.galaxy_shuffle.value:
            # Disconnect entrances based on options choice. Also ensures first available slot is a major galaxy
            disconnect_from_option(self)
            # Run randomize entrances, but do not get pairings - we create our own method for them
            randomize_entrances(self, True, {0: [0]})
        # Apply rules to newly formed entrances based on within-world access, regardless of randomization
        rules_from_er_placements(self)

    def pre_fill(self) -> None:
        visualize_regions(self.get_region(self.origin_region_name), "SMG2_region_graph.puml",show_entrance_names=True)

    def fill_slot_data(self) -> Mapping[str, Any]:
        # If you need access to the player's chosen options on the client side, there is a helper for that.
        slot_data: dict = {}

        # This gets all the names of the options from both the world's option class and the inherited class,
        #   since this world's options inherit from PerGameCommonOptions, there will be duplicates.
        # HOWEVER, rather than just doing GameOptions.__annotations__ and getting it directly that way,
        #   you would automatically filter out death_link for example and... well im just lazy lol
        for f in sorted(fields(self.options), key=lambda f: f.name):
            if f.name in PER_GAME_OPTION_NAMES:
                continue

            # Skip options explicitly slot_req = False
            option = getattr(self.options, f.name)
            if getattr(option, "slot_req", True) is False:
                continue

            slot_data[f.name] = option.value
            slot_data["galaxy_map"] = self.shuffled_levels
            slot_data["star_block_counts"] = self.star_block_counts

        return slot_data

    @classmethod
    def stage_fill_hook(cls, multiworld: MultiWorld, progitempool: list[Item], usefulitempool: list[Item],
        filleritempool: list[Item], fill_locations: list[Location]) -> None:

        # Credit to @Mysteryem for this hook and the sort_func.
        game_players = multiworld.get_game_players(cls.game)
        # Get all player IDs that require either power stars to complete their goal or green stars
        smg2_excessive_prog_items = {player for player in game_players if
            multiworld.worlds[player].options.stars_to_finish > 0 or multiworld.worlds[player].options.green_stars_to_finish > 0}
        # Get the player IDs of those that are using minimal accessibility.
        smg2_minimal_players = {player for player in game_players
            if multiworld.worlds[player].options.accessibility == "minimal"}

        def sort_func(item: Item):
            # Credit once again for @Mysteryem for this function AND very nice description
            if item.player in smg2_excessive_prog_items and item.name in ["Power Star", "Green Star"]:
                if item.player in smg2_minimal_players:
                    # For minimal players, place goal macguffins first. This helps prevent fill from dumping logically
                    # relevant items into unreachable locations and reducing the number of reachable locations to fewer
                    # than the number of items remaining to be placed.
                    #
                    # Placing only the non-required goal macguffins first or slightly more than the number of
                    # non-required goal macguffins first was also tried, but placing all goal macguffins first seems to
                    # give fill the best chance of succeeding.
                    #
                    # All power stars and green stars are given the *deprioritized* classification for minimal players,
                    # which avoids them being placed on priority locations, which would otherwise occur due to them
                    # being sorted to be placed first. They also skip progression balancing in larger multiworlds.
                    return 1
                else:
                    # For non-minimal players, place goal macguffins last. This helps prevent fill from filling most/all
                    # reachable locations with the goal macguffins that are only required for the goal.
                    return -1
            else:
                # Python sorting is stable, so this will leave everything else in its original order.
                return 0

        progitempool.sort(key=sort_func)

    # def post_fill(self) -> None:
    #     if not self.options.galaxy_lock.value:
    #         return
    #
    #     starting_galaxy_key_loc = self.multiworld.find_item_locations(f"{self.start_galaxy} Key", self.player)[0]
    #     if starting_galaxy_key_loc.player not in self.multiworld.groups:
    #         starting_galaxy_key_loc.item.location = None
    #         starting_galaxy_key_loc.item = self.create_item(self.get_filler_item_name())
    #         starting_galaxy_key_loc.item.location = starting_galaxy_key_loc

    # Output options, locations and doors for patcher TODO correct for SMG2
    def generate_output(self, output_directory: str):
        # Output seed name and slot number to seed RNG in randomizer client
        output_data: dict = {
            AP_WORLD_VERSION_NAME: CLIENT_VERSION,
            "Seed": self.multiworld.seed,
            "Slot": self.player,
            "Name": self.player_name,
            "Options": {},
            "Locations": {},
            "Galaxies": self.shuffled_levels,
            "Star Block Counts": self.star_block_counts,
            "Hints": {},
            "Music Map": self.music_mapping
        }

        # Output relevant options to file
        for field in fields(self.options):
            if field.name == "plando_items":
                continue
            output_data["Options"][field.name] = getattr(self.options, field.name).value
            if isinstance(output_data["Options"][field.name], set):
                output_data["Options"][field.name] = list(output_data["Options"][field.name])
        # output_data["Options"]["mario_colors"] = getattr(self.options, "mario_colors").value

        # Output which item has been placed at each location
        for location in list(smgloc for smgloc in self.get_locations() if isinstance(smgloc, SMG2Location)):
            if location.address is None:
                continue
            if location.item.code is None:
                item_info = {
                    "player": location.item.player,
                    "player_name": self.multiworld.worlds[location.item.player].player_name,
                    "name": location.item.name,
                    "game": self.game,
                    "classification": location.item.classification,
                    "location_id": self.location_name_to_id[location.name],
                    # "type": location.type,
                }
            elif location.item:
                loc_region: SMG2RegionData = region_list[location.parent_region.name]
                item_info = {
                    "player": location.item.player,
                    "name": location.item.name,
                    "game": location.item.game,
                    "classification": location.item.classification.name,
                    "location_id": self.location_name_to_id[location.name],
                    #"type": location.type,
                }
            else:
                item_info = {"name": "Nothing", "game": self.game, "classification": "filler"}
            output_data["Locations"][location.name] = item_info
        # Outputs the plando details to our expected output file
        # Create the output path based on the current player + expected patch file ending.
        patch_path = os.path.join(output_directory,
            f"{self.multiworld.get_out_file_name_base(self.player)}{SMG2PlayerContainer.patch_file_ending}")
        # Create a zip (container) that will contain all the necessary output files for us to use during patching.
        smg_container: SMG2PlayerContainer = SMG2PlayerContainer(output_data, patch_path, self.player_name, self.player)
        # Write the expected output zip container to the Generated Seed folder.
        smg_container.write()
        
