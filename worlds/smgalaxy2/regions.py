import copy
from typing import NamedTuple, Optional, TYPE_CHECKING

from BaseClasses import Region, Entrance, MultiWorld
from entrance_rando import disconnect_entrance_for_randomization
from rule_builder.rules import CanReachLocation

from .Constants.Names import region_names as regname
from .Constants.Names import location_names as locname
from .items import SMG2Item
from .locations import (SMG2Location, base_stars_locations, SMG2LocationData, green_star_locations, COMETMEDAL_loc,
    event_locations, mailtoad_locations, checkpoint_loc_table, hungry_luma_loc, passenger_loc, all_location_table,
                        pipe_locations, lumalee_locations, launch_star_locs, bonus_teleporter_locations,
                        first_powerup_locations)

if TYPE_CHECKING:
    from . import SMG2World

class SMG2RegionData(NamedTuple):
    type: str  # type of randomization for GER
    entrance_regions: Optional[list[str]] # Regions with entrances to this one
    exit_regions: Optional[list[str]] # Regions with entrances from this one
    region_offset: Optional[int] = None
    in_game_name: Optional[str] = None
    galaxy_id: Optional[int] = None

class SMGRegion(Region):
    game: str = "Super Mario Galaxy 2"
    region_data: SMG2RegionData

    def __init__(self, region_name: str, region_data: SMG2RegionData, player: int, multiworld: MultiWorld):
        super().__init__(region_name, player, multiworld)
        self.region_data = region_data

major_entr_list: list[str] = ["World 1 Slot 1 Galaxy", "World 1 Slot 2 Galaxy", "World 1 Slot 3 Galaxy",
                              "World 1 Slot 4 Galaxy", "World 2 Slot 1 Galaxy", "World 2 Slot 2 Galaxy",
                              "World 2 Slot 3 Galaxy", "World 2 Slot 4 Galaxy", "World 3 Slot 1 Galaxy",
                              "World 3 Slot 2 Galaxy", "World 3 Slot 3 Galaxy", "World 3 Slot 4 Galaxy",
                              "World 4 Slot 1 Galaxy", "World 4 Slot 2 Galaxy", "World 4 Slot 3 Galaxy",
                              "World 4 Slot 4 Galaxy", "World 5 Slot 1 Galaxy", "World 5 Slot 2 Galaxy",
                              "World 5 Slot 3 Galaxy", "World 5 Slot 4 Galaxy", "World 6 Slot 1 Galaxy",
                              "World 6 Slot 2 Galaxy", "World 6 Slot 3 Galaxy", "World 6 Slot 4 Galaxy"]

boss_entr_list: list[str] = ["World 1 Slot 7 Galaxy", "World 2 Slot 7 Galaxy", "World 3 Slot 7 Galaxy",
                             "World 4 Slot 7 Galaxy", "World 5 Slot 7 Galaxy"]

ggen_entr: list[str] = ["World 6 Slot 7 Galaxy"]

gal_minor_entr_list: list[str] = ["World 1 Slot 6 Galaxy", "World 2 Slot 5 Galaxy", "World 3 Slot 5 Galaxy",
                                  "World 4 Slot 6 Galaxy", "World 5 Slot 5 Galaxy", "World 6 Slot 6 Galaxy"]

luma_entr_list: list[str] = ["World 1 Slot 5 Galaxy", "World 2 Slot 6 Galaxy", "World 3 Slot 6 Galaxy",
                            "World 4 Slot 5 Galaxy", "World 5 Slot 6 Galaxy", "World 6 Slot 5 Galaxy", "World 7 Slot 6 Galaxy"]

special_entr_list: list[str] = ["World 7 Slot 1 Galaxy", "World 7 Slot 2 Galaxy", "World 7 Slot 3 Galaxy",
                                "World 7 Slot 4 Galaxy", "World 7 Slot 5 Galaxy"]

grand_entr: list[str] = ["World 7 Slot 7 Galaxy"]

all_galaxy_slots: list[str] = (major_entr_list + gal_minor_entr_list + luma_entr_list + boss_entr_list
                               + special_entr_list + ggen_entr + grand_entr)

# TODO Replace in game name for galaxies, or remove entirely
region_list: dict[str, SMG2RegionData] = {
    regname.SHIP: SMG2RegionData("Main", [], [], 0),
    regname.SHIP2: SMG2RegionData("Main", [], [], 1),
    regname.SHIPLEFTEAR: SMG2RegionData("Main", [], []),
    regname.SHIPSTARSHROOM: SMG2RegionData("Main", [], []),
    regname.WORLD1: SMG2RegionData("World", [regname.SHIP], []),
    regname.WORLD2: SMG2RegionData("World", [regname.SHIP], []),
    regname.WORLD5: SMG2RegionData("World", [regname.SHIP], []),
    regname.WORLD3: SMG2RegionData("World", [regname.SHIP], []),
    regname.WORLD4: SMG2RegionData("World", [regname.SHIP], []),
    regname.WORLD6: SMG2RegionData("World", [regname.SHIP], []),
    regname.SHIPINSIDE: SMG2RegionData("Main", [regname.SHIP], []),
    regname.WORLD7: SMG2RegionData("World", [regname.SHIP], []),
    # Hungry Luma Galaxies
    regname.FLIPSWAP: SMG2RegionData("Luma", [regname.WORLD1], [], 0x0, "HeavensDoorGalaxy", 2),
    regname.HONEYBLOOM: SMG2RegionData("Luma", [regname.WORLD2], [], 0x14, "BeltConveyerExGalaxy", 3),
    regname.BEATBLOCK: SMG2RegionData("Luma", [regname.WORLD3], [], 0x2C, "CocoonExGalaxy", 4),
    regname.SWEETMYS: SMG2RegionData("Luma", [regname.WORLD4], [], 0x44, "TearDropGalaxy", 5),
    regname.FLEETGLIDE: SMG2RegionData("Luma", [regname.WORLD5], [], 0x90, "FishTunnelGalaxy", 6),
    regname.FLASHBLACK: SMG2RegionData("Luma", [regname.WORLD6], [], 0x78, "TransformationExGalaxy", 7),
    regname.FLIPOUT: SMG2RegionData("Luma", [regname.WORLD7], [], 0x60, "SnowCapsuleGalaxy", 8),
    # Boss Galaxies
    regname.BOWJR1: SMG2RegionData("Boss", [regname.WORLD1], [], 0x18, "TriLegLv1Galaxy", 9),
    regname.BOWJR2: SMG2RegionData("Boss", [regname.WORLD3], [], 0x4C, "KoopaJrShipLv1Galaxy", 10),
    regname.BOWJR3: SMG2RegionData("Boss", [regname.WORLD5], [], 0x7C, "FloaterOtaKingGalaxy", 11), # Dome 5
    regname.BOWSER1: SMG2RegionData("Boss", [regname.WORLD2], [], 0x30, "KoopaBattleVs1Galaxy", 12),
    regname.BOWSER2: SMG2RegionData("Boss", [regname.WORLD4], [], 0x64, "KoopaBattleVs2Galaxy", 13),
    regname.BOWSER3: SMG2RegionData("Goal", [regname.WORLD6], [], 0x94, "KoopaBattleVs3Galaxy", 14),
    # Major Galaxies
    regname.SKYOBS: SMG2RegionData("Major", [regname.WORLD1], [], 0x4, "EggStarGalaxy", 15),
    regname.GOODEGG: SMG2RegionData("Major", [regname.WORLD1], [], 0x4, "EggStarGalaxy", 16),
    regname.SPINDIG: SMG2RegionData("Major", [regname.WORLD1], [], 0x8, "HoneyBeeKingdomGalaxy", 17),
    regname.FLUFFBLUFF: SMG2RegionData("Major", [regname.WORLD1], [], 0x1C, "StarDustGalaxy", 18),
    regname.PUZZPLAN: SMG2RegionData("Major", [regname.WORLD2], [], 0x24, "BattleShipGalaxy", 19),
    regname.HIGHTAIL: SMG2RegionData("Major", [regname.WORLD2], [], 0x34, "HeavenlyBeachGalaxy", 20),
    regname.BOULBOWL: SMG2RegionData("Major", [regname.WORLD2], [], 0x3C, "PhantomGalaxy", 21),
    regname.COSMICO: SMG2RegionData("Major", [regname.WORLD2], [],  0x50, "CosmosGardenGalaxy", 22),
    regname.TALLTRUNK: SMG2RegionData("Major", [regname.WORLD3], [], 0x54, "IceVolcanoGalaxy", 23),
    regname.CLOUCOUR: SMG2RegionData("Major", [regname.WORLD3], [], 0x5C, "SandClockGalaxy", 24),
    regname.HAUNHALL: SMG2RegionData("Major", [regname.WORLD3], [], 0x68, "ReverseKingdomGalaxy", 25),
    regname.FREEFLAKE: SMG2RegionData("Major", [regname.WORLD3], [], 0x6C, "OceanRingGalaxy", 26),
    regname.SUPMASS: SMG2RegionData("Major", [regname.WORLD4], [], 0x74, "FactoryGalaxy", 27),
    regname.FLIPVILL: SMG2RegionData("Major", [regname.WORLD4], [], 0x80, "OceanPhantomCaveGalaxy", 28),
    regname.STARBEACH: SMG2RegionData("Major", [regname.WORLD4], [], 0x84, "CannonFleetGalaxy", 29),
    regname.CHOMWORK: SMG2RegionData("Major", [regname.WORLD4], [], 0x8C, "HellProminenceGalaxy", 30),
    regname.SPACSTOR: SMG2RegionData("Major", [regname.WORLD5], [], 0x8C, "HellProminenceGalaxy", 31),
    regname.SLIPSAND: SMG2RegionData("Major", [regname.WORLD5], [], 0x8C, "HellProminenceGalaxy", 32),
    regname.SHIVBURN: SMG2RegionData("Major", [regname.WORLD5], [], 0x8C, "HellProminenceGalaxy", 33),
    regname.BOOMOON: SMG2RegionData("Major", [regname.WORLD5], [], 0x8C, "HellProminenceGalaxy", 34),
    regname.MELTY: SMG2RegionData("Major", [regname.WORLD6], [], 0x8C, "HellProminenceGalaxy", 35),
    regname.CLOCKWORK: SMG2RegionData("Major", [regname.WORLD6], [], 0x8C, "HellProminenceGalaxy", 36),
    regname.WHOMPFORT: SMG2RegionData("Major", [regname.WORLD6], [], 0x8C, "HellProminenceGalaxy", 37),
    regname.BATTLEBELT: SMG2RegionData("Major", [regname.WORLD6], [], 0x8C, "HellProminenceGalaxy", 38),
    # Minor Galaxies
    regname.RIGHTDOWN: SMG2RegionData("Minor", [regname.WORLD1], [], 0xC, "SurfingLv1Galaxy", 39),
    regname.WILDGLIDE: SMG2RegionData("Minor", [regname.WORLD2], [], 0x20, "TamakoroExLv1Galaxy", 40),
    regname.ROLLMAST: SMG2RegionData("Minor", [regname.WORLD3], [], 0x38, "CubeBubbleExLv1Galaxy", 41),
    regname.HONEYHOP: SMG2RegionData("Minor", [regname.WORLD4], [], 0x40, "OceanFloaterLandGalaxy", 42),
    regname.UPDOWN: SMG2RegionData("Minor", [regname.WORLD5], [], 0x58, "HoneyBeeExGalaxy", 43),
    regname.SLIMSPRI: SMG2RegionData("Minor", [regname.WORLD6], [], 0x58, "HoneyBeeExGalaxy", 44),
    # World S Galaxies
    regname.MARIO: SMG2RegionData("Special", [regname.WORLD7], [], 0x58, "HoneyBeeExGalaxy", 45),
    regname.ROLLCOAST: SMG2RegionData("Special", [regname.WORLD7], [], 0x58, "HoneyBeeExGalaxy", 46),
    regname.TWISTTRI: SMG2RegionData("Special", [regname.WORLD7], [], 0x58, "HoneyBeeExGalaxy", 47),
    regname.STONECYC: SMG2RegionData("Special", [regname.WORLD7], [], 0x58, "HoneyBeeExGalaxy", 48),
    regname.BOSSBLITZ: SMG2RegionData("Special", [regname.WORLD7], [], 0x94, "KoopaBattleVs3Galaxy", 49),
    regname.GRANDMASTER: SMG2RegionData("Goal", [regname.WORLD7], [], 0x58, "HoneyBeeExGalaxy", 50),
    # Planetoids
    regname.SKYOBS1STARTTOPSIDE:        SMG2RegionData("Planet", [], []),
    regname.SKYOBS2STARTTOPSIDE:        SMG2RegionData("Planet", [], []),
    regname.SKYOBS3STARTTOPSIDE:        SMG2RegionData("Planet", [], []),
    regname.SKYOBS1STARTBOTTOM:         SMG2RegionData("Planet", [], []),
    regname.SKYOBS2STARTBOTTOM:         SMG2RegionData("Planet", [], []),
    regname.SKYOBS3STARTBOTTOM:         SMG2RegionData("Planet", [], []),
    regname.SKYOBS1TOPOFHOUSE:          SMG2RegionData("Planet", [], []),
    regname.SKYOBS2TOPOFHOUSE:          SMG2RegionData("Planet", [], []),
    regname.SKYOBS3TOPOFHOUSE:          SMG2RegionData("Planet", [], []),
    regname.SKYOBS1GREENHILL:           SMG2RegionData("Planet", [], []),
    regname.SKYOBS1OCTOBONUS:           SMG2RegionData("Planet", [], []),
    regname.SKYOBS2OCTOBONUS:           SMG2RegionData("Planet", [], []),
    regname.SKYOBS1MINIPLANETS:         SMG2RegionData("Planet", [], []),
    regname.SKYOBS1CYLINDER:            SMG2RegionData("Planet", [], []),
    regname.SKYOBS3CYLINDER:            SMG2RegionData("Planet", [], []),
    regname.SKYOBS1BEFOREBOSS:          SMG2RegionData("Planet", [], []),
    regname.SKYOBS1BOSS:                SMG2RegionData("Planet", [], []),
    regname.SKYOBS3BOSS:                SMG2RegionData("Planet", [], []),
    regname.SKYOBS2SKYFLEET:            SMG2RegionData("Planet", [], []),
    regname.SKYOBS2FLIPSWITCH:          SMG2RegionData("Planet", [], []),
    regname.SKYOBS2GRASSFLEET:          SMG2RegionData("Planet", [], []),
    regname.SKYOBS1GSTAR1:              SMG2RegionData("Planet", [], []),
    regname.TALLTRUNK1BIGTREE:          SMG2RegionData("Planet", [], []),
    regname.TALLTRUNK1PIRANHABONUS:     SMG2RegionData("Planet", [], []),
    regname.TALLTRUNK1LOG:              SMG2RegionData("Planet", [], []),
    regname.TALLTRUNK1DICEPIPE:         SMG2RegionData("Planet", [], []),
    regname.TALLTRUNK1WOODCIRCLE:       SMG2RegionData("Planet", [], []),
    regname.TALLTRUNK2BIGTREE:          SMG2RegionData("Planet", [], []),
    regname.TALLTRUNK2PIRANHABONUS:     SMG2RegionData("Planet", [], []),
    regname.TALLTRUNK2SLIDE:            SMG2RegionData("Planet", [], []),
    regname.TALLTRUNK2SLIDEND:          SMG2RegionData("Planet", [], []),
    regname.TALLTRUNK3PCOINSLIDE:       SMG2RegionData("Planet", [], []),
    regname.TALLTRUNK3PCOINEND:         SMG2RegionData("Planet", [], []),
    regname.CLOUCOUR1LANDING:           SMG2RegionData("Planet", [], []),
    regname.CLOUCOUR1CYMBAL:            SMG2RegionData("Planet", [], []),
    regname.CLOUCOUR1TOWERS:            SMG2RegionData("Planet", [], []),
    regname.CLOUCOUR1PARAGOOMBONUS:     SMG2RegionData("Planet", [], []),
    regname.CLOUCOUR3PCOINS:            SMG2RegionData("Planet", [], []),
    regname.CLOUCOUR1CASTLE:            SMG2RegionData("Planet", [], []),
    regname.CLOUCOUR2LANDING:           SMG2RegionData("Planet", [], []),
    regname.CLOUCOUR2CASTLE1:           SMG2RegionData("Planet", [], []),
    regname.CLOUCOUR2CASTLE2:           SMG2RegionData("Planet", [], []),
    regname.CLOUCOUR2FINAL:             SMG2RegionData("Planet", [], []),
    regname.SUPMASS1START:              SMG2RegionData("Planet", [], []),
    regname.SUPMASS1PIPES:              SMG2RegionData("Planet", [], []),
    regname.SUPMASS1THWOMPS:            SMG2RegionData("Planet", [], []),
    regname.SUPMASS1GSTAR2:             SMG2RegionData("Planet", [], []),
    regname.SUPMASS1KOOPAS:             SMG2RegionData("Planet", [], []),
    regname.SUPMASS1STARCHIPS:          SMG2RegionData("Planet", [], []),
    regname.SUPMASS1GARDEN:             SMG2RegionData("Planet", [], []),
    regname.SUPMASS1WIGGLERS:           SMG2RegionData("Planet", [], []),
    regname.FLIPVILL1MAZESTART:         SMG2RegionData("Planet", [], []),
    regname.FLIPVILL1MAZEBOTTOM:        SMG2RegionData("Planet", [], []),
    regname.FLIPVILL1MAZEBACK:          SMG2RegionData("Planet", [], []),
    regname.FLIPVILL1COMETMEDAL:        SMG2RegionData("Planet", [], []),
    regname.FLIPVILL1TWIRLIP:           SMG2RegionData("Planet", [], []),
    regname.FLIPVILL1MAZETOP:           SMG2RegionData("Planet", [], []),
    regname.FLIPVILL1WANWANSTART:       SMG2RegionData("Planet", [], []),
    regname.FLIPVILL1WANWANALLEY:       SMG2RegionData("Planet", [], []),
    regname.FLIPVILL1WANWANLANE:        SMG2RegionData("Planet", [], []),
    regname.FLIPVILL1WANWANBACK:        SMG2RegionData("Planet", [], []),
    regname.FLIPVILL1LIFTSTART:         SMG2RegionData("Planet", [], []),
    regname.FLIPVILL1LIFTBELOW:         SMG2RegionData("Planet", [], []),
    regname.FLIPVILL1LIFTTOP:           SMG2RegionData("Planet", [], []),
    regname.FLIPVILL1STARSHROOM:        SMG2RegionData("Planet", [], []),
    regname.FLIPVILL1GLAM:              SMG2RegionData("Planet", [], []),
    regname.FLIPVILL1STAR:              SMG2RegionData("Planet", [], []),
    regname.FLIPVILL2MAZESTART:         SMG2RegionData("Planet", [], []),
    regname.FLIPVILL2MAZEBOTTOM:        SMG2RegionData("Planet", [], []),
    regname.FLIPVILL2MAZEBACK:          SMG2RegionData("Planet", [], []),
    regname.FLIPVILL2TWIRLIP:           SMG2RegionData("Planet", [], []),
    regname.FLIPVILL2MAZETOP:           SMG2RegionData("Planet", [], []),
    regname.FLIPVILL2MAZELAUNCH:        SMG2RegionData("Planet", [], []),
    regname.FLIPVILL2TOWERSTART:        SMG2RegionData("Planet", [], []),
    regname.FLIPVILL2TOWERBELOW:        SMG2RegionData("Planet", [], []),
    regname.FLIPVILL2PIPE:              SMG2RegionData("Planet", [], []),
    regname.FLIPVILL2GRAVITYSTART:      SMG2RegionData("Planet", [], []),
    regname.FLIPVILL2GRAVITYMAIN:       SMG2RegionData("Planet", [], []),
    regname.FLIPVILL3TOWER:             SMG2RegionData("Planet", [], []),
    regname.FLIPVILL3GRAVITY:           SMG2RegionData("Planet", [], []),
    regname.SPACSTOR1PULL:              SMG2RegionData("Planet", [], []),
    regname.SPACSTOR1SATELLITE:         SMG2RegionData("Planet", [], []),
    regname.SPACSTOR1REDCANOUT:         SMG2RegionData("Planet", [], []),
    regname.SPACSTOR1REDCANIN:          SMG2RegionData("Planet", [], []),
    regname.SPACSTOR1TOPMAN:            SMG2RegionData("Planet", [], []),
    regname.SPACSTOR1PULLPATH:          SMG2RegionData("Planet", [], []),
    regname.SPACSTOR2PULL:              SMG2RegionData("Planet", [], []),
    regname.SPACSTOR2TOPTOWERBASE:      SMG2RegionData("Planet", [], []),
    regname.SPACSTOR2TOPTOWER:          SMG2RegionData("Planet", [], []),
    regname.SPACSTOR2COINROOM:          SMG2RegionData("Planet", [], []),
    regname.SPACSTOR2GSTAR2:            SMG2RegionData("Planet", [], []),
    regname.SLIPSAND1LONG:              SMG2RegionData("Planet", [], []),
    regname.SLIPSAND1COINROOM:          SMG2RegionData("Planet", [], []),
    regname.SLIPSAND1CUBE:              SMG2RegionData("Planet", [], []),
    regname.SLIPSAND1SLIDE:             SMG2RegionData("Planet", [], []),
    regname.SLIPSAND1BOSS:              SMG2RegionData("Planet", [], []),
    regname.SLIPSAND2LONG1:             SMG2RegionData("Planet", [], []),
    regname.SLIPSAND2GRAV:              SMG2RegionData("Planet", [], []),
    regname.SLIPSAND2LONG2:             SMG2RegionData("Planet", [], []),
    regname.SLIPSAND2LONG3:             SMG2RegionData("Planet", [], []),
    regname.SLIPSAND2BIRD:              SMG2RegionData("Planet", [], []),
    regname.SLIPSAND3BOSS:              SMG2RegionData("Planet", [], []),
    regname.SHIVBURN1VOLCANO:           SMG2RegionData("Planet", [], []),
    regname.SHIVBURN3CHIMP:             SMG2RegionData("Planet", [], []),
    regname.SHIVBURN1LAVA:              SMG2RegionData("Planet", [], []),
    regname.SHIVBURN1FIREICE:           SMG2RegionData("Planet", [], []),
    regname.SHIVBURN1TOAD:              SMG2RegionData("Planet", [], []),
    regname.SHIVBURN1BOSS:              SMG2RegionData("Planet", [], []),
    regname.SHIVBURN2TOAD:              SMG2RegionData("Planet", [], []),
    regname.SHIVBURN2ROMP:              SMG2RegionData("Planet", [], []),
    regname.FLEETGLIDE1START:           SMG2RegionData("Planet", [], []),
    regname.FLEETGLIDE1COURSE:          SMG2RegionData("Planet", [], []),
    regname.FLEETGLIDE2START:           SMG2RegionData("Planet", [], []),
    regname.FLEETGLIDE2COURSE:          SMG2RegionData("Planet", [], []),
    regname.BOOMOON1DARK:               SMG2RegionData("Planet", [], []),
    regname.BOOMOON1GOOMBONUS:          SMG2RegionData("Planet", [], []),
    regname.BOOMOON1POISON:             SMG2RegionData("Planet", [], []),
    regname.BOOMOON1MOON:               SMG2RegionData("Planet", [], []),
    regname.BOOMOON1POPUP:              SMG2RegionData("Planet", [], []),
    regname.BOOMOON2DARK:               SMG2RegionData("Planet", [], []),
    regname.BOOMOON2GOOMBONUS:          SMG2RegionData("Planet", [], []),
    regname.BOOMOON2TOWER:              SMG2RegionData("Planet", [], []),
    regname.GOODEGG1LANDING:            SMG2RegionData("Planet", [], []),
    regname.GOODEGG1OCTOBONUS:          SMG2RegionData("Planet", [], []),
    regname.GOODEGG1EARTH:              SMG2RegionData("Planet", [], []),
    regname.GOODEGG1TOWER:              SMG2RegionData("Planet", [], []),
    regname.GOODEGG1FOSSIL:             SMG2RegionData("Planet", [], []),
    regname.GOODEGGGSTAR1:              SMG2RegionData("Planet", [], []),
    regname.GOODEGGGSTAR2:              SMG2RegionData("Planet", [], []),
    regname.GOODEGG2LANDING:            SMG2RegionData("Planet", [], []),
    regname.GOODEGG2SHOOTING:           SMG2RegionData("Planet", [], []),
    regname.GOODEGG2ORBITS:             SMG2RegionData("Planet", [], []),
    regname.GOODEGG2MARBLE:             SMG2RegionData("Planet", [], []),
    regname.GOODEGG2BOSS:               SMG2RegionData("Planet", [], []),
    regname.GOODEGG3LANDING:            SMG2RegionData("Planet", [], []),
    regname.UPDOWNCASTLE:               SMG2RegionData("Planet", [], []),
    regname.UPDOWNINSTART:              SMG2RegionData("Planet", [], []),
    regname.UPDOWNINEND:                SMG2RegionData("Planet", [], []),
    regname.UPDOWNFIRE:                 SMG2RegionData("Planet", [], []),
    regname.UPDOWNGRAV:                 SMG2RegionData("Planet", [], []),
    regname.UPDOWNBREAKER:              SMG2RegionData("Planet", [], []),
    regname.BOOMBUNK1HAMMER:            SMG2RegionData("Planet", [], []),
    regname.BOOMBUNK1BOOMER:            SMG2RegionData("Planet", [], []),
    regname.BOOMBUNK1CHECK:             SMG2RegionData("Planet", [], []),
    regname.BOOMBUNK1PLAT:              SMG2RegionData("Planet", [], []),
    regname.BOOMBUNK1BOSS:              SMG2RegionData("Planet", [], []),
    regname.BOOMBUNK2HAMMER:            SMG2RegionData("Planet", [], []),
    regname.BOOMBUNK2BOOMER:            SMG2RegionData("Planet", [], []),
    regname.BOOMBUNK2CHECK:             SMG2RegionData("Planet", [], []),
    regname.BOOMBUNK2DARK:              SMG2RegionData("Planet", [], []),
    regname.BOOMBUNK2BOSS:              SMG2RegionData("Planet", [], []),
    regname.SPINDIG1TETRA:              SMG2RegionData("Planet", [], []),
    regname.SPINDIG1DRILL:              SMG2RegionData("Planet", [], []),
    regname.SPINDIG1STEEL:              SMG2RegionData("Planet", [], []),
    regname.SPINDIG1BONUS:              SMG2RegionData("Planet", [], []),
    regname.SPINDIG1DIRTT:              SMG2RegionData("Planet", [], []),
    regname.SPINDIG1BOSS:               SMG2RegionData("Planet", [], []),
    regname.SPINDIG1TOADS:              SMG2RegionData("Planet", [], []),
    regname.SPINDIG2TETRA:              SMG2RegionData("Planet", [], []),
    regname.SPINDIG2DARKT:              SMG2RegionData("Planet", [], []),
    regname.SPINDIG2DARKIN1:            SMG2RegionData("Planet", [], []),
    regname.SPINDIG2DARKIN2:            SMG2RegionData("Planet", [], []),
    regname.SPINDIG2DARKB:              SMG2RegionData("Planet", [], []),
    regname.SPINDIG2BTOAD:              SMG2RegionData("Planet", [], []),
    regname.SPINDIG2SQUARE:             SMG2RegionData("Planet", [], []),
    regname.SPINDIG3BOSS:               SMG2RegionData("Planet", [], []),
    regname.FLUFFBLUFF1LANDING:         SMG2RegionData("Planet", [], []),
    regname.FLUFFBLUFF1BIGTREE:         SMG2RegionData("Planet", [], []),
    regname.FLUFFBLUFF1COINROOM:        SMG2RegionData("Planet", [], []),
    regname.FLUFFBLUFF1BUILDING:        SMG2RegionData("Planet", [], []),
    regname.FLUFFBLUFF1BIGCLOUD:        SMG2RegionData("Planet", [], []),
    regname.FLUFFBLUFF1CLIFF1:          SMG2RegionData("Planet", [], []),
    regname.FLUFFBLUFF1CLIFF2:          SMG2RegionData("Planet", [], []),
    regname.FLUFFBLUFF1WATER:           SMG2RegionData("Planet", [], []),
    regname.FLUFFBLUFF1CLOUDCLIMB:      SMG2RegionData("Planet", [], []),
    regname.FLUFFBLUFF1TREECLIMB:       SMG2RegionData("Planet", [], []),
    regname.FLUFFBLUFF2LANDING:         SMG2RegionData("Planet", [], []),
    regname.FLUFFBLUFF3TOWER:           SMG2RegionData("Planet", [], []),
    regname.FLUFFBLUFF2BUILDING:        SMG2RegionData("Planet", [], []),
    regname.FLUFFBLUFF2CLIFF:           SMG2RegionData("Planet", [], []),
    regname.FLUFFBLUFF2TREE:            SMG2RegionData("Planet", [], []),
    regname.FLIPSWAP1START:             SMG2RegionData("Planet", [], []),
    regname.FLIPSWAP1ELECF:             SMG2RegionData("Planet", [], []),
    regname.FLIPSWAP1CHOMP:             SMG2RegionData("Planet", [], []),
    regname.FLIPSWAP1STAR:              SMG2RegionData("Planet", [], []),
    regname.FLIPSWAP2START:             SMG2RegionData("Planet", [], []),
    regname.FLIPSWAP21UPPLAT:           SMG2RegionData("Planet", [], []),
    regname.FLIPSWAP2ELECF:             SMG2RegionData("Planet", [], []),
    regname.FLIPSWAP2CHOMP:             SMG2RegionData("Planet", [], []),
    regname.FLIPSWAP2STAR:              SMG2RegionData("Planet", [], []),
    regname.RIGHTDOWNLANDING:           SMG2RegionData("Planet", [], []),
    regname.RIGHTDOWNCORRIDOR:          SMG2RegionData("Planet", [], []),
    regname.RIGHTDOWNBONUS:             SMG2RegionData("Planet", [], []),
    regname.RIGHTDOWNCOINROOM:          SMG2RegionData("Planet", [], []),
    regname.RIGHTDOWNBREAKER:           SMG2RegionData("Planet", [], []),
    regname.RIGHTDOWNCHOMP:             SMG2RegionData("Planet", [], []),
    regname.RIGHTDOWNFLOWER:            SMG2RegionData("Planet", [], []),
    regname.RIGHTDOWNTOPVIEW:           SMG2RegionData("Planet", [], []),
    regname.RIGHTDOWNFINAL:             SMG2RegionData("Planet", [], []),
    regname.RIGHTDOWNABOVE:             SMG2RegionData("Planet", [], []),
    regname.FIREFLOT1LANDING:           SMG2RegionData("Planet", [], []),
    regname.FIREFLOT1CASTLE:            SMG2RegionData("Planet", [], []),
    regname.FIREFLOT1LAVA:              SMG2RegionData("Planet", [], []),
    regname.FIREFLOT1BOSS:              SMG2RegionData("Planet", [], []),
    regname.FIREFLOT2BOSS:              SMG2RegionData("Planet", [], []),
    regname.MELTY1LANDING:              SMG2RegionData("Planet", [], []),
    regname.MELTY3CHIMP:                SMG2RegionData("Planet", [], []),
    regname.MELTY1MAGMAARG:             SMG2RegionData("Planet", [], []),
    regname.MELTY1LAVAWAVE1:            SMG2RegionData("Planet", [], []),
    regname.MELTY1LAVAWAVE2:            SMG2RegionData("Planet", [], []),
    regname.MELTY1LAVAWAVE3:            SMG2RegionData("Planet", [], []),
    regname.MELTY1MAGMAW:               SMG2RegionData("Planet", [], []),
    regname.MELTY2LANDING:              SMG2RegionData("Planet", [], []),
    regname.MELTY2BOWLING:              SMG2RegionData("Planet", [], []),
    regname.CLOCKWORK1COGS:             SMG2RegionData("Planet", [], []),
    regname.CLOCKWORK1PUSH:             SMG2RegionData("Planet", [], []),
    regname.CLOCKWORK1WHEELSB:          SMG2RegionData("Planet", [], []),
    regname.CLOCKWORK1WHEELST:          SMG2RegionData("Planet", [], []),
    regname.CLOCKWORK1COINROOM:         SMG2RegionData("Planet", [], []),
    regname.CLOCKWORK2COGS:             SMG2RegionData("Planet", [], []),
    regname.CLOCKWORK3HAMMER:           SMG2RegionData("Planet", [], []),
    regname.CLOCKWORK3HAMMERTOP:        SMG2RegionData("Planet", [], []),
    regname.WHOMP1FORT:                 SMG2RegionData("Planet", [], []),
    regname.WHOMP1UNDER:                SMG2RegionData("Planet", [], []),
    regname.WHOMP1BONUS:                SMG2RegionData("Planet", [], []),
    regname.WHOMP2BONUS:                SMG2RegionData("Planet", [], []),
    regname.WHOMP2FORT:                 SMG2RegionData("Planet", [], []),
    regname.WHOMP3FORT:                 SMG2RegionData("Planet", [], []),
    regname.BATTBELT1GOOM:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT1LAVA:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT1URCH:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT1CRAB:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT1PTOA:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT1PUMP:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT1PUMI:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT1RTOA:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT1ICEP:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT3BOSS:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT1MOLE:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT1MOLI:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT1CHOM:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT2GOOM:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT2LAVA:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT2URCH:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT2CRAB:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT2PTOA:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT2PUMP:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT2PUMI:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT2RTOA:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT2ICEP:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT2MOLE:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT2MOLI:              SMG2RegionData("Planet", [], []),
    regname.BATTBELT2CHOM:              SMG2RegionData("Planet", [], []),
    regname.FLASHBLACK1TOWER:           SMG2RegionData("Planet", [], []),
    regname.FLASHBLACK1PATH:            SMG2RegionData("Planet", [], []),
    regname.FLASHBLACK2PATH:            SMG2RegionData("Planet", [], []),
    regname.SLIMSPRI1MOUTH1:            SMG2RegionData("Planet", [], []),
    regname.SLIMSPRI1CAVE1:             SMG2RegionData("Planet", [], []),
    regname.SLIMSPRI1MOUTH2:            SMG2RegionData("Planet", [], []),
    regname.SLIMSPRI1CAVE2:             SMG2RegionData("Planet", [], []),
    regname.SLIMSPRI1CHESTROOM:         SMG2RegionData("Planet", [], []),
    regname.SLIMSPRI2MOUTH1:            SMG2RegionData("Planet", [], []),
    regname.SLIMSPRI2CAVE1:             SMG2RegionData("Planet", [], []),
    regname.SLIMSPRI2MOUTH2:            SMG2RegionData("Planet", [], []),
    regname.SLIMSPRI2CAVE2:             SMG2RegionData("Planet", [], []),
    regname.GALGEN1LANDING:             SMG2RegionData("Planet", [], []),
    regname.GALGEN1HAMMER:              SMG2RegionData("Planet", [], []),
    regname.GALGEN1VOLCANO:             SMG2RegionData("Planet", [], []),
    regname.GALGEN1LAVACYL:             SMG2RegionData("Planet", [], []),
    regname.GALGEN1TOWER:               SMG2RegionData("Planet", [], []),
    regname.GALGEN1YOSHI:               SMG2RegionData("Planet", [], []),
    regname.GALGEN1DASHCAS:             SMG2RegionData("Planet", [], []),
    regname.GALGEN1LAVASNA:             SMG2RegionData("Planet", [], []),
    regname.GALGEN1STATUE:              SMG2RegionData("Planet", [], []),
    regname.GALGEN1THEDOOR:             SMG2RegionData("Planet", [], []),
    regname.GALGEN1BOSS:                SMG2RegionData("Planet", [], []),
    regname.GALGEN2LANDING:             SMG2RegionData("Planet", [], []),
    regname.GALGEN2BOOMER:              SMG2RegionData("Planet", [], []),
    regname.GALGEN2VOLCANO:             SMG2RegionData("Planet", [], []),
    regname.GALGEN2LAVACYL:             SMG2RegionData("Planet", [], []),
    regname.GALGEN2TOWER:               SMG2RegionData("Planet", [], []),
    regname.GALGEN2YOSHI:               SMG2RegionData("Planet", [], []),
    regname.GALGEN2DASHCAS:             SMG2RegionData("Planet", [], []),
    regname.GALGEN2LAVASNA:             SMG2RegionData("Planet", [], []),
    regname.GALGEN2STATUE:              SMG2RegionData("Planet", [], []),
    regname.MARIOSQ1RIGHT:              SMG2RegionData("Planet", [], []),
    regname.MARIOSQ1LEFT:               SMG2RegionData("Planet", [], []),
    regname.MARIOSQ1MAIN:               SMG2RegionData("Planet", [], []),
    regname.MARIOSQ2RIGHT:              SMG2RegionData("Planet", [], []),
    regname.MARIOSQ2LEFT:               SMG2RegionData("Planet", [], []),
    regname.MARIOSQ2MAIN:               SMG2RegionData("Planet", [], []),
    regname.TWISTY1PLAT1:               SMG2RegionData("Planet", [], []),
    regname.TWISTY1PLAT2:               SMG2RegionData("Planet", [], []),
    regname.TWISTY1PLAT3:               SMG2RegionData("Planet", [], []),
    regname.TWISTY1PLAT4:               SMG2RegionData("Planet", [], []),
    regname.TWISTY2PLAT1:               SMG2RegionData("Planet", [], []),
    regname.TWISTY2PLAT2:               SMG2RegionData("Planet", [], []),
    regname.TWISTY2PLAT3:               SMG2RegionData("Planet", [], []),
    regname.TWISTY2PLAT4:               SMG2RegionData("Planet", [], []),
    regname.GRANDMASTER1YOSHI:          SMG2RegionData("Planet", [], []),
    regname.GRANDMASTER1SWITCH:         SMG2RegionData("Planet", [], []),
    regname.GRANDMASTER1CLOUD:          SMG2RegionData("Planet", [], []),
    regname.GRANDMASTER1SWAP:           SMG2RegionData("Planet", [], []),
    regname.GRANDMASTER1PULL:           SMG2RegionData("Planet", [], []),
    regname.GRANDMASTER1BROS1:          SMG2RegionData("Planet", [], []),
    regname.GRANDMASTER1BROS2:          SMG2RegionData("Planet", [], []),
    regname.GRANDMASTER2YOSHI:          SMG2RegionData("Planet", [], []),
    regname.GRANDMASTER2SWITCH:         SMG2RegionData("Planet", [], []),
    regname.GRANDMASTER2CLOUD:          SMG2RegionData("Planet", [], []),
    regname.GRANDMASTER2SWAP:           SMG2RegionData("Planet", [], []),
    regname.GRANDMASTER2PULL:           SMG2RegionData("Planet", [], []),
    regname.GRANDMASTER2BROS1:          SMG2RegionData("Planet", [], []),
    regname.GRANDMASTER2BROS2:          SMG2RegionData("Planet", [], []),
    regname.GRANDMASTER2ROSA:           SMG2RegionData("Planet", [], []),
    regname.COSMIC1LANDING:             SMG2RegionData("Planet", [], []),
    regname.COSMIC1POOL:                SMG2RegionData("Planet", [], []),
    regname.COSMIC3WATER:               SMG2RegionData("Planet", [], []),
    regname.COSMIC1WATERFA:             SMG2RegionData("Planet", [], []),
    regname.COSMIC1DICEROOM:            SMG2RegionData("Planet", [], []),
    regname.COSMIC2LANDING:             SMG2RegionData("Planet", [], []),
    regname.COSMIC2INPIPE:              SMG2RegionData("Planet", [], []),
    regname.COSMIC2WATERPA:             SMG2RegionData("Planet", [], []),
    regname.COSMIC2TOADSHI:             SMG2RegionData("Planet", [], []),
    regname.COSMIC2WATERPL1:            SMG2RegionData("Planet", [], []),
    regname.COSMIC2WATERPL2:            SMG2RegionData("Planet", [], []),
    regname.LAVALAIR1LANDING:           SMG2RegionData("Planet", [], []),
    regname.LAVALAIR1LAVACYL1:          SMG2RegionData("Planet", [], []),
    regname.LAVALAIR1LAVACYL2:          SMG2RegionData("Planet", [], []),
    regname.LAVALAIR1LAVAPLA1B:         SMG2RegionData("Planet", [], []),
    regname.LAVALAIR1LAVAPLA1W:         SMG2RegionData("Planet", [], []),
    regname.LAVALAIR1LAVAPLA2C:         SMG2RegionData("Planet", [], []),
    regname.LAVALAIR1LAVAPLA2S:         SMG2RegionData("Planet", [], []),
    regname.LAVALAIR1BOSSPLA:           SMG2RegionData("Planet", [], []),
    regname.LAVALAIR2LANDING:           SMG2RegionData("Planet", [], []),
    regname.LAVALAIR2LAVACYL1:          SMG2RegionData("Planet", [], []),
    regname.LAVALAIR2LAVACYL2:          SMG2RegionData("Planet", [], []),
    regname.LAVALAIR2LAVAPLA1B:         SMG2RegionData("Planet", [], []),
    regname.LAVALAIR2LAVAPLA1W:         SMG2RegionData("Planet", [], []),
    regname.LAVALAIR2LAVAPLA2C:         SMG2RegionData("Planet", [], []),
    regname.LAVALAIR2LAVAPLA2S:         SMG2RegionData("Planet", [], []),
    regname.BOSSBLITZ1DINOPIR:          SMG2RegionData("Planet", [], []),
    regname.BOSSBLITZ1KINGKAL:          SMG2RegionData("Planet", [], []),
    regname.BOSSBLITZ1MAJORBU:          SMG2RegionData("Planet", [], []),
    regname.BOSSBLITZ1BOULDER:          SMG2RegionData("Planet", [], []),
    regname.BOSSBLITZ1TINYMET:          SMG2RegionData("Planet", [], []),
    regname.BOSSBLITZ1FIREDIN:          SMG2RegionData("Planet", [], []),
    regname.BOSSBLITZ2DINOPIR:          SMG2RegionData("Planet", [], []),
    regname.BOSSBLITZ2KINGKAL:          SMG2RegionData("Planet", [], []),
    regname.BOSSBLITZ2MAJORBU:          SMG2RegionData("Planet", [], []),
    regname.BOSSBLITZ2BOULDER:          SMG2RegionData("Planet", [], []),
    regname.BOSSBLITZ2TINYMET:          SMG2RegionData("Planet", [], []),
    regname.BOSSBLITZ2FIREDIN:          SMG2RegionData("Planet", [], []),
    regname.ROLLCOAST1START:            SMG2RegionData("Planet", [], []),
    regname.ROLLCOAST1ROAD:             SMG2RegionData("Planet", [], []),
    regname.ROLLCOAST2START:            SMG2RegionData("Planet", [], []),
    regname.ROLLCOAST2ROAD:             SMG2RegionData("Planet", [], []),
    regname.STONECYC1:                  SMG2RegionData("Planet", [], []),
    regname.STONECYC2:                  SMG2RegionData("Planet", [], []),
    regname.FLIPOUT1LANDING:            SMG2RegionData("Planet", [], []),
    regname.FLIPOUT1CLIMB:              SMG2RegionData("Planet", [], []),
    regname.FLIPOUT2LANDING:            SMG2RegionData("Planet", [], []),
    regname.FLIPOUT2CLIMB:              SMG2RegionData("Planet", [], []),
    regname.PUZZPLAN1BLOCK:             SMG2RegionData("Planet", [], []),
    regname.PUZZPLAN1GROUND:            SMG2RegionData("Planet", [], []),
    regname.PUZZPLAN1GRUZZY:            SMG2RegionData("Planet", [], []),
    regname.PUZZPLAN3BUGISL:            SMG2RegionData("Planet", [], []),
    regname.PUZZPLAN3BUGABO:            SMG2RegionData("Planet", [], []),
    regname.PUZZPLAN1COINRO:            SMG2RegionData("Planet", [], []),
    regname.PUZZPLAN1SAWBLA:            SMG2RegionData("Planet", [], []),
    regname.PUZZPLAN1CHECKP:            SMG2RegionData("Planet", [], []),
    regname.PUZZPLAN1MANDIB:            SMG2RegionData("Planet", [], []),
    regname.PUZZPLAN2GRUZZY:            SMG2RegionData("Planet", [], []),
    regname.PUZZPLAN2COINRO:            SMG2RegionData("Planet", [], []),
    regname.HAUNHALL1HALLWAY:           SMG2RegionData("Planet", [], []),
    regname.HAUNHALL1JACKBON:           SMG2RegionData("Planet", [], []),
    regname.HAUNHALL1DISAPPE:           SMG2RegionData("Planet", [], []),
    regname.HAUNHALL1BULBBER:           SMG2RegionData("Planet", [], []),
    regname.HAUNHALL2HALLWAY:           SMG2RegionData("Planet", [], []),
    regname.HAUNHALL2JACKBON:           SMG2RegionData("Planet", [], []),
    regname.HAUNHALL2CREEPYC:           SMG2RegionData("Planet", [], []),
    regname.HAUNHALL2CREEPYH:           SMG2RegionData("Planet", [], []),
    regname.HAUNHALL3CREEPYH:           SMG2RegionData("Planet", [], []),
    regname.FREEFLAK1LOGCABI:           SMG2RegionData("Planet", [], []),
    regname.FREEFLAK1SNOWBYH:           SMG2RegionData("Planet", [], []),
    regname.FREEFLAK3CHIMP:             SMG2RegionData("Planet", [], []),
    regname.FREEFLAK1SLIDELA:           SMG2RegionData("Planet", [], []),
    regname.FREEFLAK1LAVASNO:           SMG2RegionData("Planet", [], []),
    regname.FREEFLAK2LOGCABI:           SMG2RegionData("Planet", [], []),
    regname.FREEFLAK2SNOWBYH:           SMG2RegionData("Planet", [], []),
    regname.FREEFLAK2WHITOUT:           SMG2RegionData("Planet", [], []),
    regname.FREEFLAK2DICEROOM:          SMG2RegionData("Planet", [], []),
    regname.FREEFLAK2SORBHEA:           SMG2RegionData("Planet", [], []),
    regname.FREEFLAK2SORBETT:           SMG2RegionData("Planet", [], []),
    regname.HONEYBLOOM1LANDING:         SMG2RegionData("Planet", [], []),
    regname.HONEYBLOOM1SECRET:          SMG2RegionData("Planet", [], []),
    regname.HONEYBLOOM1WALL2:           SMG2RegionData("Planet", [], []),
    regname.HONEYBLOOM1WALL3:           SMG2RegionData("Planet", [], []),
    regname.HONEYBLOOM1HONELOG:         SMG2RegionData("Planet", [], []),
    regname.ROLLMAST1LANDING:           SMG2RegionData("Planet", [], []),
    regname.ROLLMAST1PAINTBR:           SMG2RegionData("Planet", [], []),
    regname.ROLLMAST1ELEVATO:           SMG2RegionData("Planet", [], []),
    regname.ROLLMAST1SAWBLAD:           SMG2RegionData("Planet", [], []),
    regname.ROLLMAST1SILVERC:           SMG2RegionData("Planet", [], []),
    regname.ROLLMAST2LANDING:           SMG2RegionData("Planet", [], []),
    regname.ROLLMAST2PAINTBR:           SMG2RegionData("Planet", [], []),
    regname.ROLLMAST2ELEVATO:           SMG2RegionData("Planet", [], []),
    regname.ROLLMAST2BOMBOMB:           SMG2RegionData("Planet", [], []),
    regname.ROLLMAST2SILVERC:           SMG2RegionData("Planet", [], []),
    regname.BEATBLOK1:                  SMG2RegionData("Planet", [], []),
    regname.BEATBLOK2:                  SMG2RegionData("Planet", [], []),
    regname.FEARFLET1LANDING:           SMG2RegionData("Planet", [], []),
    regname.FEARFLET1UNDERGR:           SMG2RegionData("Planet", [], []),
    regname.FEARFLET1BULLETB:           SMG2RegionData("Planet", [], []),
    regname.FEARFLET1AIRSHIP:           SMG2RegionData("Planet", [], []),
    regname.FEARFLET1MEGAHAM:           SMG2RegionData("Planet", [], []),
    regname.FEARFLET2MEGAHAM:           SMG2RegionData("Planet", [], []),
    regname.HIGHTAIL1LANDING:           SMG2RegionData("Planet", [], []),
    regname.HIGHTAIL1GIANTRA:           SMG2RegionData("Planet", [], []),
    regname.HIGHTAIL1PLATDAS:           SMG2RegionData("Planet", [], []),
    regname.HIGHTAIL1DASHWAL1:          SMG2RegionData("Planet", [], []),
    regname.HIGHTAIL1DASHWAL2:          SMG2RegionData("Planet", [], []),
    regname.HIGHTAIL1BONUS:             SMG2RegionData("Planet", [], []),
    regname.HIGHTAIL3SILVERS:           SMG2RegionData("Planet", [], []),
    regname.HIGHTAIL2LANDING:           SMG2RegionData("Planet", [], []),
    regname.HIGHTAIL2GIANTRA:           SMG2RegionData("Planet", [], []),
    regname.HIGHTAIL2PLATDAS:           SMG2RegionData("Planet", [], []),
    regname.HIGHTAIL2DASHWAL1:          SMG2RegionData("Planet", [], []),
    regname.HIGHTAIL2DASHWAL2:          SMG2RegionData("Planet", [], []),
    regname.HIGHTAILGSTAR1:             SMG2RegionData("Planet", [], []),
    regname.HIGHTAILGSTAR2:             SMG2RegionData("Planet", [], []),
    regname.HIGHTAILGSTAR3:             SMG2RegionData("Planet", [], []),
    regname.BOULBOWL1CRYSTAL:           SMG2RegionData("Planet", [], []),
    regname.BOULBOWL1FALLING:           SMG2RegionData("Planet", [], []),
    regname.BOULBOWL1BOULDER:           SMG2RegionData("Planet", [], []),
    regname.BOULBOWL1DICEROOM:          SMG2RegionData("Planet", [], []),
    regname.BOULBOWL1DODECAH:           SMG2RegionData("Planet", [], []),
    regname.BOULBOWL1BOSS:              SMG2RegionData("Planet", [], []),
    regname.BOULBOWL2ASTEROI:           SMG2RegionData("Planet", [], []),
    regname.BOULBOWL2CAGEPLA:           SMG2RegionData("Planet", [], []),
    regname.WILDGLIDE1START:            SMG2RegionData("Planet", [], []),
    regname.WILDGLIDE1COURSE:           SMG2RegionData("Planet", [], []),
    regname.WILDGLIDE2START:            SMG2RegionData("Planet", [], []),
    regname.WILDGLIDE2COURSE:           SMG2RegionData("Planet", [], []),
    regname.SUPMASS2START:              SMG2RegionData("Planet", [], []),
    regname.SUPMASS2PIPES:              SMG2RegionData("Planet", [], []),
    regname.SUPMASS2THWOMPS:            SMG2RegionData("Planet", [], []),
    regname.SUPMASS2KOOPAS:             SMG2RegionData("Planet", [], []),
    regname.SUPMASS2STARCHIPS:          SMG2RegionData("Planet", [], []),
    regname.SUPMASS2GARDEN:             SMG2RegionData("Planet", [], []),
    regname.SUPMASS2WIGGLERS:           SMG2RegionData("Planet", [], []),
    regname.STARBEACH1WATER:            SMG2RegionData("Planet", [], []),
    regname.STARBEACH1MAIN:             SMG2RegionData("Planet", [], []),
    regname.STARBEACH1BONUS:            SMG2RegionData("Planet", [], []),
    regname.STARBEACH1COINR:            SMG2RegionData("Planet", [], []),
    regname.STARBEACH2WATER:            SMG2RegionData("Planet", [], []),
    regname.STARBEACH2MAIN:             SMG2RegionData("Planet", [], []),
    regname.STARBEACH2BONUS:            SMG2RegionData("Planet", [], []),
    regname.STARBEACH2COINR:            SMG2RegionData("Planet", [], []),
    regname.STARBEACH2DEEPW:            SMG2RegionData("Planet", [], []),
    regname.STARBEACH3MAIN:             SMG2RegionData("Planet", [], []),
    regname.CHOMWORK1START:             SMG2RegionData("Planet", [], []),
    regname.CHOMWORK1ROLLING:           SMG2RegionData("Planet", [], []),
    regname.CHOMWORK1BONUS:             SMG2RegionData("Planet", [], []),
    regname.CHOMWORK1FLIPSWAP:          SMG2RegionData("Planet", [], []),
    regname.CHOMWORK1LAVA:              SMG2RegionData("Planet", [], []),
    regname.CHOMWORK2START:             SMG2RegionData("Planet", [], []),
    regname.CHOMWORK2ROLLING:           SMG2RegionData("Planet", [], []),
    regname.CHOMWORK2TOWER:             SMG2RegionData("Planet", [], []),
    regname.CHOMWORK3LAVA:              SMG2RegionData("Planet", [], []),
    regname.SWEETMYS1START:             SMG2RegionData("Planet", [], []),
    regname.SWEETMYS1COOKIE:            SMG2RegionData("Planet", [], []),
    regname.SWEETMYS1CHOCO:             SMG2RegionData("Planet", [], []),
    regname.SWEETMYS1BISCUIT:           SMG2RegionData("Planet", [], []),
    regname.SWEETMYS1SWITCHES:          SMG2RegionData("Planet", [], []),
    regname.SWEETMYS2START:             SMG2RegionData("Planet", [], []),
    regname.SWEETMYS2COOKIE:            SMG2RegionData("Planet", [], []),
    regname.SWEETMYS2CHOCO:             SMG2RegionData("Planet", [], []),
    regname.SWEETMYS2BISCUIT:           SMG2RegionData("Planet", [], []),
    regname.SWEETMYS2END:               SMG2RegionData("Planet", [], []),
    regname.HONEYHOP1START:             SMG2RegionData("Planet", [], []),
    regname.HONEYHOP1POND:              SMG2RegionData("Planet", [], []),
    regname.HONEYHOP1CLOUDS:            SMG2RegionData("Planet", [], []),
    regname.HONEYHOP1QBBASE:            SMG2RegionData("Planet", [], []),
    regname.HONEYHOP1QBBUBBLE:          SMG2RegionData("Planet", [], []),
    regname.HONEYHOP1QBTOP:             SMG2RegionData("Planet", [], []),
    regname.HONEYHOP2QBBASE:            SMG2RegionData("Planet", [], []),
    regname.HONEYHOP2QBBUBBLE:          SMG2RegionData("Planet", [], []),
    regname.HONEYHOP2QBTOP:             SMG2RegionData("Planet", [], []),
    regname.GRAVGAUN1LANDING:           SMG2RegionData("Planet", [], []),
    regname.GRAVGAUN1WATERCO:           SMG2RegionData("Planet", [], []),
    regname.GRAVGAUN1WHOMPWA:           SMG2RegionData("Planet", [], []),
    regname.GRAVGAUN1DOORTOD:           SMG2RegionData("Planet", [], []),
    regname.GRAVGAUN1BOSSARE:           SMG2RegionData("Planet", [], []),
    regname.GRAVGAUNGSTAR1:             SMG2RegionData("Planet", [], []),
    regname.GRAVGAUNGSTAR2:             SMG2RegionData("Planet", [], []),
    regname.GRAVGAUN2LANDING:           SMG2RegionData("Planet", [], []),
    regname.GRAVGAUN2WATERCO:           SMG2RegionData("Planet", [], []),
    regname.GRAVGAUN2WHOMPWA:           SMG2RegionData("Planet", [], []),
    regname.HONEYHOP1DICEROOM:          SMG2RegionData("Planet", [], []),
    regname.GOODEGG3MUDDY:              SMG2RegionData("Planet", [], []),
    regname.SWEETMYS1CAKE:              SMG2RegionData("Planet", [], []),
    regname.GOODEGG1MUDDY:              SMG2RegionData("Planet", [], []),
    regname.GOODEGG2MUDDY:              SMG2RegionData("Planet", [], []),
    regname.GOODEGG2BONUS:          SMG2RegionData("Planet", [], []),
    regname.SPINDIG2BONUS:              SMG2RegionData("Planet", [], []),
    regname.FIRSTSUPASTAR:              SMG2RegionData("Special Powerup", [], []),
    regname.FIRSTFIREFLOWER:              SMG2RegionData("Special Powerup", [], []),
    regname.FIRSTBEEMARIO:              SMG2RegionData("Special Powerup", [], []),
    regname.FIRSTSPRING:              SMG2RegionData("Special Powerup", [], []),
    regname.FIRSTBOOMARIO:              SMG2RegionData("Special Powerup", [], []),
    regname.FIRSTCLOUD:              SMG2RegionData("Special Powerup", [], []),
    regname.FIRSTROCK:              SMG2RegionData("Special Powerup", [], []),
    regname.FIRSTSPINDRILL:              SMG2RegionData("Special Powerup", [], []),
}

major_galaxy_list: list[str] = [key for key, data in region_list.items() if data.type == "Major"]

minor_galaxy_list: list[str] = [key for key, data in region_list.items() if data.type == "Minor"]

boss_galaxy_list: list[str] = [key for key, data in region_list.items() if data.type == "Boss"]

luma_galaxy_list: list[str] = [key for key, data in region_list.items() if data.type == "Luma"]

specials_galaxy_list: list[str] = [key for key, data in region_list.items() if data.type == "Special"]

def by_type_shuffle(world: "SMG2World", entrances: list, galaxies: list[str]):
    for entrance in entrances:
        slot = world.get_entrance(entrance)
        galaxy = world.get_region(world.random.choice(sorted(galaxies)))
        galaxies.remove(galaxy.name)
        er_target: Entrance = {e.name: e for e in galaxy.entrances}[galaxy.name]
        galaxy.entrances.remove(er_target)
        slot.connect(galaxy)

def create_regions(world: "SMG2World"): #TODO Correctly add locations
    for region_name in region_list.keys():
        world.multiworld.regions.append(SMGRegion(region_name, region_list[region_name], world.player, world.multiworld))

    create_locations(base_stars_locations, world)
    create_locations(COMETMEDAL_loc, world)
    create_locations(checkpoint_loc_table, world)
    create_locations(hungry_luma_loc, world)
    create_locations(lumalee_locations, world)
    for loc, data in event_locations.items():
        world.get_region(data.region).add_event(loc, data.locked_item, data.default_access,
                                                location_type=SMG2Location, item_type=SMG2Item)

    # match case Goal to place item on correct location. Case 4 is placed earlier
    match world.options.goal.value:
        case 0 | 1:
            world.multiworld.get_location(locname.GALAXYGENSTAR1, world.player).place_locked_item(
                world.create_item("Peach"))
            world.multiworld.get_location(locname.GALAXYGENSTAR1, world.player).address = None
        case 2:
            world.multiworld.get_location(locname.GRANDMASTSTAR1, world.player).place_locked_item(
                world.create_item("Peach"))
            world.multiworld.get_location(locname.GRANDMASTSTAR1, world.player).address = None
        case 3:
            world.multiworld.get_location(locname.GRANDMASTSTAR2, world.player).place_locked_item(
                world.create_item("Peach"))
            world.multiworld.get_location(locname.GRANDMASTSTAR2, world.player).address = None
        case 4:
            world.get_region(regname.SHIP).add_event("Boss Rush Goal", "Peach",
                                                     (CanReachLocation(locname.FIREFLOTSTAR1)
                                                      & CanReachLocation(locname.LAVALAIRSTAR1)
                                                      & CanReachLocation(locname.FEARFLETSTAR1)
                                                      & CanReachLocation(locname.BOOMBUNKSTAR1)
                                                      & CanReachLocation(locname.GRAVGAUNSTAR1)
                                                      & CanReachLocation(locname.GALAXYGENSTAR1)))

    if world.options.enable_green_stars.value > 0: # Fix for Green star locations
        create_locations(green_star_locations, world, True)

    if world.options.powerup_rando.value:
        create_locations(first_powerup_locations, world)

    if world.options.mailtoad_letters.value:
        create_locations(mailtoad_locations, world)

    if world.options.passengers.value:
        create_locations(passenger_loc, world)

    if world.options.launch_stars.value:
        create_locations(launch_star_locs, world)

    if world.options.pipesanity.value:
        create_locations(pipe_locations, world)

    if world.options.bonus_teleporters.value:
        create_locations(bonus_teleporter_locations, world)

def create_region(name: str, world: "SMG2World") -> Region:
    return Region(name, world.player, world.multiworld, name)

def create_locations(locs: dict[str, SMG2LocationData], world: "SMG2World", skip_rules: bool=False):
    for name, data in locs.items():
        reg = world.get_region(data.region)
        location = SMG2Location(world.player, name, list(all_location_table.keys()).index(name), reg)
        if data.default_access is not None and skip_rules == False:
            world.set_rule(location, data.default_access)

        reg.locations += [location]

def disconnect_from_option(world: "SMG2World"):
    if "Bosses" in world.options.galaxy_shuffle.value or "Full" in world.options.galaxy_shuffle.value:
        disconnect_entrance_for_randomization(world.get_entrance("World 1 Slot 7 Galaxy"), 0, regname.BOWJR1)
        disconnect_entrance_for_randomization(world.get_entrance("World 2 Slot 7 Galaxy"), 0, regname.BOWSER1)
        disconnect_entrance_for_randomization(world.get_entrance("World 3 Slot 7 Galaxy"), 0, regname.BOWJR2)
        disconnect_entrance_for_randomization(world.get_entrance("World 4 Slot 7 Galaxy"), 0, regname.BOWSER2)
        disconnect_entrance_for_randomization(world.get_entrance("World 5 Slot 7 Galaxy"), 0, regname.BOWJR3)
        if world.options.goal.value > 1:
            disconnect_entrance_for_randomization(world.get_entrance(ggen_entr[0]), 0, regname.BOWSER3)
        if world.options.galaxy_shuffle_type.value == 0:
            bg_list: list[str] = copy.deepcopy(boss_galaxy_list)
            bg_entr_list: list[str] = copy.deepcopy(boss_entr_list)
            if world.options.goal.value > 1:
                bg_list += [regname.BOWSER3]
                bg_entr_list += ggen_entr
            by_type_shuffle(world, bg_entr_list, bg_list)
    if "World Majors" in world.options.galaxy_shuffle.value or "Full" in world.options.galaxy_shuffle.value:
        disconnect_entrance_for_randomization(world.get_entrance("World 1 Slot 1 Galaxy"), 0, regname.SKYOBS)
        disconnect_entrance_for_randomization(world.get_entrance("World 2 Slot 1 Galaxy"), 0, regname.PUZZPLAN)
        disconnect_entrance_for_randomization(world.get_entrance("World 3 Slot 1 Galaxy"), 0, regname.TALLTRUNK)
        disconnect_entrance_for_randomization(world.get_entrance("World 4 Slot 1 Galaxy"), 0, regname.SUPMASS)
        disconnect_entrance_for_randomization(world.get_entrance("World 5 Slot 1 Galaxy"), 0, regname.SPACSTOR)
        disconnect_entrance_for_randomization(world.get_entrance("World 6 Slot 1 Galaxy"), 0, regname.MELTY)
        disconnect_entrance_for_randomization(world.get_entrance("World 1 Slot 2 Galaxy"), 0, regname.GOODEGG)
        disconnect_entrance_for_randomization(world.get_entrance("World 1 Slot 3 Galaxy"), 0, regname.SPINDIG)
        disconnect_entrance_for_randomization(world.get_entrance("World 1 Slot 4 Galaxy"), 0, regname.FLUFFBLUFF)
        disconnect_entrance_for_randomization(world.get_entrance("World 2 Slot 2 Galaxy"), 0, regname.HIGHTAIL)
        disconnect_entrance_for_randomization(world.get_entrance("World 2 Slot 3 Galaxy"), 0, regname.BOULBOWL)
        disconnect_entrance_for_randomization(world.get_entrance("World 2 Slot 4 Galaxy"), 0, regname.COSMICO)
        disconnect_entrance_for_randomization(world.get_entrance("World 3 Slot 2 Galaxy"), 0, regname.CLOUCOUR)
        disconnect_entrance_for_randomization(world.get_entrance("World 3 Slot 3 Galaxy"), 0, regname.HAUNHALL)
        disconnect_entrance_for_randomization(world.get_entrance("World 3 Slot 4 Galaxy"), 0, regname.FREEFLAKE)
        disconnect_entrance_for_randomization(world.get_entrance("World 4 Slot 2 Galaxy"), 0, regname.FLIPVILL)
        disconnect_entrance_for_randomization(world.get_entrance("World 4 Slot 3 Galaxy"), 0, regname.STARBEACH)
        disconnect_entrance_for_randomization(world.get_entrance("World 4 Slot 4 Galaxy"), 0, regname.CHOMWORK)
        disconnect_entrance_for_randomization(world.get_entrance("World 5 Slot 2 Galaxy"), 0, regname.SLIPSAND)
        disconnect_entrance_for_randomization(world.get_entrance("World 5 Slot 3 Galaxy"), 0, regname.SHIVBURN)
        disconnect_entrance_for_randomization(world.get_entrance("World 5 Slot 4 Galaxy"), 0, regname.BOOMOON)
        disconnect_entrance_for_randomization(world.get_entrance("World 6 Slot 2 Galaxy"), 0, regname.CLOCKWORK)
        disconnect_entrance_for_randomization(world.get_entrance("World 6 Slot 3 Galaxy"), 0, regname.WHOMPFORT)
        disconnect_entrance_for_randomization(world.get_entrance("World 6 Slot 4 Galaxy"), 0, regname.BATTLEBELT)

        major_list_copy = copy.deepcopy(major_galaxy_list)
        major_entr_list_copy = copy.deepcopy(major_entr_list)
        if world.options.galaxy_shuffle_type.value != 2:
            by_type_shuffle(world, major_entr_list_copy, major_list_copy)

    if "World Minors" in world.options.galaxy_shuffle.value or "Full" in world.options.galaxy_shuffle.value:
        disconnect_entrance_for_randomization(world.get_entrance("World 1 Slot 6 Galaxy"), 0, regname.RIGHTDOWN)
        disconnect_entrance_for_randomization(world.get_entrance("World 2 Slot 5 Galaxy"), 0, regname.WILDGLIDE)
        disconnect_entrance_for_randomization(world.get_entrance("World 3 Slot 5 Galaxy"), 0, regname.ROLLMAST)
        disconnect_entrance_for_randomization(world.get_entrance("World 5 Slot 5 Galaxy"), 0, regname.UPDOWN)
        disconnect_entrance_for_randomization(world.get_entrance("World 6 Slot 6 Galaxy"), 0, regname.SLIMSPRI)
        disconnect_entrance_for_randomization(world.get_entrance("World 4 Slot 6 Galaxy"), 0, regname.HONEYHOP)
        if world.options.galaxy_shuffle_type.value == 0:
            by_type_shuffle(world, copy.deepcopy(gal_minor_entr_list), copy.deepcopy(minor_galaxy_list))
    if "Hungry Lumas" in world.options.galaxy_shuffle.value or "Full" in world.options.galaxy_shuffle.value:
        disconnect_entrance_for_randomization(world.get_entrance("World 2 Slot 6 Galaxy"), 0, regname.HONEYBLOOM)
        disconnect_entrance_for_randomization(world.get_entrance("World 3 Slot 6 Galaxy"), 0, regname.BEATBLOCK)
        disconnect_entrance_for_randomization(world.get_entrance("World 4 Slot 5 Galaxy"), 0, regname.SWEETMYS)
        disconnect_entrance_for_randomization(world.get_entrance("World 5 Slot 6 Galaxy"), 0, regname.FLEETGLIDE)
        disconnect_entrance_for_randomization(world.get_entrance("World 6 Slot 5 Galaxy"), 0, regname.FLASHBLACK)
        disconnect_entrance_for_randomization(world.get_entrance("World 7 Slot 6 Galaxy"), 0, regname.FLIPOUT)
        disconnect_entrance_for_randomization(world.get_entrance("World 1 Slot 5 Galaxy"), 0, regname.FLIPSWAP)
        if world.options.galaxy_shuffle_type.value == 0:
            by_type_shuffle(world, copy.deepcopy(luma_entr_list), copy.deepcopy(luma_galaxy_list))
    if "World S Specials" in world.options.galaxy_shuffle.value or "Full" in world.options.galaxy_shuffle.value:
        disconnect_entrance_for_randomization(world.get_entrance("World 7 Slot 1 Galaxy"), 0, regname.MARIO)
        disconnect_entrance_for_randomization(world.get_entrance("World 7 Slot 2 Galaxy"), 0, regname.ROLLCOAST)
        disconnect_entrance_for_randomization(world.get_entrance("World 7 Slot 3 Galaxy"), 0, regname.TWISTTRI)
        disconnect_entrance_for_randomization(world.get_entrance("World 7 Slot 4 Galaxy"), 0, regname.STONECYC)
        disconnect_entrance_for_randomization(world.get_entrance("World 7 Slot 5 Galaxy"), 0, regname.BOSSBLITZ)
        if ((world.options.goal.value < 2 or world.options.goal.value == 4)
                and ("Grandmaster" in world.options.galaxy_shuffle.value or "Full" in world.options.galaxy_shuffle.value)):
            disconnect_entrance_for_randomization(world.get_entrance(grand_entr[0]), 0, regname.GRANDMASTER)
        if world.options.galaxy_shuffle_type.value == 0:
            spec_list: list[str] = copy.deepcopy(specials_galaxy_list)
            spec_entr_list: list[str] = copy.deepcopy(special_entr_list)
            if ((world.options.goal.value < 2 or world.options.goal.value == 4)
                    and ("Grandmaster" in world.options.galaxy_shuffle.value or "Full" in world.options.galaxy_shuffle.value)):
                spec_list += [regname.GRANDMASTER]
                spec_entr_list += grand_entr
            by_type_shuffle(world, spec_entr_list, spec_list)



    return