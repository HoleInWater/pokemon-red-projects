class Z80_audio_pokedex_rating_sfx:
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
        # LABEL: PlayPokedexRatingSfx:
        # 	ldh a, [hDexRatingNumMonsOwned]

        self.C = 0x0
        self.HL = OwnedMonValues
        # .getSfxPointer

        # Compare A with [hl]
        # Jump to c, .gotSfxPointer
        self.C = (self.C + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .getSfxPointer
        # .gotSfxPointer

        # Stack operation: push bc
        self.A = SFX_STOP_ALL_MUSIC
        # 	ld [wNewSoundID], a

        # self.PlaySoundWaitForCurrent()
        # Stack operation: pop bc
        self.B = 0x0
        self.HL = PokedexRatingSfxPointers
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.C = [hl]
        # self.PlayMusic()
        # Jump to PlayDefaultMusic
        # 

        # LABEL: PokedexRatingSfxPointers
        # 	db SFX_DENIED,         BANK(SFX_Denied_3)

        # 	db SFX_POKEDEX_RATING, BANK(SFX_Pokedex_Rating_1)

        # 	db SFX_GET_ITEM_1,     BANK(SFX_Get_Item1_1)

        # 	db SFX_CAUGHT_MON,     BANK(SFX_Caught_Mon)

        # 	db SFX_LEVEL_UP,       BANK(SFX_Level_Up)

        # 	db SFX_GET_KEY_ITEM,   BANK(SFX_Get_Key_Item_1)

        # 	db SFX_GET_ITEM_2,     BANK(SFX_Get_Item2_1)

        # 

        # LABEL: OwnedMonValues
        # 	db 10, 40, 60, 90, 120, 150, $ff


