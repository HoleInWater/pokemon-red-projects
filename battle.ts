// ============================================================
// POKÉMON RED - CANONICAL BATTLE ENGINE
// Exact implementation of Gen I battle mechanics
// ============================================================

// ============================================================
// TYPE DEFINITIONS
// ============================================================

enum BattleType {
    NORMAL = 0,
    OLD_MAN = 1,
    SAFARI = 2,
    TRAINER = 3,
    LINK = 4
}

enum Status {
    NONE = 0,
    ASLEEP = 1,
    POISONED = 2,
    BURNED = 3,
    FROZEN = 4,
    PARALYZED = 5,
    TOXIC = 6
}

enum MoveEffect {
    NONE = 0,
    POISON = 1,
    TAKE_DAMAGE = 2,
    SLE,
    HEALEP = 3 = 4,
    EAT_DREAM = 5,
    TOXIC = 6,
    FLINCH = 7,
    ATTACK_UP = 8,
    ATTACK_DOWN = 9,
    DEFENSE_UP = 10,
    DEFENSE_DOWN = 11,
    SPEED_UP = 12,
    SPEED_DOWN = 13,
    SPECIAL_UP = 14,
    SPECIAL_DOWN = 15,
    ACCURACY_UP = 16,
    ACCURACY_DOWN = 17,
    EVASION_UP = 18,
    EVASION_DOWN = 19,
    PARALYZE = 20,
    CONFUSE = 21,
    SELF_DESTRUCT = 22,
    DREAM_EATER = 23,
    BARRIER = 24,
    REFLECT = 25,
    LIGHT_SCREEN = 26,
    REST = 27,
    SUBSTITUTE = 28,
    HYPER_BEAM = 29,
    PAY_DAY = 30,
    SONICBOOM = 31,
    DRAGON_RAGE = 32,
    SUPER_FANG = 33,
    TRIPLE_KICK = 34,
    BIDE = 35,
    THRASH = 36,
    WHIRLWIND = 37,
    MEDITATE = 38,
    FOCUS_ENERGY = 39,
    BIND = 40,
    SPITE = 41,
    FURY_SWIPES = 42,
    HAPPY_HOUR = 43,
    CHARGE = 44,
    SWIFT = 45,
    SKULL_BASH = 46,
    SPIKE_CANNON = 47,
    CONVERSION = 48,
    HIGH_JUMP_KICK = 49,
    GLARE = 50,
    DREAM_BLAST = 51
}

class Move {
    id: number = 0;
    name: string = "";
    type: number = 0;
    power: number = 0;
    accuracy: number = 100;
    pp: number = 0;
    maxPp: number = 0;
    effect: MoveEffect = MoveEffect.NONE;
    effectChance: number = 0;
    
    constructor(id: number, name: string, type: number, power: number, accuracy: number, pp: number, effect: MoveEffect, effectChance: number = 0) {
        this.id = id;
        this.name = name;
        this.type = type;
        this.power = power;
        this.accuracy = accuracy;
        this.pp = pp;
        this.maxPp = pp;
        this.effect = effect;
        this.effectChance = effectChance;
    }
}

class Pokemon {
    species: number = 0;
    name: string = "";
    hp: number = 0;
    maxHP: number = 0;
    attack: number = 0;
    defense: number = 0;
    speed: number = 0;
    special: number = 0;
    level: number = 5;
    status: Status = Status.NONE;
    toxicCounter: number = 0;
    moves: Move[] = [];
    type1: number = 0;
    type2: number = 0;
    
    constructor(species: number, name: string, hp: number, attack: number, defense: number, speed: number, special: number, level: number, type1: number, type2: number) {
        this.species = species;
        this.name = name;
        this.maxHP = hp;
        this.hp = hp;
        this.attack = attack;
        this.defense = defense;
        this.speed = speed;
        this.special = special;
        this.level = level;
        this.type1 = type1;
        this.type2 = type2;
    }
}

// Type constants (Gen I)
enum PokemonType {
    NORMAL = 0,
    FIGHTING = 1,
    FLYING = 2,
    POISON = 3,
    GROUND = 4,
    ROCK = 5,
    BUG = 6,
    GHOST = 7,
    FIRE = 8,
    WATER = 9,
    GRASS = 10,
    ELECTRIC = 11,
    PSYCHIC = 12,
    ICE = 13,
    DRAGON = 14
}

// Type effectiveness chart (Gen I)
const TYPE_EFFECTIVENESS: number[][] = [
    // Atk ->    Normal  Fighting  Flying  Poison  Ground  Rock   Bug    Ghost  Fire   Water  Grass  Electric  Psychic  Ice    Dragon
    /* Normal */ [10,     10,       10,     10,      10,     5,     10,    0,     10,    10,    10,      10,       10,     10,     10],
    /* Fighting*/ [10,     10,       5,      5,      10,     10,    5,     0,     10,    10,    10,      10,       5,     10,     10],
    /* Flying */ [10,     10,       10,     10,      10,     5,     10,    10,    10,    10,    10,      10,       10,    10,     10],
    /* Poison */ [10,     10,       10,     5,      5,     5,     10,    5,     10,    10,    10,      10,       10,    10,     10],
    /* Ground */ [10,     10,       0,      10,      10,     10,    5,     10,    10,    10,    5,       20,      10,    10,     10],
    /* Rock   */ [10,     10,       10,     10,      10,     10,    20,    10,    20,    10,    10,      10,       10,    20,     10],
    /* Bug    */ [10,     5,       10,     10,      10,     10,    10,    5,     5,     10,    20,      10,       10,    10,     10],
    /* Ghost  */ [0,      10,       10,     10,      10,     10,    10,    20,    10,    10,    10,      10,       10,    10,     10],
    /* Fire   */ [10,     10,       10,     10,      10,     5,     20,    10,    5,    5,      20,      10,       10,    20,     10],
    /* Water  */ [10,     10,       10,     10,      20,     20,    10,    10,    20,   5,      5,       10,       10,    10,     10],
    /* Grass  */ [10,     10,       10,     10,      20,     20,    5,     10,    5,    20,     5,       10,       10,    10,     10],
    /* Electric*/ [10,     10,       20,     10,      0,     10,    10,    10,    10,    20,    5,       5,       10,    10,     10],
    /* Psychic*/ [10,     20,      10,     10,      10,     10,    10,    10,    10,    10,    10,      10,       5,     10,     10],
    /* Ice    */ [10,     10,       20,     10,      20,     10,    10,    10,    10,    10,    20,      10,       10,    5,     20],
    /* Dragon */ [10,     10,       10,     10,      10,     10,    10,    10,    10,    10,    10,      10,       10,    10,     20]
];

// ============================================================
// BATTLE ENGINE
// ============================================================

class BattleState {
    playerPokemon: Pokemon | null = null;
    enemyPokemon: Pokemon | null = null;
    playerTeam: Pokemon[] = [];
    enemyTeam: Pokemon[] = [];
    currentPlayerMon: number = 0;
    currentEnemyMon: number = 0;
    battleType: BattleType = BattleType.NORMAL;
    turnCount: number = 0;
    battleResult: number = -1; // -1 = ongoing, 0 = player loss, 1 = player win
    isWildBattle: boolean = false;
    
    // Battle flags
    playerUsedMove: boolean = false;
    enemyUsedMove: boolean = false;
    playerFainted: boolean = false;
    enemyFainted: boolean = false;
    captureAttempt: boolean = false;
    
    // Move selection
    playerMove: Move | null = null;
    enemyMove: Move | null = null;
    
    // Battle messages
    battleLog: string[] = [];
    
    // Callbacks
    onBattleEnd: ((won: boolean) => void) | null = null;
    onTurnEnd: (() => void) | null = null;
    onFaint: ((isPlayer: boolean) => void) | null = null;
}

class BattleEngine {
    private static instance: BattleEngine;
    private state: BattleState;
    
    private constructor() {
        this.state = new BattleState();
    }
    
    static getInstance(): BattleEngine {
        if (!BattleEngine.instance) {
            BattleEngine.instance = new BattleEngine();
        }
        return BattleEngine.instance;
    }
    
    // Start a wild battle
    startWildBattle(playerMon: Pokemon, enemyMon: Pokemon, onEnd: (won: boolean) => void): void {
        this.state.battleType = BattleType.NORMAL;
        this.state.isWildBattle = true;
        this.state.playerTeam = [playerMon];
        this.state.enemyTeam = [enemyMon];
        this.state.currentPlayerMon = 0;
        this.state.currentEnemyMon = 0;
        this.state.playerPokemon = playerMon;
        this.state.enemyPokemon = enemyMon;
        this.state.turnCount = 0;
        this.state.battleResult = -1;
        this.state.battleLog = [];
        this.state.onBattleEnd = onEnd;
        
        this.log(`${enemyMon.name} appeared!`);
        this.executeTurn();
    }
    
    // Start a trainer battle
    startTrainerBattle(playerMon: Pokemon, enemyTeam: Pokemon[], onEnd: (won: boolean) => void): void {
        this.state.battleType = BattleType.TRAINER;
        this.state.isWildBattle = false;
        this.state.playerTeam = [playerMon];
        this.state.enemyTeam = enemyTeam;
        this.state.currentPlayerMon = 0;
        this.state.currentEnemyMon = 0;
        this.state.playerPokemon = playerMon;
        this.state.enemyPokemon = enemyTeam[0];
        this.state.turnCount = 0;
        this.state.battleResult = -1;
        this.state.battleLog = [];
        this.state.onBattleEnd = onEnd;
        
        this.log(`Enemy ${enemyTeam[0].name} is ready!`);
        this.executeTurn();
    }
    
    // Player selects a move
    selectPlayerMove(moveIndex: number): void {
        if (!this.state.playerPokemon) return;
        
        const move = this.state.playerPokemon.moves[moveIndex];
        if (move && move.pp > 0) {
            this.state.playerMove = move;
            move.pp--;
            this.state.playerUsedMove = true;
        }
    }
    
    // AI selects a move (simplified for canonical behavior)
    selectEnemyMove(): void {
        if (!this.state.enemyPokemon) return;
        
        // Simple AI: use first move with PP
        for (const move of this.state.enemyPokemon.moves) {
            if (move.pp > 0) {
                this.state.enemyMove = move;
                move.pp--;
                this.state.enemyUsedMove = true;
                return;
            }
        }
        
        // No moves left - struggle
        this.state.enemyMove = new Move(0, "STRUGGLE", PokemonType.NORMAL, 50, 100, 999, MoveEffect.NONE);
        this.state.enemyUsedMove = true;
    }
    
    // Execute one turn
    executeTurn(): void {
        if (this.state.battleResult !== -1) return;
        
        this.state.turnCount++;
        
        const player = this.state.playerPokemon;
        const enemy = this.state.enemyPokemon;
        
        if (!player || !enemy) return;
        
        // Check speed to determine order
        let playerFirst = this.shouldPlayerMoveFirst(player, enemy);
        
        if (playerFirst) {
            this.executeMove(player, enemy, this.state.playerMove || this.get StruggleMove());
            if (enemy.hp > 0) {
                this.executeMove(enemy, player, this.state.enemyMove || this.get StruggleMove());
            }
        } else {
            this.executeMove(enemy, player, this.state.enemyMove || this.get StruggleMove());
            if (player.hp > 0) {
                this.executeMove(player, enemy, this.state.playerMove || this.get StruggleMove());
            }
        }
        
        // Check for faints
        this.checkFaints();
        
        // Check battle end
        if (this.checkBattleEnd()) {
            return;
        }
        
        // Process end of turn effects
        this.processEndOfTurnEffects();
        
        // Check faints again
        this.checkFaints();
        
        if (this.checkBattleEnd()) {
            return;
        }
        
        // Reset for next turn
        this.state.playerUsedMove = false;
        this.state.enemyUsedMove = false;
        this.state.playerMove = null;
        this.state.enemyMove = null;
    }
    
    private shouldPlayerMoveFirst(player: Pokemon, enemy: Pokemon): boolean {
        // Priority: status, speed, random
        if (player.status === Status.ASLEEP || player.status === Status.FROZEN) {
            return false;
        }
        if (enemy.status === Status.ASLEEP || enemy.status === Status.FROZEN) {
            return true;
        }
        
        // Speed check (with paralysis check)
        let playerSpeed = player.speed;
        let enemySpeed = enemy.speed;
        
        if (player.status === Status.PARALYZED) playerSpeed = Math.floor(playerSpeed / 4);
        if (enemy.status === Status.PARALYZED) enemySpeed = Math.floor(enemySpeed / 4);
        
        if (playerSpeed > enemySpeed) return true;
        if (enemySpeed > playerSpeed) return false;
        
        // Random tie-breaker
        return Math.random() < 0.5;
    }
    
    private executeMove(attacker: Pokemon, defender: Pokemon, move: Move): void {
        this.log(`${attacker.name} used ${move.name}!`);
        
        // Check accuracy
        if (!this.checkAccuracy(attacker, defender, move)) {
            this.log(`${attacker.name}'s attack missed!`);
            return;
        }
        
        // Check invulnerable (Fly/Dig)
        // Simplified - would check battle status flags
        
        // Calculate damage
        let damage = 0;
        if (move.power > 0) {
            damage = this.calculateDamage(attacker, defender, move);
            defender.hp = Math.max(0, defender.hp - damage);
            this.log(`Dealt ${damage} damage!`);
        }
        
        // Apply effect
        this.applyMoveEffect(attacker, defender, move, damage);
    }
    
    private checkAccuracy(attacker: Pokemon, defender: Pokemon, move: Move): boolean {
        // Basic accuracy check
        const accuracy = move.accuracy;
        const roll = Math.random() * 100;
        
        // Accuracy stages
        let accuracyStage = 3; // Default
        
        // Check for moves that always hit
        if (move.name === "SWIFT" || move.name === "LOCK-ON" || move.name === "MIND READER") {
            return true;
        }
        
        return roll < accuracy;
    }
    
    private calculateDamage(attacker: Pokemon, defender: Pokemon, move: Move): number {
        // Gen I damage formula
        let damage = Math.floor(Math.floor(Math.floor(2 * attacker.level / 5 + 2) * move.power * attacker.attack / defender.defense) / 50) + 2;
        
        // STAB (Same Type Attack Bonus)
        if (move.type === attacker.type1 || move.type === attacker.type2) {
            damage = Math.floor(damage * 1.5);
        }
        
        // Type effectiveness
        const effectiveness = this.getTypeEffectiveness(move.type, defender.type1) * this.getTypeEffectiveness(move.type, defender.type2);
        damage = Math.floor(damage * effectiveness);
        
        // Critical hit (1/16 chance in Gen I)
        if (Math.random() < 0.0625) {
            damage = Math.floor(damage * 1.5);
            this.log("A critical hit!");
        }
        
        // Random variance (217-255/255)
        const randomFactor = (Math.floor(Math.random() * 39) + 217) / 255;
        damage = Math.floor(damage * randomFactor);
        
        // Minimum damage
        return Math.max(1, damage);
    }
    
    private getTypeEffectiveness(attackType: number, defendType: number): number {
        return TYPE_EFFECTIVENESS[attackType][defendType] / 10;
    }
    
    private applyMoveEffect(attacker: Pokemon, defender: Pokemon, move: Move, damage: number): void {
        // Apply status effects based on move effect
        switch (move.effect) {
            case MoveEffect.POISON:
                if (Math.random() * 100 < move.effectChance && defender.status === Status.NONE) {
                    defender.status = Status.POISONED;
                    this.log(`${defender.name} was poisoned!`);
                }
                break;
            case MoveEffect.TOXIC:
                if (Math.random() * 100 < move.effectChance && defender.status === Status.NONE) {
                    defender.status = Status.TOXIC;
                    defender.toxicCounter = 0;
                    this.log(`${defender.name} was badly poisoned!`);
                }
                break;
            case MoveEffect.SLEEP:
                if (Math.random() * 100 < move.effectChance && defender.status === Status.NONE) {
                    defender.status = Status.ASLEEP;
                    this.log(`${defender.name} fell asleep!`);
                }
                break;
            case MoveEffect.PARALYZE:
                if (Math.random() * 100 < move.effectChance && defender.status === Status.NONE) {
                    defender.status = Status.PARALYZED;
                    this.log(`${defender.name} was paralyzed!`);
                }
                break;
            case MoveEffect.FLINCH:
                // Would add flinch check in speed priority
                break;
            case MoveEffect.HEAL:
                const healAmount = Math.floor(attacker.maxHP / 2);
                attacker.hp = Math.min(attacker.maxHP, attacker.hp + healAmount);
                this.log(`${attacker.name} recovered HP!`);
                break;
            case MoveEffect.REST:
                attacker.hp = attacker.maxHP;
                attacker.status = Status.ASLEEP;
                this.log(`${attacker.name} fell asleep and recovered!`);
                break;
            case MoveEffect.SELF_DESTRUCT:
                attacker.hp = 0;
                this.log(`${attacker.name} exploded!`);
                break;
            case MoveEffect.SONICBOOM:
                defender.hp = Math.max(0, defender.hp - 20);
                this.log("It hit with sonicboom!");
                break;
            case MoveEffect.DRAGON_RAGE:
                defender.hp = Math.max(0, defender.hp - 40);
                this.log("DragonRage hit!");
                break;
        }
    }
    
    private checkFaints(): void {
        if (this.state.playerPokemon && this.state.playerPokemon.hp <= 0) {
            this.state.playerFainted = true;
            this.log(`${this.state.playerPokemon.name} fainted!`);
        }
        if (this.state.enemyPokemon && this.state.enemyPokemon.hp <= 0) {
            this.state.enemyFainted = true;
            this.log(`${this.state.enemyPokemon.name} fainted!`);
        }
    }
    
    private checkBattleEnd(): boolean {
        // Player wins if all enemy Pokémon fainted
        if (this.state.enemyFainted) {
            this.state.battleResult = 1;
            this.log(`Enemy ${this.state.enemyPokemon?.name} fainted!`);
            this.log(`You won!`);
            if (this.state.onBattleEnd) {
                this.state.onBattleEnd(true);
            }
            return true;
        }
        
        // Player loses if all player Pokémon fainted
        if (this.state.playerFainted) {
            this.state.battleResult = 0;
            this.log(`${this.state.playerPokemon?.name} fainted!`);
            this.log(`You lost...`);
            if (this.state.onBattleEnd) {
                this.state.onBattleEnd(false);
            }
            return true;
        }
        
        return false;
    }
    
    private processEndOfTurnEffects(): void {
        // Process status damage
        for (const pokemon of [this.state.playerPokemon, this.state.enemyPokemon]) {
            if (!pokemon) continue;
            
            if (pokemon.status === Status.POISONED) {
                const poisonDamage = Math.floor(pokemon.maxHP / 16);
                pokemon.hp = Math.max(0, pokemon.hp - poisonDamage);
                this.log(`${pokemon.name} is hurt by poison!`);
            }
            else if (pokemon.status === Status.TOXIC) {
                pokemon.toxicCounter++;
                const toxicDamage = Math.floor(pokemon.maxHP * pokemon.toxicCounter / 16);
                pokemon.hp = Math.max(0, pokemon.hp - toxicDamage);
                this.log(`${pokemon.name} is hurt by toxic!`);
            }
            else if (pokemon.status === Status.BURNED) {
                const burnDamage = Math.floor(pokemon.maxHP / 16);
                pokemon.hp = Math.max(0, pokemon.hp - burnDamage);
                this.log(`${pokemon.name} is hurt by its burn!`);
            }
        }
        
        // Check faints after status damage
        this.checkFaints();
    }
    
    private log(message: string): void {
        this.state.battleLog.push(message);
        console.log(`[BATTLE] ${message}`);
    }
    
    private get StruggleMove(): Move {
        return new Move(0, "STRUGGLE", PokemonType.NORMAL, 50, 100, 999, MoveEffect.NONE);
    }
    
    // Getters for UI
    getPlayerHP(): number {
        return this.state.playerPokemon?.hp || 0;
    }
    getEnemyHP(): number {
        return this.state.enemyPokemon?.hp || 0;
    }
    getPlayerMaxHP(): number {
        return this.state.playerPokemon?.maxHP || 1;
    }
    getEnemyMaxHP(): number {
        return this.state.enemyPokemon?.maxHP || 1;
    }
    getBattleLog(): string[] {
        return this.state.battleLog;
    }
    getPlayerMoves(): Move[] {
        return this.state.playerPokemon?.moves || [];
    }
    isBattleOver(): boolean {
        return this.state.battleResult !== -1;
    }
    didPlayerWin(): boolean {
        return this.state.battleResult === 1;
    }
}

// ============================================================
// POKÉMON DATA
// ============================================================

// Species constants
const SPECIES_BULBASAUR = 1;
const SPECIES_IVYSAUR = 2;
const SPECIES_VENUSAUR = 3;
const SPECIES_CHARMANDER = 4;
const SPECIES_CHARMELEON = 5;
const SPECIES_CHARIZARD = 6;
const SPECIES_SQUIRTLE = 7;
const SPECIES_WARTORTLE = 8;
const SPECIES_BLASTOISE = 9;
const SPECIES_CATERPIE = 10;
const SPECIES_METAPOD = 11;
const SPECIES_BUTTERFREE = 12;
const SPECIES_WEEDLE = 13;
const SPECIES_KAKUNA = 14;
const SPECIES_BEEDRILL = 15;
const SPECIES_PIDGEY = 16;
const SPECIES_PIDGEOTTO = 17;
const SPECIES_PIDGEOT = 18;
const SPECIES_RATTATA = 19;
const SPECIES_RATICATE = 20;
const SPECIES_SPEAROW = 21;
const SPECIES_FEAROW = 22;
const SPECIES_EKANS = 23;
const SPECIES_ARBOK = 24;
const SPECIES_PIKACHU = 25;
const SPECIES_RAICHU = 26;
const SPECIES_SANDSHREW = 27;
const SPECIES_SANDSLASH = 28;
const SPECIES_NIDORAN_F = 29;
const SPECIES_NIDORINA = 30;
const SPECIES_NIDOQUEEN = 31;
const SPECIES_NIDORAN_M = 32;
const SPECIES_NIDORINO = 33;
const SPECIES_NIDOKING = 34;
const SPECIES_CLEFAIRY = 35;
const SPECIES_CLEFABLE = 36;
const SPECIES_VULPIX = 37;
const SPECIES_NINETALES = 38;
const SPECIES_JIGGLYPUFF = 39;
const SPECIES_WIGGLYTUFF = 40;
const SPECIES_ZUBAT = 41;
const SPECIES_GOLBAT = 42;
const SPECIES_ODDISH = 43;
const SPECIES_GLOOM = 44;
const SPECIES_VILEPLUME = 45;
const SPECIES_BELLOSSOM = 46;
const SPECIES_PARAS = 47;
const SPECIES_PARASECT = 48;
const SPECIES_VENONAT = 49;
const SPECIES_VENOMOTH = 50;
const SPECIES_DIGLETT = 51;
const SPECIES_DUGTRIO = 52;
const SPECIES_MEOWTH = 53;
const SPECIES_PERSIAN = 54;
const SPECIES_PSYDUCK = 55;
const SPECIES_GOLDUCK = 56;
const SPECIES_MANKEY = 57;
const SPECIES_PRIMEAPE = 58;
const SPECIES_GROWLITHE = 59;
const SPECIES_ARCANINE = 60;
const SPECIES_POLIWAG = 61;
const SPECIES_POLIWHIRL = 62;
const SPECIES_POLIWRATH = 63;
const SPECIES_ABRA = 64;
const SPECIES_KADABRA = 65;
const SPECIES_ALAKAZAM = 66;
const SPECIES_MACHOP = 67;
const SPECIES_MACHOKE = 68;
const SPECIES_MACHAMP = 69;
const SPECIES_BELLSPROUT = 70;
const SPECIES_WEEPINBELL = 71;
const SPECIES_VICTREEBEL = 72;
const SPECIES_TENTACOOL = 73;
const SPECIES_TENTACRUEL = 74;
const SPECIES_GEODUDE = 75;
const SPECIES_GRAVELER = 76;
const SPECIES_GOLEM = 77;
const SPECIES_PONYTA = 78;
const SPECIES_RAPIDASH = 79;
const SPECIES_SLOWPOKE = 80;
const SPECIES_SLOWBRO = 81;
const SPECIES_MAGNEMITE = 82;
const SPECIES_MAGNETON = 83;
const SPECIES_FARFETCHD = 84;
const SPECIES_DODUO = 85;
const SPECIES_DODRIO = 86;
const SPECIES_SEEL = 87;
const SPECIES_DEWGONG = 88;
const SPECIES_GRIMER = 89;
const SPECIES_MUK = 90;
const SPECIES_SHELLDER = 91;
const SPECIES_CLOYSTER = 92;
const SPECIES_GASTLY = 93;
const SPECIES_HAUNTER = 94;
const SPECIES_GENGAR = 95;
const SPECIES_ONIX = 96;
const SPECIES_HYPNO = 97;
const SPECIES_DROWZEE = 98;
const SPECIES_KRABBY = 99;
const SPECIES_KINGLER = 100;
const SPECIES_VOLTORB = 101;
const SPECIES_ELECTRODE = 102;
const SPECIES_EXEGGCUTE = 103;
const SPECIES_EXEGGOROR = 104;
const SPECIES_CUBONE = 105;
const SPECIES_MAROWAK = 106;
const SPECIES_HITMONLEE = 107;
const SPECIES_HITMONCHAN = 108;
const SPECIES_LICKITUNG = 109;
const SPECIES_KOFFING = 110;
const SPECIES_WEEZING = 111;
const SPECIES_RHYHORN = 112;
const SPECIES_RHYDON = 113;
const SPECIES_CHANSEY = 114;
const SPECIES_TANGELA = 115;
const SPECIES_KANGASKHAN = 116;
const SPECIES_HORSEA = 117;
const SPECIES_SEADRA = 118;
const SPECIES_GOLDEEN = 119;
const SPECIES_SEAKING = 120;
const SPECIES_STARYU = 121;
const SPECIES_STARMIE = 122;
const SPECIES_MR_MIME = 123;
const SPECIES_SCYTHER = 124;
const SPECIES_JYNX = 125;
const SPECIES_ELECTABUZZ = 126;
const SPECIES_MAGMAR = 127;
const SPECIES_PINSIR = 128;
const SPECIES_TAUROS = 129;
const SPECIES_MAGIKARP = 130;
const SPECIES_LAPRAS = 131;
const SPECIES_DITTO = 132;
const SPECIES_EEVEE = 133;
const SPECIES_VAPOREON = 134;
const SPECIES_JOLTEON = 135;
const SPECIES_FLAREON = 136;
const SPECIES_PORYGON = 137;
const SPECIES_OMANYTE = 138;
const SPECIES_OMASTAR = 139;
const SPECIES_KABUTO = 140;
const SPECIES_KABUTOPS = 141;
const SPECIES_AERODACTYL = 142;
const SPECIES_SNORLAX = 143;
const SPECIES_ARTICUNO = 144;
const SPECIES_ZAPDOS = 145;
const SPECIES_MOLTRES = 146;
const SPECIES_DRATINI = 147;
const SPECIES_DRAGONAIR = 148;
const SPECIES_DRAGONITE = 149;
const SPECIES_MEWtwo = 150;
const SPECIES_MEW = 151;

// Move constants
const MOVE_TACKLE = 0;
const MOVE_GROWL = 1;
const MOVE_HYDRO_PUMP = 2;
const MOVE_FLAMETHROWER = 3;
const MOVE_THUNDERBOLT = 4;
const MOVE_VINE_WHIP = 5;
const MOVE_SCRATCH = 6;
const MOVE_EMBER = 7;
const MOVE_WATER_GUN = 8;
const MOVE_THUNDER_SHOCK = 9;
const MOVE_QUICK_ATTACK = 10;
const MOVE_WING_ATTACK = 11;
const MOVE_PECK = 12;
const MOVE_ICE_BEAM = 13;
const MOVE_BLIZZARD = 14;
const MOVE_FIRE_SPIN = 15;
const MOVE_REST = 16;
const MOVE_ROAR = 17;
const MOVE_BODY_SLAM = 18;
const MOVE_TAKE_DOWN = 19;
const MOVE_DOUBLE_EDGE = 20;
const MOVE_TAIL_WHIP = 21;
const MOVE_LEER = 22;
const MOVE_BITE = 23;
const MOVE_GROWL_2 = 24;
const MOVE_SING = 25;
const MOVE_HYPER_BEAM = 26;
const MOVE_DRAGON_RAGE = 27;
const MOVE_THUNDER_WAVE = 28;
const MOVE_THUNDER = 29;
const MOVE_EARTHQUAKE = 30;
const MOVE_FISSURE = 31;
const MOVE_DIG = 32;
const MOVE_TOXIC = 33;
const MOVE_CONFUSE_RAY = 34;
const MOVE_HYPNO = 35;
const MOVE_MEDITATE = 36;
const MOVE_AGILITY = 37;
const MOVE_SHARPEN = 38;
const MOVE_RECOVER = 39;
const MOVE_HARDEN = 40;
const MOVE_MINIMIZE = 41;
const MOVE_SMOKESCREEN = 42;
const MOVE_CONFUSION = 43;
const MOVE_PSYCHIC = 44;
const MOVE_SMITES = 45;

// Create Pokemon helper
function createPokemon(species: number, level: number): Pokemon {
    const baseStats = getBaseStats(species);
    const types = getTypes(species);
    const moves = getMovesByLevel(species, level);
    
    const hp = Math.floor((baseStats.hp + 2) * level / 100 + level + 10);
    const attack = Math.floor((baseStats.atk + 2) * level / 100 + 5);
    const defense = Math.floor((baseStats.def + 2) * level / 100 + 5);
    const speed = Math.floor((baseStats.spd + 2) * level / 100 + 5);
    const special = Math.floor((baseStats.spc + 2) * level / 100 + 5);
    
    const pokemon = new Pokemon(species, getSpeciesName(species), hp, attack, defense, speed, special, level, types[0], types[1]);
    pokemon.moves = moves;
    
    return pokemon;
}

interface BaseStats {
    hp: number;
    atk: number;
    def: number;
    spd: number;
    spc: number;
}

function getBaseStats(species: number): BaseStats {
    const stats: { [key: number]: BaseStats } = {
        [SPECIES_BULBASAUR]: { hp: 45, atk: 49, def: 49, spd: 45, spc: 65 },
        [SPECIES_IVYSAUR]: { hp: 60, atk: 62, def: 63, spd: 60, spc: 80 },
        [SPECIES_VENUSAUR]: { hp: 80, atk: 82, def: 83, spd: 80, spc: 100 },
        [SPECIES_CHARMANDER]: { hp: 39, atk: 52, def: 43, spd: 65, spc: 50 },
        [SPECIES_CHARMELEON]: { hp: 58, atk: 64, def: 58, spd: 80, spc: 65 },
        [SPECIES_CHARIZARD]: { hp: 78, atk: 84, def: 78, spd: 100, spc: 85 },
        [SPECIES_SQUIRTLE]: { hp: 44, atk: 48, def: 65, spd: 43, spc: 50 },
        [SPECIES_WARTORTLE]: { hp: 59, atk: 63, def: 80, spd: 58, spc: 65 },
        [SPECIES_BLASTOISE]: { hp: 79, atk: 83, def: 100, spd: 78, spc: 85 },
        [SPECIES_ARTICUNO]: { hp: 90, atk: 85, def: 90, spd: 85, spc: 95 },
        [SPECIES_ZAPDOS]: { hp: 90, atk: 90, def: 85, spd: 100, spc: 95 },
        [SPECIES_MOLTRES]: { hp: 90, atk: 90, def: 85, spd: 90, spc: 95 },
        [SPECIES_MEWtwo]: { hp: 106, atk: 150, def: 90, spd: 130, spc: 154 },
        [SPECIES_MEW]: { hp: 100, atk: 100, def: 100, spd: 100, spc: 100 },
        [SPECIES_RAICHU]: { hp: 60, atk: 90, def: 55, spd: 110, spc: 90 },
        [SPECIES_PIKACHU]: { hp: 35, atk: 55, def: 40, spd: 90, spc: 50 },
        [SPECIES_DRAGONITE]: { hp: 91, atk: 134, def: 95, spd: 80, spc: 100 },
        [SPECIES_DRATINI]: { hp: 41, atk: 64, def: 45, spd: 50, spc: 50 },
        [SPECIES_DRAGONAIR]: { hp: 61, atk: 84, def: 65, spd: 70, spc: 70 },
        [SPECIES_SNORLAX]: { hp: 160, atk: 110, def: 65, spd: 30, spc: 65 },
        [SPECIES_MACHAMP]: { hp: 90, atk: 130, def: 80, spd: 55, spc: 65 },
        [SPECIES_ALAKAZAM]: { hp: 50, atk: 50, def: 45, spd: 120, spc: 135 },
        [SPECIES_GENGAR]: { hp: 60, atk: 65, def: 60, spd: 110, spc: 130 },
        [SPECIES_GOLBAT]: { hp: 75, atk: 80, def: 70, spd: 90, spc: 75 },
        [SPECIES_VILEPLUME]: { hp: 75, atk: 80, def: 85, spd: 50, spc: 100 },
        [SPECIES_EXEGGOROR]: { hp: 65, atk: 95, def: 85, spd: 55, spc: 95 },
        [SPECIES_RHYDON]: { hp: 105, atk: 130, def: 120, spd: 45, spc: 45 },
        [SPECIES_KANGASKHAN]: { hp: 105, atk: 95, def: 80, spd: 90, spc: 40 },
        [SPECIES_STARMIE]: { hp: 60, atk: 75, def: 85, spd: 115, spc: 100 },
        [SPECIES_GYARADOS]: { hp: 95, atk: 125, def: 79, spd: 81, spc: 100 },
        [SPECIES_LAPRAS]: { hp: 130, atk: 85, def: 80, spd: 60, spc: 95 },
        [SPECIES_EEVEE]: { hp: 55, atk: 55, def: 50, spd: 55, spc: 65 },
        [SPECIES_VAPOREON]: { hp: 130, atk: 65, def: 60, spd: 65, spc: 110 },
        [SPECIES_JOLTEON]: { hp: 65, atk: 65, def: 60, spd: 130, spc: 110 },
        [SPECIES_FLAREON]: { hp: 65, atk: 130, def: 60, spd: 65, spc: 110 },
    };
    
    return stats[species] || { hp: 50, atk: 50, def: 50, spd: 50, spc: 50 };
}

function getTypes(species: number): number[] {
    const types: { [key: number]: number[] } = {
        [SPECIES_BULBASAUR]: [PokemonType.GRASS, PokemonType.POISON],
        [SPECIES_VENUSAUR]: [PokemonType.GRASS, PokemonType.POISON],
        [SPECIES_CHARMANDER]: [PokemonType.FIRE, PokemonType.NORMAL],
        [SPECIES_CHARIZARD]: [PokemonType.FIRE, PokemonType.FLYING],
        [SPECIES_SQUIRTLE]: [PokemonType.WATER, PokemonType.NORMAL],
        [SPECIES_BLASTOISE]: [PokemonType.WATER, PokemonType.NORMAL],
        [SPECIES_ARTICUNO]: [PokemonType.ICE, PokemonType.FLYING],
        [SPECIES_ZAPDOS]: [PokemonType.ELECTRIC, PokemonType.FLYING],
        [SPECIES_MOLTRES]: [PokemonType.FIRE, PokemonType.FLYING],
        [SPECIES_MEWtwo]: [PokemonType.PSYCHIC, PokemonType.NORMAL],
        [SPECIES_MEW]: [PokemonType.PSYCHIC, PokemonType.NORMAL],
        [SPECIES_PIKACHU]: [PokemonType.ELECTRIC, PokemonType.NORMAL],
        [SPECIES_RAICHU]: [PokemonType.ELECTRIC, PokemonType.NORMAL],
        [SPECIES_DRAGONITE]: [PokemonType.DRAGON, PokemonType.FLYING],
        [SPECIES_GENGAR]: [PokemonType.GHOST, PokemonType.POISON],
        [SPECIES_SNORLAX]: [PokemonType.NORMAL, PokemonType.NORMAL],
    };
    
    return types[species] || [PokemonType.NORMAL, PokemonType.NORMAL];
}

function getSpeciesName(species: number): string {
    const names: { [key: number]: string } = {
        [SPECIES_BULBASAUR]: "BULBASAUR",
        [SPECIES_IVYSAUR]: "IVYSAUR",
        [SPECIES_VENUSAUR]: "VENUSAUR",
        [SPECIES_CHARMANDER]: "CHARMANDER",
        [SPECIES_CHARMELEON]: "CHARMELEON",
        [SPECIES_CHARIZARD]: "CHARIZARD",
        [SPECIES_SQUIRTLE]: "SQUIRTLE",
        [SPECIES_WARTORTLE]: "WARTORTLE",
        [SPECIES_BLASTOISE]: "BLASTOISE",
        [SPECIES_CATERPIE]: "CATERPIE",
        [SPECIES_BUTTERFREE]: "BUTTERFREE",
        [SPECIES_WEEDLE]: "WEEDLE",
        [SPECIES_BEEDRILL]: "BEEDRILL",
        [SPECIES_PIDGEY]: "PIDGEY",
        [SPECIES_PIDGEOTTO]: "PIDGEOTTO",
        [SPECIES_PIDGEOT]: "PIDGEOT",
        [SPECIES_RATTATA]: "RATTATA",
        [SPECIES_RATICATE]: "RATICATE",
        [SPECIES_SPEAROW]: "SPEAROW",
        [SPECIES_FEAROW]: "FEAROW",
        [SPECIES_EKANS]: "EKANS",
        [SPECIES_ARBOK]: "ARBOK",
        [SPECIES_PIKACHU]: "PIKACHU",
        [SPECIES_RAICHU]: "RAICHU",
        [SPECIES_SANDSHREW]: "SANDSHREW",
        [SPECIES_SANDSLASH]: "SANDSLASH",
        [SPECIES_NIDORAN_F]: "NIDORAN♀",
        [SPECIES_NIDORINA]: "NIDORINA",
        [SPECIES_NIDOQUEEN]: "NIDOQUEEN",
        [SPECIES_NIDORAN_M]: "NIDORAN♂",
        [SPECIES_NIDORINO]: "NIDORINO",
        [SPECIES_NIDOKING]: "NIDOKING",
        [SPECIES_CLEFAIRY]: "CLEFAIRY",
        [SPECIES_CLEFABLE]: "CLEFABLE",
        [SPECIES_VULPIX]: "VULPIX",
        [SPECIES_NINETALES]: "NINETALES",
        [SPECIES_JIGGLYPUFF]: "JIGGLYPUFF",
        [SPECIES_WIGGLYTUFF]: "WIGGLYTUFF",
        [SPECIES_ZUBAT]: "ZUBAT",
        [SPECIES_GOLBAT]: "GOLBAT",
        [SPECIES_ODDISH]: "ODDISH",
        [SPECIES_GLOOM]: "GLOOM",
        [SPECIES_VILEPLUME]: "VILEPLUME",
        [SPECIES_PARAS]: "PARAS",
        [SPECIES_PARASECT]: "PARASECT",
        [SPECIES_VENONAT]: "VENONAT",
        [SPECIES_VENOMOTH]: "VENOMOTH",
        [SPECIES_DIGLETT]: "DIGLETT",
        [SPECIES_DUGTRIO]: "DUGTRIO",
        [SPECIES_MEOWTH]: "MEOWTH",
        [SPECIES_PERSIAN]: "PERSIAN",
        [SPECIES_PSYDUCK]: "PSYDUCK",
        [SPECIES_GOLDUCK]: "GOLDUCK",
        [SPECIES_MANKEY]: "MANKEY",
        [SPECIES_PRIMEAPE]: "PRIMEAPE",
        [SPECIES_GROWLITHE]: "GROWLITHE",
        [SPECIES_ARCANINE]: "ARCANINE",
        [SPECIES_POLIWAG]: "POLIWAG",
        [SPECIES_POLIWHIRL]: "POLIWHIRL",
        [SPECIES_POLIWRATH]: "POLIWRATH",
        [SPECIES_ABRA]: "ABRA",
        [SPECIES_KADABRA]: "KADABRA",
        [SPECIES_ALAKAZAM]: "ALAKAZAM",
        [SPECIES_MACHOP]: "MACHOP",
        [SPECIES_MACHOKE]: "MACHOKE",
        [SPECIES_MACHAMP]: "MACHAMP",
        [SPECIES_BELLSPROUT]: "BELLSPROUT",
        [SPECIES_WEEPINBELL]: "WEEPINBELL",
        [SPECIES_VICTREEBEL]: "VICTREEBEL",
        [SPECIES_TENTACOOL]: "TENTACOOL",
        [SPECIES_TENTACRUEL]: "TENTACRUEL",
        [SPECIES_GEODUDE]: "GEODUDE",
        [SPECIES_GRAVELER]: "GRAVELER",
        [SPECIES_GOLEM]: "GOLEM",
        [SPECIES_PONYTA]: "PONYTA",
        [SPECIES_RAPIDASH]: "RAPIDASH",
        [SPECIES_SLOWPOKE]: "SLOWPOKE",
        [SPECIES_SLOWBRO]: "SLOWBRO",
        [SPECIES_MAGNEMITE]: "MAGNEMITE",
        [SPECIES_MAGNETON]: "MAGNETON",
        [SPECIES_FARFETCHD]: "FARFETCHD",
        [SPECIES_DODUO]: "DODUO",
        [SPECIES_DODRIO]: "DODRIO",
        [SPECIES_SEEL]: "SEEL",
        [SPECIES_DEWGONG]: "DEWGONG",
        [SPECIES_GRIMER]: "GRIMER",
        [SPECIES_MUK]: "MUK",
        [SPECIES_SHELLDER]: "SHELLDER",
        [SPECIES_CLOYSTER]: "CLOYSTER",
        [SPECIES_GASTLY]: "GASTLY",
        [SPECIES_HAUNTER]: "HAUNTER",
        [SPECIES_GENGAR]: "GENGAR",
        [SPECIES_ONIX]: "ONIX",
        [SPECIES_HYPNO]: "HYPNO",
        [SPECIES_DROWZEE]: "DROWZEE",
        [SPECIES_KRABBY]: "KRABBY",
        [SPECIES_KINGLER]: "KINGLER",
        [SPECIES_VOLTORB]: "VOLTORB",
        [SPECIES_ELECTRODE]: "ELECTRODE",
        [SPECIES_EXEGGCUTE]: "EXEGGCUTE",
        [SPECIES_EXEGGOROR]: "EXEGGOROR",
        [SPECIES_CUBONE]: "CUBONE",
        [SPECIES_MAROWAK]: "MAROWAK",
        [SPECIES_HITMONLEE]: "HITMONLEE",
        [SPECIES_HITMONCHAN]: "HITMONCHAN",
        [SPECIES_LICKITUNG]: "LICKITUNG",
        [SPECIES_KOFFING]: "KOFFING",
        [SPECIES_WEEZING]: "WEEZING",
        [SPECIES_RHYHORN]: "RHYHORN",
        [SPECIES_RHYDON]: "RHYDON",
        [SPECIES_CHANSEY]: "CHANSEY",
        [SPECIES_TANGELA]: "TANGELA",
        [SPECIES_KANGASKHAN]: "KANGASKHAN",
        [SPECIES_HORSEA]: "HORSEA",
        [SPECIES_SEADRA]: "SEADRA",
        [SPECIES_GOLDEEN]: "GOLDEEN",
        [SPECIES_SEAKING]: "SEAKING",
        [SPECIES_STARYU]: "STARYU",
        [SPECIES_STARMIE]: "STARMIE",
        [SPECIES_MR_MIME]: "MR_MIME",
        [SPECIES_SCYTHER]: "SCYTHER",
        [SPECIES_JYNX]: "JYNX",
        [SPECIES_ELECTABUZZ]: "ELECTABUZZ",
        [SPECIES_MAGMAR]: "MAGMAR",
        [SPECIES_PINSIR]: "PINSIR",
        [SPECIES_TAUROS]: "TAUROS",
        [SPECIES_MAGIKARP]: "MAGIKARP",
        [SPECIES_LAPRAS]: "LAPRAS",
        [SPECIES_DITTO]: "DITTO",
        [SPECIES_EEVEE]: "EEVEE",
        [SPECIES_VAPOREON]: "VAPOREON",
        [SPECIES_JOLTEON]: "JOLTEON",
        [SPECIES_FLAREON]: "FLAREON",
        [SPECIES_PORYGON]: "PORYGON",
        [SPECIES_OMANYTE]: "OMANYTE",
        [SPECIES_OMASTAR]: "OMASTAR",
        [SPECIES_KABUTO]: "KABUTO",
        [SPECIES_KABUTOPS]: "KABUTOPS",
        [SPECIES_AERODACTYL]: "AERODACTYL",
        [SPECIES_SNORLAX]: "SNORLAX",
        [SPECIES_ARTICUNO]: "ARTICUNO",
        [SPECIES_ZAPDOS]: "ZAPDOS",
        [SPECIES_MOLTRES]: "MOLTRES",
        [SPECIES_DRATINI]: "DRATINI",
        [SPECIES_DRAGONAIR]: "DRAGONAIR",
        [SPECIES_DRAGONITE]: "DRAGONITE",
        [SPECIES_MEWtwo]: "MEWTWO",
        [SPECIES_MEW]: "MEW",
    };
    
    return names[species] || "???????";
}

function getMovesByLevel(species: number, level: number): Move[] {
    const moves: Move[] = [];
    
    // Basic moves by species and level
    const moveList: { [key: number]: { level: number, move: Move }[] } = {
        [SPECIES_BULBASAUR]: [
            { level: 1, move: new Move(MOVE_TACKLE, "TACKLE", PokemonType.NORMAL, 40, 100, 35, MoveEffect.NONE) },
            { level: 1, move: new Move(MOVE_GROWL, "GROWL", PokemonType.NORMAL, 0, 100, 40, MoveEffect.ATTACK_DOWN) },
            { level: 7, move: new Move(MOVE_VINE_WHIP, "VINE WHIP", PokemonType.GRASS, 45, 100, 10, MoveEffect.NONE) },
            { level: 13, move: new Move(MOVE_TACKLE, "TACKLE", PokemonType.NORMAL, 40, 100, 35, MoveEffect.NONE) },
        ],
        [SPECIES_CHARMANDER]: [
            { level: 1, move: new Move(MOVE_SCRATCH, "SCRATCH", PokemonType.NORMAL, 40, 100, 35, MoveEffect.NONE) },
            { level: 1, move: new Move(MOVE_GROWL, "GROWL", PokemonType.NORMAL, 0, 100, 40, MoveEffect.ATTACK_DOWN) },
            { level: 9, move: new Move(MOVE_EMBER, "EMBER", PokemonType.FIRE, 40, 100, 25, MoveEffect.BURNED) },
        ],
        [SPECIES_SQUIRTLE]: [
            { level: 1, move: new Move(MOVE_TACKLE, "TACKLE", PokemonType.NORMAL, 40, 100, 35, MoveEffect.NONE) },
            { level: 1, move: new Move(MOVE_GROWL, "GROWL", PokemonType.NORMAL, 0, 100, 40, MoveEffect.ATTACK_DOWN) },
            { level move: new Move: 8,(MOVE_WATER_GUN, "WATER GUN", PokemonType.WATER, 40, 100, 25, MoveEffect.NONE) },
        ],
        [SPECIES_PIKACHU]: [
            { level: 1, move: new Move(MOVE_TACKLE, "THUNDER SHOCK", PokemonType.ELECTRIC, 40, 100, 20, MoveEffect.PARALYZE) },
            { level: 1, move: new Move(MOVE_GROWL, "GROWL", PokemonType.NORMAL, 0, 100, 40, MoveEffect.ATTACK_DOWN) },
            { level: 6, move: new Move(MOVE_QUICK_ATTACK, "QUICK ATTACK", PokemonType.NORMAL, 40, 100, 30, MoveEffect.NONE) },
            { level: 11, move: new Move(MOVE_THUNDERBOLT, "THUNDERBOLT", PokemonType.ELECTRIC, 90, 100, 15, MoveEffect.PARALYZE) },
        ],
        [SPECIES_ARTICUNO]: [
            { level: 1, move: new Move(MOVE_PECK, "PECK", PokemonType.FLYING, 35, 100, 35, MoveEffect.NONE) },
            { level: 1, move: new Move(MOVE_ICE_BEAM, "ICE BEAM", PokemonType.ICE, 90, 100, 10, MoveEffect.FREEZE) },
            { level: 51, move: new Move(MOVE_BLIZZARD, "BLIZZARD", PokemonType.ICE, 120, 70, 5, MoveEffect.FREEZE) },
        ],
        [SPECIES_ZAPDOS]: [
            { level: 1, move: new Move(MOVE_PECK, "PECK", PokemonType.FLYING, 35, 100, 35, MoveEffect.NONE) },
            { level: 1, move: new Move(MOVE_THUNDERBOLT, "THUNDERBOLT", PokemonType.ELECTRIC, 90, 100, 15, MoveEffect.PARALYZE) },
            { level: 51, move: new Move(MOVE_THUNDER, "THUNDER", PokemonType.ELECTRIC, 120, 70, 10, MoveEffect.PARALYZE) },
        ],
        [SPECIES_MOLTRES]: [
            { level: 1, move: new Move(MOVE_PECK, "PECK", PokemonType.FLYING, 35, 100, 35, MoveEffect.NONE) },
            { level: 1, move: new Move(MOVE_FLAMETHROWER, "FLAMETHROWER", PokemonType.FIRE, 95, 100, 15, MoveEffect.BURNED) },
            { level: 51, move: new Move(MOVE_FIRE_SPIN, "FIRE SPIN", PokemonType.FIRE, 70, 85, 15, MoveEffect.NONE) },
        ],
        [SPECIES_MEWtwo]: [
            { level: 1, move: new Move(MOVE_POUND, "POUND", PokemonType.NORMAL, 40, 100, 35, MoveEffect.NONE) },
            { level: 1, move: new Move(MOVE_CONFUSION, "CONFUSION", PokemonType.PSYCHIC, 50, 100, 25, MoveEffect.CONFUSE) },
            { level: 44, move: new Move(MOVE_RECOVER, "RECOVER", PokemonType.NORMAL, 0, 100, 20, MoveEffect.HEAL) },
            { level: 55, move: new Move(MOVE_PSYCHIC, "PSYCHIC", PokemonType.PSYCHIC, 90, 100, 10, MoveEffect.SPECIAL_DOWN) },
            { level: 66, move: new Move(MOVE_HYPER_BEAM, "HYPER BEAM", PokemonType.NORMAL, 150, 90, 5, MoveEffect.HYPER_BEAM) },
        ],
        [SPECIES_MEW]: [
            { level: 1, move: new Move(MOVE_POUND, "POUND", PokemonType.NORMAL, 40, 100, 35, MoveEffect.NONE) },
            { level: 10, move: new Move(MOVE_TRANSFORM, "TRANSFORM", PokemonType.NORMAL, 0, 100, 10, MoveEffect.TRANSFORM) },
            { level: 20, move: new Move(MOVE_METRONOME, "METRONOME", PokemonType.NORMAL, 0, 100, 10, MoveEffect.NONE) },
        ],
    };
    
    const speciesMoves = moveList[species] || [];
    for (const m of speciesMoves) {
        if (m.level <= level) {
            moves.push(m.move);
        }
    }
    
    // Ensure at least one move
    if (moves.length === 0) {
        moves.push(new Move(MOVE_TACKLE, "TACKLE", PokemonType.NORMAL, 40, 100, 35, MoveEffect.NONE));
    }
    
    return moves;
}

// Export
export const battleEngine = BattleEngine.getInstance();
export const TYPE_CHART = TYPE_EFFECTIVENESS;
