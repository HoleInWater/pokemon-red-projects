class Z80_engine_battle_read_trainer_party:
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
        # LABEL: ReadTrainer
        # 

        # ; don't change any moves in a link battle

        self.A = [wLinkState]
        self.A = self.A & self.A
        # 	ret nz

        # 

        # ; set [wEnemyPartyCount] to 0, [wEnemyPartySpecies] to FF

        # ; XXX first is total enemy pokemon?

        # ; XXX second is species of first pokemon?

        self.HL = wEnemyPartyCount
        self.A = 0
        # 	ld [hli], a

        self.A = (self.A - 1) & 0xFF
        # 	ld [hl], a

        # 

        # ; get the pointer to trainer data for this class

        self.A = [wCurOpponent]
        self.A = (self.A - OPP_ID_OFFSET + 1) & 0xFF  #  convert value from pokemon to trainer
        # 	add a

        self.HL = TrainerDataPointers
        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF  #  hl points to trainer class
        self.A = [hli]
        self.H = [hl]
        self.L = self.A
        self.A = [wTrainerNo]
        self.B = self.A
        # ; At this point b contains the trainer number,

        # ; and hl points to the trainer class.

        # ; Our next task is to iterate through the trainers,

        # ; decrementing b each time, until we get to the right one.

        # .CheckNextTrainer

        self.B = (self.B - 1) & 0xFF
        # Jump to z, .IterateTrainer
        # .SkipTrainer

        self.A = [hli]
        self.A = self.A & self.A
        # Jump to nz, .SkipTrainer
        # Jump to .CheckNextTrainer
        # 

        # ; if the first byte of trainer data is FF,

        # ; - each pokemon has a specific level

        # ;      (as opposed to the whole team being of the same level)

        # ; - if [wLoneAttackNo] != 0, one pokemon on the team has a special move

        # ; else the first byte is the level of every pokemon on the team

        # .IterateTrainer

        self.A = [hli]
        # Compare A with $FF  #  is the trainer special?
        # Jump to z, .SpecialTrainer  #  if so, check for special moves
        # 	ld [wCurEnemyLevel], a

        # .LoopTrainerData

        self.A = [hli]
        self.A = self.A & self.A  #  have we reached the end of the trainer data?
        # Jump to z, .FinishUp
        # 	ld [wCurPartySpecies], a

        self.A = ENEMY_PARTY_DATA
        # 	ld [wMonDataLocation], a

        # Stack operation: push hl
        # self.AddPartyMon()
        # Stack operation: pop hl
        # Jump to .LoopTrainerData
        # .SpecialTrainer

        # ; if this code is being run:

        # ; - each pokemon has a specific level

        # ;      (as opposed to the whole team being of the same level)

        # ; - if [wLoneAttackNo] != 0, one pokemon on the team has a special move

        self.A = [hli]
        self.A = self.A & self.A  #  have we reached the end of the trainer data?
        # Jump to z, .AddLoneMove
        # 	ld [wCurEnemyLevel], a

        self.A = [hli]
        # 	ld [wCurPartySpecies], a

        self.A = ENEMY_PARTY_DATA
        # 	ld [wMonDataLocation], a

        # Stack operation: push hl
        # self.AddPartyMon()
        # Stack operation: pop hl
        # Jump to .SpecialTrainer
        # .AddLoneMove

        # ; does the trainer have a single monster with a different move?

        self.A = [wLoneAttackNo]  #  Brock is 01, Misty is 02, Erika is 04, etc
        self.A = self.A & self.A
        # Jump to z, .AddTeamMove
        self.A = (self.A - 1) & 0xFF
        # 	add a

        self.C = self.A
        self.B = 0
        self.HL = LoneMoves
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.D = [hl]
        self.HL = wEnemyMon1Moves + 2
        self.BC = wEnemyMon2 - wEnemyMon1
        # self.AddNTimes()
        # 	ld [hl], d

        # Jump to .FinishUp
        # .AddTeamMove

        # ; check if our trainer's team has special moves

        # 

        # ; get trainer class number

        self.A = [wCurOpponent]
        self.A = (self.A - OPP_ID_OFFSET) & 0xFF
        self.B = self.A
        self.HL = TeamMoves
        # 

        # ; iterate through entries in TeamMoves, checking each for our trainer class

        # .IterateTeamMoves

        self.A = [hli]
        # Compare A with b
        # Jump to z, .GiveTeamMoves  #  is there a match?
        self.HL = (self.HL + 1) & 0xFF  #  if not, go to the next entry
        self.A = (self.A + 1) & 0xFF
        # Jump to nz, .IterateTeamMoves
        # 

        # ; no matches found. is this trainer champion rival?

        self.A = self.B
        # Compare A with RIVAL3
        # Jump to z, .ChampionRival
        # Jump to .FinishUp  #  nope
        # .GiveTeamMoves

        self.A = [hl]
        # 	ld [wEnemyMon5Moves + 2], a

        # Jump to .FinishUp
        # .ChampionRival ; give moves to his team

        # 

        # ; pidgeot

        self.A = SKY_ATTACK
        # 	ld [wEnemyMon1Moves + 2], a

        # 

        # ; starter

        self.A = [wRivalStarter]
        # Compare A with STARTER3
        self.B = MEGA_DRAIN
        # Jump to z, .GiveStarterMove
        # Compare A with STARTER1
        self.B = FIRE_BLAST
        # Jump to z, .GiveStarterMove
        self.B = BLIZZARD  #  must be squirtle
        # .GiveStarterMove

        self.A = self.B
        # 	ld [wEnemyMon6Moves + 2], a

        # .FinishUp

        # ; clear wAmountMoneyWon addresses

        self.A = 0
        self.DE = wAmountMoneyWon
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # 	ld [de], a

        self.A = [wCurEnemyLevel]
        self.B = self.A
        # .LastLoop

        # ; update wAmountMoneyWon addresses (money to win) based on enemy's level

        self.HL = wTrainerBaseMoney + 1
        self.C = 2  #  wAmountMoneyWon is a 3-byte number
        # Stack operation: push bc
        # 	predef AddBCDPredef

        # Stack operation: pop bc
        self.DE = (self.DE + 1) & 0xFF
        self.DE = (self.DE + 1) & 0xFF
        self.B = (self.B - 1) & 0xFF
        # Jump to nz, .LastLoop  #  repeat wCurEnemyLevel times
        return

