class Z80_data_trainers_name_pointers:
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
        # LABEL: TrainerNamePointers
        # ; These are only used for trainers' defeat speeches.

        # ; They were originally shortened variants of the trainer class names

        # ; in the Japanese versions, but are now redundant with TrainerNames.

        # 	table_width 2

        # 	dw .YoungsterName

        # 	dw .BugCatcherName

        # 	dw .LassName

        # 	dw wTrainerName

        # 	dw .JrTrainerMName

        # 	dw .JrTrainerFName

        # 	dw .PokemaniacName

        # 	dw .SuperNerdName

        # 	dw wTrainerName

        # 	dw wTrainerName

        # 	dw .BurglarName

        # 	dw .EngineerName

        # 	dw .UnusedJugglerName

        # 	dw wTrainerName

        # 	dw .SwimmerName

        # 	dw wTrainerName

        # 	dw wTrainerName

        # 	dw .BeautyName

        # 	dw wTrainerName

        # 	dw .RockerName

        # 	dw .JugglerName

        # 	dw wTrainerName

        # 	dw wTrainerName

        # 	dw .BlackbeltName

        # 	dw wTrainerName

        # 	dw .ProfOakName

        # 	dw .ChiefName

        # 	dw .ScientistName

        # 	dw wTrainerName

        # 	dw .RocketName

        # 	dw .CooltrainerMName

        # 	dw .CooltrainerFName

        # 	dw wTrainerName

        # 	dw wTrainerName

        # 	dw wTrainerName

        # 	dw wTrainerName

        # 	dw wTrainerName

        # 	dw wTrainerName

        # 	dw wTrainerName

        # 	dw wTrainerName

        # 	dw wTrainerName

        # 	dw wTrainerName

        # 	dw wTrainerName

        # 	dw wTrainerName

        # 	dw wTrainerName

        # 	dw wTrainerName

        # 	dw wTrainerName

        # 	assert_table_length NUM_TRAINERS

        # 

        # .YoungsterName:     db "YOUNGSTER@"

        # .BugCatcherName:    db "BUG CATCHER@"

        # .LassName:          db "LASS@"

        # .JrTrainerMName:    db "JR.TRAINER♂@"

        # .JrTrainerFName:    db "JR.TRAINER♀@"

        # .PokemaniacName:    db "POKéMANIAC@"

        # .SuperNerdName:     db "SUPER NERD@"

        # .BurglarName:       db "BURGLAR@"

        # .EngineerName:      db "ENGINEER@"

        # .UnusedJugglerName: db "JUGGLER@"

        # .SwimmerName:       db "SWIMMER@"

        # .BeautyName:        db "BEAUTY@"

        # .RockerName:        db "ROCKER@"

        # .JugglerName:       db "JUGGLER@"

        # .BlackbeltName:     db "BLACKBELT@"

        # .ProfOakName:       db "PROF.OAK@"

        # .ChiefName:         db "CHIEF@"

        # .ScientistName:     db "SCIENTIST@"

        # .RocketName:        db "ROCKET@"

        # .CooltrainerMName:  db "COOLTRAINER♂@"

        # .CooltrainerFName:  db "COOLTRAINER♀@"


