class Z80_engine_debug_debug_party:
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
        # LABEL: SetDebugNewGameParty
        self.DE = DebugNewGameParty
        # .loop

        self.A = [de]
        # Compare A with -1
        # 	ret z

        # 	ld [wCurPartySpecies], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        # 	ld [wCurEnemyLevel], a

        self.DE = (self.DE + 1) & 0xFF
        # self.AddPartyMon()
        # Jump to .loop
        # 

        # LABEL: DebugNewGameParty
        # 	; Exeggutor is the only debug party member shared with Red, Green, and Japanese Blue.

        # 	; "Tsunekazu Ishihara: Exeggutor is my favorite. That's because I was

        # 	; always using this character while I was debugging the program."

        # 	; From https://web.archive.org/web/20000607152840/http://pocket.ign.com/news/14973.html

        # 	db EXEGGUTOR, 90

        # IF DEF(_DEBUG)

        # 	db MEW, 5

        # ELSE

        # 	db MEW, 20

        # ENDC

        # 	db JOLTEON, 56

        # 	db DUGTRIO, 56

        # 	db ARTICUNO, 57

        # IF DEF(_DEBUG)

        # 	db PIKACHU, 5

        # ENDC

        # 	db -1 ; end

        # 

        # LABEL: PrepareNewGameDebug
        # IF DEF(_DEBUG)

        self.A = 0  #  PLAYER_PARTY_DATA
        # 	ld [wMonDataLocation], a

        # 

        # 	; Fly anywhere.

        self.A = (self.A - 1) & 0xFF  #  $ff (all bits)
        # 	ld [wTownVisitedFlag], a

        # 	ld [wTownVisitedFlag + 1], a

        # 

        # 	; Get all badges except Earth Badge.

        self.A = ~(1 << BIT_EARTHBADGE)
        # 	ld [wObtainedBadges], a

        # 

        # self.SetDebugNewGameParty()
        # 

        # 	; Exeggutor gets four HM moves.

        self.HL = wPartyMon1Moves
        self.A = FLY
        # 	ld [hli], a

        self.A = CUT
        # 	ld [hli], a

        self.A = SURF
        # 	ld [hli], a

        self.A = 0xSTRENGT
        # 	ld [hl], a

        self.HL = wPartyMon1PP
        self.A = 15
        # 	ld [hli], a

        self.A = 30
        # 	ld [hli], a

        self.A = 15
        # 	ld [hli], a

        # 	ld [hl], a

        # 

        # 	; Jolteon gets Thunderbolt.

        self.HL = wPartyMon3Moves + 3
        self.A = THUNDERBOLT
        # 	ld [hl], a

        self.HL = wPartyMon3PP + 3
        self.A = 15
        # 	ld [hl], a

        # 

        # 	; Articuno gets Fly.

        self.HL = wPartyMon5Moves
        self.A = FLY
        # 	ld [hl], a

        self.HL = wPartyMon5PP
        self.A = 15
        # 	ld [hl], a

        # 

        # 	; Pikachu gets Surf.

        self.HL = wPartyMon6Moves + 2
        self.A = SURF
        # 	ld [hl], a

        self.HL = wPartyMon6PP + 2
        self.A = 15
        # 	ld [hl], a

        # 

        # 	; Get some debug items.

        self.HL = wNumBagItems
        self.DE = DebugNewGameItemsList
        # .items_loop

        self.A = [de]
        # Compare A with -1
        # Jump to z, .items_end
        # 	ld [wCurItem], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        self.DE = (self.DE + 1) & 0xFF
        # 	ld [wItemQuantity], a

        # self.AddItemToInventory()
        # Jump to .items_loop
        # .items_end

        # 

        # 	; Complete the Pokédex.

        self.HL = wPokedexOwned
        # self.DebugSetPokedexEntries()
        self.HL = wPokedexSeen
        # self.DebugSetPokedexEntries()
        # 	SetEvent EVENT_GOT_POKEDEX

        # 

        # 	; Rival chose Squirtle,

        # 	; Player chose Charmander.

        self.HL = wRivalStarter
        # 	ASSERT wRivalStarter + 2 == wPlayerStarter

        self.A = STARTER2
        # 	ld [hli], a

        self.HL = (self.HL + 1) & 0xFF
        self.A = STARTER1
        # 	ld [hl], a

        # 

        return
        # 

        # LABEL: DebugSetPokedexEntries
        self.B = wPokedexOwnedEnd - wPokedexOwned - 1
        self.A = %11111111
        # .loop

        # 	ld [hli], a

        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .loop
        # 	ld [hl], %01111111

        return
        # 

        # LABEL: DebugNewGameItemsList
        # 	db BICYCLE, 1

        # 	db FULL_RESTORE, 99

        # 	db FULL_HEAL, 99

        # 	db ESCAPE_ROPE, 99

        # 	db RARE_CANDY, 99

        # 	db MASTER_BALL, 99

        # 	db TOWN_MAP, 1

        # 	db SECRET_KEY, 1

        # 	db CARD_KEY, 1

        # 	db S_S_TICKET, 1

        # 	db LIFT_KEY, 1

        # 	db -1 ; end

        # 

        # LABEL: DebugUnusedList
        # 	db -1 ; end

        # ELSE

        return
        # ENDC


