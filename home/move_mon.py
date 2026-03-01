class Z80_home_move_mon:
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
        # ; Copies [hl, bc) to [de, de + bc - hl).

        # ; In other words, the source data is from hl up to but not including bc,

        # ; and the destination is de.

        # LABEL: CopyDataUntil:
        self.A = [hli]
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = self.H
        # Compare A with b
        # Jump to nz, CopyDataUntil
        self.A = self.L
        # Compare A with c
        # Jump to nz, CopyDataUntil
        return
        # 

        # ; Function to remove a pokemon from the party or the current box.

        # ; wWhichPokemon determines the pokemon.

        # ; [wRemoveMonFromBox] == 0 specifies the party.

        # ; [wRemoveMonFromBox] != 0 specifies the current box.

        # LABEL: RemovePokemon:
        # 	jpfar _RemovePokemon

        # 

        # LABEL: AddPartyMon:
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # 	farcall _AddPartyMon

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return
        # 

        # ; calculates all 5 stats of current mon and writes them to [de]

        # LABEL: CalcStats:
        self.C = 0x0
        # .statsLoop

        self.C = (self.C + 1) & 0xFF
        # self.CalcStat()
        # 	ldh a, [hMultiplicand+1]

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # 	ldh a, [hMultiplicand+2]

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = self.C
        # Compare A with NUM_STATS
        # Jump to nz, .statsLoop
        return
        # 

        # ; calculates stat c of current mon

        # ; c: stat to calc (HP=1,Atk=2,Def=3,Spd=4,Spc=5)

        # ; b: consider stat exp?

        # ; hl: base ptr to stat exp values ([hl + 2*c - 1] and [hl + 2*c])

        # LABEL: CalcStat:
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        self.A = self.B
        self.D = self.A
        # Stack operation: push hl
        self.HL = wMonHeader
        self.B = 0x0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hl]  #  read base value of stat
        self.E = self.A
        # Stack operation: pop hl
        # Stack operation: push hl
        # 	sla c

        self.A = self.D
        self.A = self.A & self.A
        # Jump to z, .statExpDone  #  consider stat exp?
        self.HL = (self.HL + BC) & 0xFF  #  skip to corresponding stat exp value
        # .statExpLoop            ; calculates ceil(Sqrt(stat exp)) in b

        self.A = 0
        # 	ldh [hMultiplicand], a

        # 	ldh [hMultiplicand+1], a

        self.B = (self.B + 1) & 0xFF  #  increment current stat exp bonus
        self.A = self.B
        # Compare A with $ff
        # Jump to z, .statExpDone
        # 	ldh [hMultiplicand+2], a

        # 	ldh [hMultiplier], a

        # self.Multiply()
        self.A = [hld]
        self.D = self.A
        # 	ldh a, [hProduct + 3]

        self.A = (self.A - self.D) & 0xFF
        self.A = [hli]
        self.D = self.A
        # 	ldh a, [hProduct + 2]

        # 	sbc d               ; test if (current stat exp bonus)^2 < stat exp

        # Jump to c, .statExpLoop
        # .statExpDone

        # 	srl c

        # Stack operation: pop hl
        # Stack operation: push bc
        self.BC = wPartyMon1DVs - (wPartyMon1HPExp - 1)  #  also wEnemyMonDVs - wEnemyMonHP
        self.HL = (self.HL + BC) & 0xFF
        # Stack operation: pop bc
        self.A = self.C
        # Compare A with $2
        # Jump to z, .getAttackIV
        # Compare A with $3
        # Jump to z, .getDefenseIV
        # Compare A with $4
        # Jump to z, .getSpeedIV
        # Compare A with $5
        # Jump to z, .getSpecialIV
        # .getHpIV

        # Stack operation: push bc
        self.A = [hl]  #  Atk IV
        # 	swap a

        self.A = self.A & $1
        # 	sla a

        # 	sla a

        # 	sla a

        self.B = self.A
        self.A = [hli]  #  Def IV
        self.A = self.A & $1
        # 	sla a

        # 	sla a

        # 	add b

        self.B = self.A
        self.A = [hl]  #  Spd IV
        # 	swap a

        self.A = self.A & $1
        # 	sla a

        # 	add b

        self.B = self.A
        self.A = [hl]  #  Spc IV
        self.A = self.A & $1
        # 	add b      ; HP IV: LSB of the other 4 IVs

        # Stack operation: pop bc
        # Jump to .calcStatFromIV
        # .getAttackIV

        self.A = [hl]
        # 	swap a

        self.A = self.A & $F
        # Jump to .calcStatFromIV
        # .getDefenseIV

        self.A = [hl]
        self.A = self.A & $F
        # Jump to .calcStatFromIV
        # .getSpeedIV

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # 	swap a

        self.A = self.A & $F
        # Jump to .calcStatFromIV
        # .getSpecialIV

        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        self.A = self.A & $F
        # .calcStatFromIV

        self.D = 0x0
        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry
        self.D = (self.D + 1) & 0xFF  #  de = Base + IV
        # .noCarry

        # 	sla e

        # 	rl d                      ; de = (Base + IV) * 2

        # 	srl b

        # 	srl b                     ; b = ceil(Sqrt(stat exp)) / 4

        self.A = self.B
        # 	add e

        # Jump to nc, .noCarry2
        self.D = (self.D + 1) & 0xFF  #  de = (Base + IV) * 2 + ceil(Sqrt(stat exp)) / 4
        # .noCarry2

        # 	ldh [hMultiplicand+2], a

        self.A = self.D
        # 	ldh [hMultiplicand+1], a

        self.A = 0
        # 	ldh [hMultiplicand], a

        self.A = [wCurEnemyLevel]
        # 	ldh [hMultiplier], a

        # self.Multiply()  #  ((Base + IV) * 2 + ceil(Sqrt(stat exp)) / 4) * Level
        # 	ldh a, [hMultiplicand]

        # 	ldh [hDividend], a

        # 	ldh a, [hMultiplicand+1]

        # 	ldh [hDividend+1], a

        # 	ldh a, [hMultiplicand+2]

        # 	ldh [hDividend+2], a

        self.A = 0x64
        # 	ldh [hDivisor], a

        self.A = 0x3
        self.B = self.A
        # self.Divide()  #  (((Base + IV) * 2 + ceil(Sqrt(stat exp)) / 4) * Level) / 100
        self.A = self.C
        # Compare A with $1
        self.A = 5  #  + 5 for non-HP stat
        # Jump to nz, .notHPStat
        self.A = [wCurEnemyLevel]
        self.B = self.A
        # 	ldh a, [hMultiplicand+2]

        # 	add b

        # 	ldh [hMultiplicand+2], a

        # Jump to nc, .noCarry3
        # 	ldh a, [hMultiplicand+1]

        self.A = (self.A + 1) & 0xFF
        # 	ldh [hMultiplicand+1], a ; HP: (((Base + IV) * 2 + ceil(Sqrt(stat exp)) / 4) * Level) / 100 + Level

        # .noCarry3

        self.A = 10  #  +10 for HP stat
        # .notHPStat

        self.B = self.A
        # 	ldh a, [hMultiplicand+2]

        # 	add b

        # 	ldh [hMultiplicand+2], a

        # Jump to nc, .noCarry4
        # 	ldh a, [hMultiplicand+1]

        self.A = (self.A + 1) & 0xFF  #  non-HP: (((Base + IV) * 2 + ceil(Sqrt(stat exp)) / 4) * Level) / 100 + 5
        # 	ldh [hMultiplicand+1], a ; HP: (((Base + IV) * 2 + ceil(Sqrt(stat exp)) / 4) * Level) / 100 + Level + 10

        # .noCarry4

        # 	ldh a, [hMultiplicand+1] ; check for overflow (>999)

        # Compare A with HIGH(MAX_STAT_VALUE) + 1
        # Jump to nc, .overflow
        # Compare A with HIGH(MAX_STAT_VALUE)
        # Jump to c, .noOverflow
        # 	ldh a, [hMultiplicand+2]

        # Compare A with LOW(MAX_STAT_VALUE) + 1
        # Jump to c, .noOverflow
        # .overflow

        self.A = HIGH(MAX_STAT_VALUE)  #  overflow: cap at 999
        # 	ldh [hMultiplicand+1], a

        self.A = LOW(MAX_STAT_VALUE)
        # 	ldh [hMultiplicand+2], a

        # .noOverflow

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return
        # 

        # LABEL: AddEnemyMonToPlayerParty:
        # 	homecall_sf _AddEnemyMonToPlayerParty

        return
        # 

        # LABEL: MoveMon:
        # 	homecall_sf _MoveMon

        return

