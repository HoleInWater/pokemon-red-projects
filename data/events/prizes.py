class Z80_data_events_prizes:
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
        # LABEL: PrizeDifferentMenuPtrs
        # 	dw PrizeMenuMon1Entries, PrizeMenuMon1Cost

        # 	dw PrizeMenuMon2Entries, PrizeMenuMon2Cost

        # 	dw PrizeMenuTMsEntries,  PrizeMenuTMsCost

        # 

        # LABEL: NoThanksText
        # 	db "NO THANKS@"

        # 

        # LABEL: PrizeMenuMon1Entries
        # 	db ABRA

        # 	db CLEFAIRY

        # IF DEF(_RED)

        # 	db NIDORINA

        # ENDC

        # IF DEF(_BLUE)

        # 	db NIDORINO

        # ENDC

        # 	db "@"

        # 

        # LABEL: PrizeMenuMon1Cost
        # IF DEF(_RED)

        # 	bcd2 180

        # 	bcd2 500

        # ENDC

        # IF DEF(_BLUE)

        # 	bcd2 120

        # 	bcd2 750

        # ENDC

        # 	bcd2 1200

        # 	db "@"

        # 

        # LABEL: PrizeMenuMon2Entries
        # IF DEF(_RED)

        # 	db DRATINI

        # 	db SCYTHER

        # ENDC

        # IF DEF(_BLUE)

        # 	db PINSIR

        # 	db DRATINI

        # ENDC

        # 	db PORYGON

        # 	db "@"

        # 

        # LABEL: PrizeMenuMon2Cost
        # IF DEF(_RED)

        # 	bcd2 2800

        # 	bcd2 5500

        # 	bcd2 9999

        # ENDC

        # IF DEF(_BLUE)

        # 	bcd2 2500

        # 	bcd2 4600

        # 	bcd2 6500

        # ENDC

        # 	db "@"

        # 

        # LABEL: PrizeMenuTMsEntries
        # 	db TM_DRAGON_RAGE

        # 	db TM_HYPER_BEAM

        # 	db TM_SUBSTITUTE

        # 	db "@"

        # 

        # LABEL: PrizeMenuTMsCost
        # 	bcd2 3300

        # 	bcd2 5500

        # 	bcd2 7700

        # 	db "@"


