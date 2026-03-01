class Z80_engine_events_give_pokemon:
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
        # LABEL: _GivePokemon:
        # ; returns success in carry

        # ; and whether the mon was added to the party in [wAddedToParty]

        # self.EnableAutoTextBoxDrawing()
        self.A = 0
        # 	ld [wAddedToParty], a

        self.A = [wPartyCount]
        # Compare A with PARTY_LENGTH
        # Jump to c, .addToParty
        self.A = [wBoxCount]
        # Compare A with MONS_PER_BOX
        # Jump to nc, .boxFull
        # ; add to box

        self.A = 0
        # 	ld [wEnemyBattleStatus3], a

        self.A = [wCurPartySpecies]
        # 	ld [wEnemyMonSpecies2], a

        # 	callfar LoadEnemyMonData

        # self.SetPokedexOwnedFlag()
        # 	callfar SendNewMonToBox

        self.HL = wStringBuffer
        self.A = [wCurrentBoxNum]
        self.A = self.A & BOX_NUM_MASK
        # Compare A with 9
        # Jump to c, .singleDigitBoxNum
        self.A = (self.A - 9) & 0xFF
        # 	ld [hl], "1"

        self.HL = (self.HL + 1) & 0xFF
        # 	add "0"

        # Jump to .next
        # .singleDigitBoxNum

        # 	add "1"

        # .next

        # 	ld [hli], a

        # 	ld [hl], "@"

        self.HL = SentToBoxText
        # self.PrintText()
        # 	scf

        return
        # .boxFull

        self.HL = BoxIsFullText
        # self.PrintText()
        self.A = self.A & self.A
        return
        # .addToParty

        # self.SetPokedexOwnedFlag()
        # self.AddPartyMon()
        self.A = 1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        # 	ld [wAddedToParty], a

        # 	scf

        return
        # 

        # LABEL: SetPokedexOwnedFlag
        self.A = [wCurPartySpecies]
        # Stack operation: push af
        # 	ld [wPokedexNum], a

        # 	predef IndexToPokedex

        self.A = [wPokedexNum]
        self.A = (self.A - 1) & 0xFF
        self.C = self.A
        self.HL = wPokedexOwned
        self.B = FLAG_SET
        # 	predef FlagActionPredef

        # Stack operation: pop af
        # 	ld [wNamedObjectIndex], a

        # self.GetMonName()
        self.HL = GotMonText
        # Jump to PrintText
        # 

        # LABEL: GotMonText
        # 	text_far _GotMonText

        # 	sound_get_item_1

        # 	text_end

        # 

        # LABEL: SentToBoxText
        # 	text_far _SentToBoxText

        # 	text_end

        # 

        # LABEL: BoxIsFullText
        # 	text_far _BoxIsFullText

        # 	text_end


