class Z80_engine_battle_init_battle_variables:
    def __init__(self):
        self.A = 0
        self.B = 0
        self.C = 0
        self.D = 0
        self.E = 0
        self.H = 0
        self.L = 0
        self.HL = 0
        self.DE = 0
        self.BC = 0
        self.memory = [0] * 65536

    def run(self):
        # LABEL: InitBattleVariables
        # 	ldh a, [hTileAnimations]

        # 	ld [wSavedTileAnimations], a

        self.A = 0
        # 	ld [wActionResultOrTookBattleTurn], a

        # 	ld [wBattleResult], a

        self.HL = wPartyAndBillsPCSavedMenuItem
        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hli], a

        # 	ld [hl], a

        # 	ld [wListScrollOffset], a

        # 	ld [wCriticalHitOrOHKO], a

        # 	ld [wBattleMonSpecies], a

        # 	ld [wPartyGainExpFlags], a

        # 	ld [wPlayerMonNumber], a

        # 	ld [wEscapedFromBattle], a

        # 	ld [wMapPalOffset], a

        self.HL = wPlayerHPBarColor
        # 	ld [hli], a ; wPlayerHPBarColor

        # 	ld [hl], a ; wEnemyHPBarColor

        self.HL = wCanEvolveFlags
        self.B = wMiscBattleDataEnd - wMiscBattleData
        # .loop

        # 	ld [hli], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        self.A = (self.A + 1) & 0xFF  #  POUND
        # 	ld [wTestBattlePlayerSelectedMove], a

        self.A = [wCurMap]
        # Compare A with SAFARI_ZONE_EAST
        # Jump to c, .notSafariBattle
        # Compare A with SAFARI_ZONE_CENTER_REST_HOUSE
        # Jump to nc, .notSafariBattle
        self.A = BATTLE_TYPE_SAFARI
        # 	ld [wBattleType], a

        # .notSafariBattle

        # 	jpfar PlayBattleMusic


