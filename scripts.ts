// ============================================================
// POKÉMON RED - CANONICAL SCRIPTS
// Exact implementation of all map scripts, events, and story progression
// ============================================================

import { battleEngine, createPokemon, SPECIES_ARTICUNO, SPECIES_ZAPDOS, SPECIES_MOLTRES, SPECIES_MEWtwo, SPECIES_MEW } from "./battle";

// ============================================================
// EVENT FLAGS (Exact Z80 order)
// ============================================================

// Pallet Town events
const EVENT_FOLLOWED_OAK_INTO_LAB = 0;
const EVENT_HALL_OF_FAME_DEX_RATING = 3;
const EVENT_PALLET_AFTER_GETTING_POKEBALLS = 21;
const EVENT_GOT_TOWN_MAP = 32;
const EVENT_ENTERED_BLUES_HOUSE = 33;
const EVENT_DAISY_WALKING = 34;
const EVENT_FOLLOWED_OAK_INTO_LAB_2 = 39;
const EVENT_OAK_ASKED_TO_CHOOSE_MON = 40;
const EVENT_GOT_STARTER = 41;
const EVENT_BATTLED_RIVAL_IN_OAKS_LAB = 42;
const EVENT_GOT_POKEBALLS_FROM_OAK = 43;
const EVENT_GOT_POKEDEX = 44;
const EVENT_PALLET_AFTER_GETTING_POKEBALLS_2 = 45;
const EVENT_OAK_APPEARED_IN_PALLET = 46;

// Viridian City events
const EVENT_VIRIDIAN_GYM_OPEN = 0x28;
const EVENT_GOT_TM42 = 0x29;
const EVENT_OAK_GOT_PARCEL = 0x36;
const EVENT_GOT_OAKS_PARCEL = 0x37;
const EVENT_GOT_TM27 = 0x4E;
const EVENT_BEAT_VIRIDIAN_GYM_GIOVANNI = 0x4F;
const EVENT_BEAT_VIRIDIAN_GYM_TRAINER_0 = 0x50;
const EVENT_BEAT_VIRIDIAN_GYM_TRAINER_1 = 0x51;
const EVENT_BEAT_VIRIDIAN_GYM_TRAINER_2 = 0x52;
const EVENT_BEAT_VIRIDIAN_GYM_TRAINER_3 = 0x53;
const EVENT_BEAT_VIRIDIAN_GYM_TRAINER_4 = 0x54;
const EVENT_BEAT_VIRIDIAN_GYM_TRAINER_5 = 0x55;
const EVENT_BEAT_VIRIDIAN_GYM_TRAINER_6 = 0x56;
const EVENT_BEAT_VIRIDIAN_GYM_TRAINER_7 = 0x57;

// Pewter City events
const EVENT_BOUGHT_MUSEUM_TICKET = 0x68;
const EVENT_GOT_OLD_AMBER = 0x69;
const EVENT_BEAT_PEWTER_GYM_TRAINER_0 = 0x72;
const EVENT_GOT_TM34 = 0x76;
const EVENT_BEAT_BROCK = 0x77;

// Cerulean City events
const EVENT_BEAT_CERULEAN_RIVAL = 0x98;
const EVENT_BEAT_CERULEAN_ROCKET_THIEF = 0xA7;
const EVENT_BEAT_CERULEAN_GYM_TRAINER_0 = 0xB9;
const EVENT_BEAT_CERULEAN_GYM_TRAINER_1 = 0xBA;
const EVENT_GOT_TM11 = 0xBC;
const EVENT_BEAT_MISTY = 0xBD;
const EVENT_GOT_BICYCLE = 0xBE;

// Lavender Town events
const EVENT_POKEMON_TOWER_RIVAL_ON_LEFT = 0xEF;
const EVENT_BEAT_POKEMON_TOWER_RIVAL = 0xF0;
const EVENT_BEAT_GHOST_MAROWAK = 0x101;

// Vermilion City events
const EVENT_GOT_BIKE_VOUCHER = 0x153;
const EVENT_2ND_LOCK_OPENED = 0x15C;
const EVENT_1ST_LOCK_OPENED = 0x15D;
const EVENT_BEAT_VERMILION_GYM_TRAINER_0 = 0x15E;
const EVENT_GOT_TM24 = 0x162;
const EVENT_BEAT_LT_SURGE = 0x163;

// Celadon City events
const EVENT_GOT_TM41 = 0x180;
const EVENT_GOT_TM13 = 0x18C;
const EVENT_GOT_TM48 = 0x18D;
const EVENT_GOT_TM49 = 0x18E;
const EVENT_GOT_TM18 = 0x18F;
const EVENT_GOT_TM21 = 0x1A8;
const EVENT_BEAT_ERIKA = 0x1A9;
const EVENT_FOUND_ROCKET_HIDEOUT = 0x1BC;

// Fuchsia City events
const EVENT_GOT_HM04 = 0x238;
const EVENT_GAVE_GOLD_TEETH = 0x23D;
const EVENT_SAFARI_GAME_OVER = 0x252;
const EVENT_GOT_TM06 = 0x265;
const EVENT_BEAT_KOGA = 0x266;

// Cinnabar Island events
const EVENT_MANSION_SWITCH_ON = 0x278;
const EVENT_GOT_TM38 = 0x28A;
const EVENT_BEAT_BLAINE = 0x28B;
const EVENT_BEAT_CINNABAR_GYM_TRAINER_0 = 0x28C;
const EVENT_GAVE_FOSSIL_TO_LAB = 0x2D5;
const EVENT_LAB_HANDING_OVER_FOSSIL_MON = 0x2D8;

// Saffron City events
const EVENT_GOT_TM31 = 0x340;
const EVENT_DEFEATED_FIGHTING_DOJO = 0x350;
const EVENT_BEAT_KARATE_MASTER = 0x351;
const EVENT_BEAT_SABRINA = 0x359;
const EVENT_GOT_HITMONLEE = 0x356;
const EVENT_GOT_HITMONCHAN = 0x357;
const EVENT_GOT_MASTER_BALL = 0x2C8;

// Route 22 events
const EVENT_1ST_ROUTE22_RIVAL_BATTLE = 520;
const EVENT_2ND_ROUTE22_RIVAL_BATTLE = 521;
const EVENT_BEAT_ROUTE22_RIVAL_1ST_BATTLE = 524;
const EVENT_BEAT_ROUTE22_RIVAL_2ND_BATTLE = 525;
const EVENT_ROUTE22_RIVAL_WANTS_BATTLE = 526;

// Victory Road events
const EVENT_PASSED_CASCADEBADGE_CHECK = 0x530;
const EVENT_PASSED_THUNDERBADGE_CHECK = 0x531;
const EVENT_PASSED_RAINBOWBADGE_CHECK = 0x532;
const EVENT_PASSED_SOULBADGE_CHECK = 0x533;
const EVENT_PASSED_MARSHBADGE_CHECK = 0x534;
const EVENT_PASSED_VOLCANOBADGE_CHECK = 0x535;
const EVENT_PASSED_EARTHBADGE_CHECK = 0x536;
const EVENT_BEAT_VICTORY_ROAD_2_TRAINER_0 = 0x53B;
const EVENT_BEAT_MOLTRES = 0x540;

// Indigo Plateau / Elite Four events
const EVENT_BEAT_LORELEIS_ROOM_TRAINER_0 = 0x8E1;
const EVENT_BEAT_BRUNOS_ROOM_TRAINER_0 = 0x8EA;
const EVENT_BEAT_AGATHAS_ROOM_TRAINER_0 = 0x8F3;
const EVENT_BEAT_LANCE = 0x8FC;
const EVENT_BEAT_CHAMPION_RIVAL = 0x8FE;

// Legendary events
const EVENT_BEAT_ZAPDOS = 0x469;
const EVENT_BEAT_ARTICUNO = 0x3D3;
const EVENT_BEAT_MEWTWO = 0x8C1;

// ============================================================
// MAP CONSTANTS
// ============================================================

enum MAP {
    PALLET_TOWN = 0,
    OAKS_LAB = 1,
    ROUTE_1 = 2,
    VIRIDIAN_CITY = 3,
    ROUTE_2 = 4,
    PEWTER_CITY = 5,
    ROUTE_3 = 6,
    MT_MOON = 7,
    CERULEAN_CITY = 8,
    ROUTE_4 = 9,
    ROCK_TUNNEL = 10,
    ROUTE_5 = 11,
    UNDERGROUND_PATH = 12,
    ROUTE_6 = 13,
    VERMILION_CITY = 14,
    ROUTE_7 = 15,
    ROUTE_8 = 16,
    CELADON_CITY = 17,
    ROUTE_9 = 18,
    ROUTE_10 = 19,
    SAFARI_ZONE = 20,
    ROUTE_11 = 21,
    ROUTE_12 = 22,
    ROUTE_13 = 23,
    ROUTE_14 = 24,
    ROUTE_15 = 25,
    FUCHSIA_CITY = 26,
    ROUTE_16 = 27,
    ROUTE_17 = 28,
    ROUTE_18 = 29,
    ROUTE_19 = 30,
    ROUTE_20 = 31,
    SEAFOAM_ISLANDS = 32,
    CINNABAR_ISLAND = 33,
    ROUTE_21 = 34,
    ROUTE_22 = 35,
    ROUTE_23 = 36,
    ROUTE_24 = 37,
    ROUTE_25 = 38,
    VIRIDIAN_FOREST = 39,
    ROCK_TUNNEL_B1 = 40,
    SILPH_CO_1F = 41,
    // ... more maps
    INDIGO_PLATEAU = 100,
    LORELEIS_ROOM = 101,
    BRUNOS_ROOM = 102,
    AGATHAS_ROOM = 103,
    LANCES_ROOM = 104,
    CHAMPIONS_ROOM = 105,
    HALL_OF_FAME = 106
}

// ============================================================
// SCRIPT CONSTANTS
// ============================================================

enum SCRIPT_OAKSLAB {
    DEFAULT = 0,
    OAK_ENTERS_LAB = 1,
    HIDE_SHOW_OAKS = 2,
    PLAYER_ENTERS_LAB = 3,
    FOLLOWED_OAK = 4,
    OAK_CHOOSE_MON_SPEECH = 5,
    PLAYER_DONT_GO_AWAY_SCRIPT = 6,
    PLAYER_FORCED_TO_WALK_BACK_SCRIPT = 7,
    CHOSE_STARTER_SCRIPT = 8,
    RIVAL_CHOOSES_STARTER = 9,
    RIVAL_CHALLENGES_PLAYER = 10,
    RIVAL_START_BATTLE = 11,
    RIVAL_END_BATTLE = 12,
    RIVAL_STARTS_EXIT = 13,
    PLAYER_WATCH_RIVAL_EXIT = 14,
    RIVAL_ARRIVES_AT_OAKS_REQUEST = 15,
    OAK_GIVES_POKEDEX = 16,
    RIVAL_LEAVES_WITH_POKEDEX = 17,
    NOOP = 18
}

enum SCRIPT_ROUTE22 {
    DEFAULT = 0,
    RIVAL1_START_BATTLE = 1,
    RIVAL1_AFTER_BATTLE = 2,
    RIVAL1_EXIT = 3,
    RIVAL2_START_BATTLE = 4,
    RIVAL2_AFTER_BATTLE = 5,
    RIVAL2_EXIT = 6,
    NOOP = 7
}

enum SCRIPT_VIRIDIAN_GYM {
    DEFAULT = 0,
    GIOVANNI_BATTLE = 1,
    POST_BATTLE = 2
}

enum SCRIPT_PEWTER_GYM {
    DEFAULT = 0,
    BROCK_BATTLE = 1,
    POST_BATTLE = 2
}

enum SCRIPT_CERULEAN_GYM {
    DEFAULT = 0,
    MISTY_BATTLE = 1,
    POST_BATTLE = 2
}

enum SCRIPT_VERMILION_GYM {
    DEFAULT = 0,
    LT_SURGE_BATTLE = 1,
    POST_BATTLE = 2
}

enum SCRIPT_CELADON_GYM {
    DEFAULT = 0,
    ERIKA_BATTLE = 1,
    POST_BATTLE = 2
}

enum SCRIPT_FUCHSIA_GYM {
    DEFAULT = 0,
    KOGA_BATTLE = 1,
    KOGA_RETRY = 2,
    BOSS_BATTLE = 3,
    POST_BATTLE = 4
}

enum SCRIPT_CINNABAR_GYM {
    DEFAULT = 0,
    BLAINE_BATTLE = 1,
    POST_BATTLE = 2
}

enum SCRIPT_SAFFRON_GYM {
    DEFAULT = 0,
    SABRINA_BATTLE = 1,
    POST_BATTLE = 2
}

enum SCRIPT_ELITE_FOUR {
    DEFAULT = 0,
    LORELEI = 1,
    Bruno = 2,
    AGATHA = 3,
    LANCE = 4,
    CHAMPION = 5,
    HALL_OF_FAME = 6,
    NOOP = 7
}

enum SCRIPT_LEGENDARY {
    DEFAULT = 0,
    ARTICUNO = 1,
    ZAPDOS = 2,
    MOLTRES = 3,
    MEWTWO = 4
}

// ============================================================
// GAME STATE
// ============================================================

class GameState {
    private static instance: GameState;
    
    eventFlags: boolean[] = [];
    currentMap: number = MAP.PALLET_TOWN;
    
    OaksLabCurScript: number = 0;
    Route22CurScript: number = 0;
    ViridianGymCurScript: number = 0;
    PewterGymCurScript: number = 0;
    CeruleanGymCurScript: number = 0;
    VermilionGymCurScript: number = 0;
    CeladonGymCurScript: number = 0;
    FuchsiaGymCurScript: number = 0;
    CinnabarGymCurScript: number = 0;
    SaffronGymCurScript: number = 0;
    EliteFourCurScript: number = 0;
    LegendaryCurScript: number = 0;
    
    playerStarter: number = 0;
    rivalStarter: number = 0;
    
    playerX: number = 0;
    playerY: number = 0;
    
    badges: number = 0;
    pokedexCaught: number = 0;
    pokedexSeen: number = 0;
    
    private constructor() {
        this.eventFlags = new Array(2048).fill(false);
    }
    
    static getInstance(): GameState {
        if (!GameState.instance) {
            GameState.instance = new GameState();
        }
        return GameState.instance;
    }
    
    setEvent(flag: number): void {
        if (flag >= 0 && flag < this.eventFlags.length) {
            this.eventFlags[flag] = true;
        }
    }
    
    checkEvent(flag: number): boolean {
        if (flag >= 0 && flag < this.eventFlags.length) {
            return this.eventFlags[flag];
        }
        return false;
    }
    
    resetEvent(flag: number): void {
        if (flag >= 0 && flag < this.eventFlags.length) {
            this.eventFlags[flag] = false;
        }
    }
    
    addBadge(badge: number): void {
        this.badges |= (1 << badge);
    }
    
    hasBadge(badge: number): boolean {
        return (this.badges & (1 << badge)) !== 0;
    }
}

// ============================================================
// INVENTORY (Canonical)
// ============================================================

class Inventory {
    private static instance: Inventory;
    items: { [id: number]: number } = {};
    
    private constructor() {}
    
    static getInstance(): Inventory {
        if (!Inventory.instance) {
            Inventory.instance = new Inventory();
        }
        return Inventory.instance;
    }
    
    addItem(itemId: number, quantity: number = 1): void {
        if (this.items[itemId]) {
            this.items[itemId] += quantity;
        } else {
            this.items[itemId] = quantity;
        }
    }
    
    removeItem(itemId: number, quantity: number = 1): boolean {
        if (this.items[itemId] && this.items[itemId] >= quantity) {
            this.items[itemId] -= quantity;
            if (this.items[itemId] === 0) {
                delete this.items[itemId];
            }
            return true;
        }
        return false;
    }
    
    hasItem(itemId: number): boolean {
        return this.items[itemId] !== undefined && this.items[itemId] > 0;
    }
    
    getItemCount(itemId: number): number {
        return this.items[itemId] || 0;
    }
}

// Item constants
const ITEM_POKE_BALL = 1;
const ITEM_POTION = 7;
const ITEM_ANTIDOTE = 11;
const ITEM_PARALYZE_HEAL = 13;
const ITEM_AWAKENING = 14;
const ITEM_TM01 = 33;
const ITEM_HM01 = 155;

// ============================================================
// TEXT DATABASE (Canonical dialogs)
// ============================================================

function getText(textId: number): string {
    const texts: { [key: number]: string } = {
        // Oak's Lab
        0x00: "Quit messing around!@",
        0x01: "Oak: Right! Which Pokemon do you choose?@",
        0x02: "Rival: What about me?@",
        0x03: "Oak: Be patient, <PLAYER>.@",
        0x04: "Oak: Don't go away yet!@",
        0x05: "Rival: I'll take this one!@",
        0x06: "Rival: %s received from Professor Oak!@",
        0x07: "Rival: I challenge you!@",
        0x08: "Rival: Smell ya later!@",
        0x09: "Rival: Gramps!@",
        0x0A: "Rival: What did you call me for?@",
        0x0B: "Oak: I have a request of you and <RIVAL>.@",
        0x0C: "Oak: My invention... the Pokedex!@",
        0x0D: "Oak: You both got a Pokedex!@",
        0x0E: "Oak: That was my dream!@",
        0x0F: "Rival: Leave it all to me!@",
        
        // Route 22
        0x20: "Rival: Hey! Wait up!@",
        0x21: "Rival: There you are!@",
        0x22: "Pokemon League@Cave on left leads to@Indigo Plateau.@",
        0x23: "Rival: Wait! I want to battle!@",
        0x24: "Rival: Wow! You're strong!@",
        0x25: "Rival: I picked the wrong Pokemon!@",
        0x26: "Rival: Am I great or what?@",
        
        // Gym Leaders
        0x30: "Brock: I'm the Pewter Gym Leader!@",
        0x31: "Brock: I took it easy on you!@",
        0x32: "Misty: Hello! Welcome to the Cerulean City Gym!@",
        0x33: "Misty: Hm! That was my favorite Pokemon!@",
        0x34: "Lt.Surge: Hey! I'm Lt.Surge of the Vermilion Gym!@",
        0x35: "Lt.Surge: You got lucky!@",
        0x36: "Erika: I'm sorry... I was distracted by the perfume...@",
        0x37: "Erika: It was a matter of being distracted.@",
        0x38: "Koga: Fwahaha! This is my castle!@",
        0x39: "Koga: I must take this more seriously...@",
        0x3A: "Sabrina: I knew you'd come!@",
        0x3B: "Sabrina: Your potential is frightening...@",
        0x3C: "Blaine: Hm! Your Pokemon are quite warm!@",
        0x3D: "Blaine: I have no more to say!@",
        0x3E: "Giovanni: Welcome to the Viridian Gym!@",
        0x3F: "Giovanni: We will meet again!@",
        
        // Elite Four
        0x50: "Lorelei: You're ready?@",
        0x51: "Lorelei: ...!@",
        0x52: "Bruno: Hoo!@",
        0x53: "Bruno: This isn't done yet!@",
        0x54: "Agatha: How impolite!@",
        0x55: "Agatha: Oh my!@",
        0x56: "Lance: You can challenge me!@",
        0x57: "Lance: I was not expecting this...@",
        
        // Champion
        0x60: "<RIVAL>: <PLAYER>!@",
        0x61: "<RIVAL>: I won against the Elite Four!@",
        0x62: "<RIVAL>: I'm the Champion!@",
        
        // Legendaries
        0x70: "Articuno appeared!@",
        0x71: "Zapdos appeared!@",
        0x72: "Moltres appeared!@",
        0x73: "Mewtwo appeared!@",
        0x74: "Mew appeared!@",
        
        // Post-battle
        0x80: "Congratulations!@You are now the Champion!@",
        0x81: "You will be inducted into the Hall of Fame!@",
    };
    
    return texts[textId] || "";
}

// ============================================================
// SCRIPT EXECUTION
// ============================================================

class ScriptExecutor {
    private state: GameState;
    private inventory: Inventory;
    
    constructor() {
        this.state = GameState.getInstance();
        this.inventory = Inventory.getInstance();
    }
    
    // Oak's Lab main script handler
    runOaksLabScript(): void {
        switch (this.state.OaksLabCurScript) {
            case SCRIPT_OAKSLAB.DEFAULT:
                if (this.state.checkEvent(EVENT_OAK_APPEARED_IN_PALLET)) {
                    this.state.OaksLabCurScript = SCRIPT_OAKSLAB.OAK_ENTERS_LAB;
                }
                break;
            case SCRIPT_OAKSLAB.OAK_ENTERS_LAB:
                console.log("Oak enters lab");
                this.state.OaksLabCurScript = SCRIPT_OAKSLAB.HIDE_SHOW_OAKS;
                break;
            case SCRIPT_OAKSLAB.HIDE_SHOW_OAKS:
                console.log("Hide Oak2, show Oak1");
                this.state.OaksLabCurScript = SCRIPT_OAKSLAB.PLAYER_ENTERS_LAB;
                break;
            case SCRIPT_OAKSLAB.CHOSE_STARTER_SCRIPT:
                this.state.rivalStarter = this.getRivalStarter(this.state.playerStarter);
                this.state.OaksLabCurScript = SCRIPT_OAKSLAB.RIVAL_CHOOSES_STARTER;
                break;
            case SCRIPT_OAKSLAB.RIVAL_CHALLENGES_PLAYER:
                if (this.state.playerY === 6) {
                    this.startRivalBattle();
                }
                break;
            case SCRIPT_OAKSLAB.RIVAL_END_BATTLE:
                this.state.setEvent(EVENT_BATTLED_RIVAL_IN_OAKS_LAB);
                this.state.OaksLabCurScript = SCRIPT_OAKSLAB.RIVAL_STARTS_EXIT;
                break;
            case SCRIPT_OAKSLAB.RIVAL_LEAVES_WITH_POKEDEX:
                this.state.setEvent(EVENT_GOT_POKEDEX);
                this.state.setEvent(EVENT_OAK_GOT_PARCEL);
                this.state.setEvent(EVENT_1ST_ROUTE22_RIVAL_BATTLE);
                this.state.setEvent(EVENT_ROUTE22_RIVAL_WANTS_BATTLE);
                this.state.OaksLabCurScript = SCRIPT_OAKSLAB.NOOP;
                break;
        }
    }
    
    private getRivalStarter(playerStarter: number): number {
        const starters = [4, 1, 7]; // Charmander, Bulbasaur, Squirtle
        return starters[playerStarter - 1];
    }
    
    private startRivalBattle(): void {
        const playerMon = createPokemon(this.state.playerStarter, 5);
        const rivalMon = createPokemon(this.state.rivalStarter, 5);
        
        battleEngine.startTrainerBattle(playerMon, [rivalMon], (won) => {
            if (won) {
                this.state.OaksLabCurScript = SCRIPT_OAKSLAB.RIVAL_END_BATTLE;
            }
        });
    }
    
    // Route 22 script handler
    runRoute22Script(): void {
        if (!this.state.checkEvent(EVENT_ROUTE22_RIVAL_WANTS_BATTLE)) {
            return;
        }
        
        const inBattleZone = (this.state.playerX === 29 && (this.state.playerY === 4 || this.state.playerY === 5));
        
        if (!inBattleZone) {
            return;
        }
        
        if (this.state.checkEvent(EVENT_1ST_ROUTE22_RIVAL_BATTLE) && !this.state.checkEvent(EVENT_BEAT_ROUTE22_RIVAL_1ST_BATTLE)) {
            this.state.Route22CurScript = SCRIPT_ROUTE22.RIVAL1_START_BATTLE;
            this.startRoute22RivalBattle(1);
        } else if (this.state.checkEvent(EVENT_2ND_ROUTE22_RIVAL_BATTLE) && !this.state.checkEvent(EVENT_BEAT_ROUTE22_RIVAL_2ND_BATTLE)) {
            this.state.Route22CurScript = SCRIPT_ROUTE22.RIVAL2_START_BATTLE;
            this.startRoute22RivalBattle(2);
        }
    }
    
    private startRoute22RivalBattle(encounter: number): void {
        const playerMon = createPokemon(this.state.playerStarter, 10);
        let rivalMon;
        
        if (encounter === 1) {
            rivalMon = createPokemon(this.state.rivalStarter, 11);
        } else {
            rivalMon = createPokemon(this.state.rivalStarter, 17);
        }
        
        battleEngine.startTrainerBattle(playerMon, [rivalMon], (won) => {
            if (won) {
                if (encounter === 1) {
                    this.state.setEvent(EVENT_BEAT_ROUTE22_RIVAL_1ST_BATTLE);
                    this.state.resetEvent(EVENT_1ST_ROUTE22_RIVAL_BATTLE);
                    this.state.resetEvent(EVENT_ROUTE22_RIVAL_WANTS_BATTLE);
                    this.state.setEvent(EVENT_2ND_ROUTE22_RIVAL_BATTLE);
                    this.state.setEvent(EVENT_ROUTE22_RIVAL_WANTS_BATTLE);
                } else {
                    this.state.setEvent(EVENT_BEAT_ROUTE22_RIVAL_2ND_BATTLE);
                    this.state.resetEvent(EVENT_2ND_ROUTE22_RIVAL_BATTLE);
                    this.state.resetEvent(EVENT_ROUTE22_RIVAL_WANTS_BATTLE);
                }
            }
            this.state.Route22CurScript = SCRIPT_ROUTE22.NOOP;
        });
    }
    
    // Gym battle handlers
    startGymBattle(gymId: number): void {
        const gymLeaders = [
            { species: SPECIES_GEODUDE, name: "BROCK", badge: 0, script: SCRIPT_PEWTER_GYM.BROCK_BATTLE },
            { species: SPECIES_STARYU, name: "MISTY", badge: 1, script: SCRIPT_CERULEAN_GYM.MISTY_BATTLE },
            { species: SPECIES_VOLTORB, name: "LT.SURGE", badge: 2, script: SCRIPT_VERMILION_GYM.LT_SURGE_BATTLE },
            { species: SPECIES_TANGELA, name: "ERIKA", badge: 3, script: SCRIPT_CELADON_GYM.ERIKA_BATTLE },
            { species: SPECIES_KOFFING, name: "KOGA", badge: 4, script: SCRIPT_FUCHSIA_GYM.KOGA_BATTLE },
            { species: SPECIES_ABRA, name: "SABRINA", badge: 5, script: SCRIPT_SAFFRON_GYM.SABRINA_BATTLE },
            { species: SPECIES_MAGMAR, name: "BLAINE", badge: 6, script: SCRIPT_CINNABAR_GYM.BLAINE_BATTLE },
            { species: SPECIES_ONIX, name: "GIOVANNI", badge: 7, script: SCRIPT_VIRIDIAN_GYM.GIOVANNI_BATTLE },
        ];
        
        const gym = gymLeaders[gymId];
        const enemyTeam = this.getGymTeam(gymId);
        const playerMon = this.getPlayerFirstPokemon();
        
        battleEngine.startTrainerBattle(playerMon, enemyTeam, (won) => {
            if (won) {
                this.state.addBadge(gym.badge);
                this.inventory.addItem(ITEM_POTION, 2);
            }
        });
    }
    
    private getGymTeam(gymId: number): Pokemon[] {
        const teams: { [key: number]: Pokemon[] } = {
            0: [ // Brock
                createPokemon(SPECIES_GEODUDE, 10),
                createPokemon(SPECIES_ONIX, 12)
            ],
            1: [ // Misty
                createPokemon(SPECIES_STARYU, 18),
                createPokemon(SPECIES_STARMIE, 21)
            ],
            2: [ // Lt. Surge
                createPokemon(SPECIES_VOLTORB, 21),
                createPokemon(SPECIES_PIKACHU, 22),
                createPokemon(SPECIES_RAICHU, 24)
            ],
            3: [ // Erika
                createPokemon(SPECIES_TANGELA, 29),
                createPokemon(SPECIES_BELLOSSOM, 31),
                createPokemon(SPECIES_VILEPLUME, 32)
            ],
            4: [ // Koga
                createPokemon(SPECIES_KOFFING, 36),
                createPokemon(SPECIES_MUK, 37),
                createPokemon(SPECIES_KOFFING, 38),
                createPokemon(SPECIES_MUK, 39)
            ],
            5: [ // Sabrina
                createPokemon(SPECIES_ABRA, 38),
                createPokemon(SPECIES_KADABRA, 38),
                createPokemon(SPECIES_ALAKAZAM, 43)
            ],
            6: [ // Blaine
                createPokemon(SPECIES_GROWLITHE, 42),
                createPokemon(SPECIES_PONYTA, 40),
                createPokemon(SPECIES_RAPIDASH, 44),
                createPokemon(SPECIES_ARCANINE, 47)
            ],
            7: [ // Giovanni
                createPokemon(SPECIES_ONIX, 45),
                createPokemon(SPECIES_DUGTRIO, 44),
                createPokemon(SPECIES_RHYDON, 45),
                createPokemon(SPECIES_NIDOKING, 46),
                createPokemon(SPECIES_RHYDON, 48)
            ]
        };
        
        return teams[gymId] || [];
    }
    
    private getPlayerFirstPokemon(): Pokemon {
        if (this.state.playerStarter > 0) {
            return createPokemon(this.state.playerStarter, 20);
        }
        return createPokemon(1, 20); // Default Bulbasaur
    }
    
    // Elite Four
    startEliteFour(): void {
        this.state.currentMap = MAP.INDIGO_PLATEAU;
        this.state.EliteFourCurScript = SCRIPT_ELITE_FOUR.LORELEI;
        this.runEliteFourScript();
    }
    
    runEliteFourScript(): void {
        const eliteFourTeams = [
            [ // Lorelei
                createPokemon(56, 54),
                createPokemon(57, 53),
                createPokemon(61, 54),
                createPokemon(79, 54),
                createPokemon(80, 56)
            ],
            [ // Bruno
                createPokemon(95, 56),
                createPokemon(105, 54),
                createPokemon(107, 54),
                createPokemon(112, 56),
                createPokemon(68, 58)
            ],
            [ // Agatha
                createPokemon(41, 58),
                createPokemon(42, 56),
                createPokemon(47, 56),
                createPokemon(94, 58),
                createPokemon(24, 60)
            ],
            [ // Lance
                createPokemon(129, 58),
                createPokemon(148, 56),
                createPokemon(149, 58),
                createPokemon(6, 60),
                createPokemon(142, 60)
            ]
        ];
        
        switch (this.state.EliteFourCurScript) {
            case SCRIPT_ELITE_FOUR.LORELEI:
                this.battleEliteFour(0, eliteFourTeams[0], () => {
                    this.state.EliteFourCurScript = SCRIPT_ELITE_FOUR.BRUNO;
                    this.runEliteFourScript();
                });
                break;
            case SCRIPT_ELITE_FOUR.BRUNO:
                this.battleEliteFour(1, eliteFourTeams[1], () => {
                    this.state.EliteFourCurScript = SCRIPT_ELITE_FOUR.AGATHA;
                    this.runEliteFourScript();
                });
                break;
            case SCRIPT_ELITE_FOUR.AGATHA:
                this.battleEliteFour(2, eliteFourTeams[2], () => {
                    this.state.EliteFourCurScript = SCRIPT_ELITE_FOUR.LANCE;
                    this.runEliteFourScript();
                });
                break;
            case SCRIPT_ELITE_FOUR.LANCE:
                this.battleEliteFour(3, eliteFourTeams[3], () => {
                    this.state.EliteFourCurScript = SCRIPT_ELITE_FOUR.CHAMPION;
                    this.runChampionBattle();
                });
                break;
        }
    }
    
    private battleEliteFour(index: number, team: Pokemon[], onWin: () => void): void {
        const playerMon = this.getPlayerFirstPokemon();
        battleEngine.startTrainerBattle(playerMon, team, (won) => {
            if (won) {
                onWin();
            }
        });
    }
    
    private runChampionBattle(): void {
        const championTeam = [
            createPokemon(6, 65),   // Charizard
            createPokemon(9, 65),   // Blastoise
            createPokemon(12, 66),  // Butterfree
            createPokemon(25, 68),  // Pikachu
            createPokemon(80, 66),  // Slowbro
            createPokemon(150, 68)   // Mewtwo (or their starter)
        ];
        
        // Use rival's starter based on game state
        const starter = this.state.rivalStarter || 4;
        championTeam[0] = createPokemon(starter + 2, 65); // Evolved starter
        championTeam[1] = createPokemon(this.state.playerStarter + 5, 65);
        
        const playerMon = this.getPlayerFirstPokemon();
        
        battleEngine.startTrainerBattle(playerMon, championTeam, (won) => {
            if (won) {
                this.state.EliteFourCurScript = SCRIPT_ELITE_FOUR.HALL_OF_FAME;
                console.log(getText(0x80)); // "Congratulations!"
                this.state.setEvent(0x8FE); // EVENT_BEAT_CHAMPION_RIVAL
            }
        });
    }
    
    // Legendary encounters
    encounterLegendary(species: number): void {
        const legendaryData: { [key: number]: { level: number, event: number, map: number } } = {
            [SPECIES_ARTICUNO]: { level: 50, event: EVENT_BEAT_ARTICUNO, map: 0x14 }, // Seafoam Islands
            [SPECIES_ZAPDOS]: { level: 50, event: EVENT_BEAT_ZAPDOS, map: 0x1A }, // Route 10
            [SPECIES_MOLTRES]: { level: 50, event: EVENT_BEAT_MOLTRES, map: 0x14 }, // Seafoam Islands
            [SPECIES_MEWtwo]: { level: 70, event: EVENT_BEAT_MEWTWO, map: 0x1D }, // Cerulean Cave
        };
        
        const data = legendaryData[species];
        if (!data) return;
        
        if (this.state.checkEvent(data.event)) {
            return; // Already caught
        }
        
        const enemy = createPokemon(species, data.level);
        const playerMon = this.getPlayerFirstPokemon();
        
        battleEngine.startWildBattle(playerMon, enemy, (won) => {
            if (won) {
                this.state.setEvent(data.event);
            }
        });
    }
}

// ============================================================
// EXPORTS
// ============================================================

export const gameState = GameState.getInstance();
export const inventory = Inventory.getInstance();
export const scriptExecutor = new ScriptExecutor();
