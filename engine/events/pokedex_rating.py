class Z80_engine_events_pokedex_rating:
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
        # LABEL: DisplayDexRating
        self.HL = wPokedexSeen
        self.B = wPokedexSeenEnd - wPokedexSeen
        # self.CountSetBits()
        self.A = [wNumSetBits]
        # 	ldh [hDexRatingNumMonsSeen], a

        self.HL = wPokedexOwned
        self.B = wPokedexOwnedEnd - wPokedexOwned
        # self.CountSetBits()
        self.A = [wNumSetBits]
        # 	ldh [hDexRatingNumMonsOwned], a

        self.HL = DexRatingsTable
        # .findRating

        self.A = [hli]
        self.B = self.A
        # 	ldh a, [hDexRatingNumMonsOwned]

        # Compare A with b
        # Jump to c, .foundRating
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .findRating
        # .foundRating

        self.A = [hli]
        self.H = [hl]
        self.L = self.A  #  load text pointer into hl
        # 	CheckAndResetEventA EVENT_HALL_OF_FAME_DEX_RATING

        # Jump to nz, .hallOfFame
        # Stack operation: push hl
        self.HL = DexCompletionText
        # self.PrintText()
        # Stack operation: pop hl
        # self.PrintText()
        # 	farcall PlayPokedexRatingSfx

        # Jump to WaitForTextScrollButtonPress
        # .hallOfFame

        self.DE = wDexRatingNumMonsSeen
        # 	ldh a, [hDexRatingNumMonsSeen]

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # 	ldh a, [hDexRatingNumMonsOwned]

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # .copyRatingTextLoop

        self.A = [hli]
        # Compare A with "@"
        # Jump to z, .doneCopying
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Jump to .copyRatingTextLoop
        # .doneCopying

        # 	ld [de], a

        return
        # 

        # LABEL: DexCompletionText
        # 	text_far _DexCompletionText

        # 	text_end

        # 

        # LABEL: DexRatingsTable
        # 	dbw 10, DexRatingText_Own0To9

        # 	dbw 20, DexRatingText_Own10To19

        # 	dbw 30, DexRatingText_Own20To29

        # 	dbw 40, DexRatingText_Own30To39

        # 	dbw 50, DexRatingText_Own40To49

        # 	dbw 60, DexRatingText_Own50To59

        # 	dbw 70, DexRatingText_Own60To69

        # 	dbw 80, DexRatingText_Own70To79

        # 	dbw 90, DexRatingText_Own80To89

        # 	dbw 100, DexRatingText_Own90To99

        # 	dbw 110, DexRatingText_Own100To109

        # 	dbw 120, DexRatingText_Own110To119

        # 	dbw 130, DexRatingText_Own120To129

        # 	dbw 140, DexRatingText_Own130To139

        # 	dbw 150, DexRatingText_Own140To149

        # 	dbw NUM_POKEMON + 1, DexRatingText_Own150To151

        # 

        # LABEL: DexRatingText_Own0To9
        # 	text_far _DexRatingText_Own0To9

        # 	text_end

        # 

        # LABEL: DexRatingText_Own10To19
        # 	text_far _DexRatingText_Own10To19

        # 	text_end

        # 

        # LABEL: DexRatingText_Own20To29
        # 	text_far _DexRatingText_Own20To29

        # 	text_end

        # 

        # LABEL: DexRatingText_Own30To39
        # 	text_far _DexRatingText_Own30To39

        # 	text_end

        # 

        # LABEL: DexRatingText_Own40To49
        # 	text_far _DexRatingText_Own40To49

        # 	text_end

        # 

        # LABEL: DexRatingText_Own50To59
        # 	text_far _DexRatingText_Own50To59

        # 	text_end

        # 

        # LABEL: DexRatingText_Own60To69
        # 	text_far _DexRatingText_Own60To69

        # 	text_end

        # 

        # LABEL: DexRatingText_Own70To79
        # 	text_far _DexRatingText_Own70To79

        # 	text_end

        # 

        # LABEL: DexRatingText_Own80To89
        # 	text_far _DexRatingText_Own80To89

        # 	text_end

        # 

        # LABEL: DexRatingText_Own90To99
        # 	text_far _DexRatingText_Own90To99

        # 	text_end

        # 

        # LABEL: DexRatingText_Own100To109
        # 	text_far _DexRatingText_Own100To109

        # 	text_end

        # 

        # LABEL: DexRatingText_Own110To119
        # 	text_far _DexRatingText_Own110To119

        # 	text_end

        # 

        # LABEL: DexRatingText_Own120To129
        # 	text_far _DexRatingText_Own120To129

        # 	text_end

        # 

        # LABEL: DexRatingText_Own130To139
        # 	text_far _DexRatingText_Own130To139

        # 	text_end

        # 

        # LABEL: DexRatingText_Own140To149
        # 	text_far _DexRatingText_Own140To149

        # 	text_end

        # 

        # LABEL: DexRatingText_Own150To151
        # 	text_far _DexRatingText_Own150To151

        # 	text_end


