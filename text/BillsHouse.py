class Z80_text_BillsHouse:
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
        # LABEL: _BillsHouseBillImNotAPokemonText:
        # 	text "Hiya! I'm a"

        # 	line "#MON..."

        # 	cont "...No I'm not!"

        # 

        # 	para "Call me BILL!"

        # 	line "I'm a true blue"

        # 	cont "#MANIAC! Hey!"

        # 	cont "What's with that"

        # 	cont "skeptical look?"

        # 

        # 	para "I'm not joshing"

        # 	line "you, I screwed up"

        # 	cont "an experiment and"

        # 	cont "got combined with"

        # 	cont "a #MON!"

        # 

        # 	para "So, how about it?"

        # 	line "Help me out here!"

        # 	done

        # 

        # LABEL: _BillsHouseBillUseSeparationSystemText:
        # 	text "When I'm in the"

        # 	line "TELEPORTER, go to"

        # 	cont "my PC and run the"

        # 	cont "Cell Separation"

        # 	cont "System!"

        # 	done

        # 

        # LABEL: _BillsHouseBillNoYouGottaHelpText:
        # 	text "No!? Come on, you"

        # 	line "gotta help a guy"

        # 	cont "in deep trouble!"

        # 

        # 	para "What do you say,"

        # 	line "chief? Please?"

        # 	cont "OK? All right!"

        # 	prompt

        # 

        # LABEL: _BillsHouseBillThankYouText:
        # 	text "BILL: Yeehah!"

        # 	line "Thanks, bud! I"

        # 	cont "owe you one!"

        # 

        # 	para "So, did you come"

        # 	line "to see my #MON"

        # 	cont "collection?"

        # 	cont "You didn't?"

        # 	cont "That's a bummer."

        # 

        # 	para "I've got to thank"

        # 	line "you... Oh here,"

        # 	cont "maybe this'll do."

        # 	prompt

        # 

        # LABEL: _SSTicketReceivedText:
        # 	text "<PLAYER> received"

        # 	line "an @"

        # 	text_ram wStringBuffer

        # 	text "!@"

        # 	text_end

        # 

        # LABEL: _SSTicketNoRoomText:
        # 	text "You've got too"

        # 	line "much stuff, bud!"

        # 	done

        # 

        # LABEL: _BillsHouseBillWhyDontYouGoInsteadOfMeText:
        # 	text "That cruise ship,"

        # 	line "S.S.ANNE, is in"

        # 	cont "VERMILION CITY."

        # 	cont "Its passengers"

        # 	cont "are all trainers!"

        # 

        # 	para "They invited me"

        # 	line "to their party,"

        # 	cont "but I can't stand"

        # 	cont "fancy do's. Why"

        # 	cont "don't you go"

        # 	cont "instead of me?"

        # 	done

        # 

        # LABEL: _BillsHouseBillCheckOutMyRarePokemonText:
        # 	text "BILL: Look, bud,"

        # 	line "just check out"

        # 	cont "some of my rare"

        # 	cont "#MON on my PC!"

        # 	done


