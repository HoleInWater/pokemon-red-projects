class Z80_home_names:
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
        # LABEL: GetMonName:
        # Stack operation: push hl
        # 	ldh a, [hLoadedROMBank]

        # Stack operation: push af
        self.A = BANK(MonsterNames)
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        self.A = [wNamedObjectIndex]
        self.A = (self.A - 1) & 0xFF
        self.HL = MonsterNames
        self.C = NAME_LENGTH - 1
        self.B = 0
        # self.AddNTimes()
        self.DE = wNameBuffer
        # Stack operation: push de
        self.BC = NAME_LENGTH - 1
        # self.CopyData()
        self.HL = wNameBuffer + NAME_LENGTH - 1
        # 	ld [hl], "@"

        # Stack operation: pop de
        # Stack operation: pop af
        # 	ldh [hLoadedROMBank], a

        # 	ld [rROMB], a

        # Stack operation: pop hl
        return
        # 

        # LABEL: GetItemName:
        # ; given an item ID at [wNamedObjectIndex], store the name of the item in wNameBuffer

        # Stack operation: push hl
        # Stack operation: push bc
        self.A = [wNamedObjectIndex]
        # Compare A with HM01  #  is this a TM/HM?
        # Jump to nc, .Machine
        # 

        # 	ld [wNameListIndex], a

        self.A = ITEM_NAME
        # 	ld [wNameListType], a

        self.A = BANK(ItemNames)
        # 	ld [wPredefBank], a

        # self.GetName()
        # Jump to .Finish
        # 

        # .Machine

        # self.GetMachineName()
        # .Finish

        self.DE = wNameBuffer
        # Stack operation: pop bc
        # Stack operation: pop hl
        return
        # 

        # LABEL: GetMachineName:
        # ; copies the name of the TM/HM in [wNamedObjectIndex] to wNameBuffer

        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        self.A = [wNamedObjectIndex]
        # Stack operation: push af
        # Compare A with TM01  #  is this a TM? [not HM]
        # Jump to nc, .WriteTM
        # ; if HM, then write "HM" and add NUM_HMS to the item ID, so we can reuse the

        # ; TM printing code

        # 	add NUM_HMS

        # 	ld [wNamedObjectIndex], a

        self.HL = HiddenPrefix  #  points to "HM"
        self.BC = 2
        # Jump to .WriteMachinePrefix
        # .WriteTM

        self.HL = TechnicalPrefix  #  points to "TM"
        self.BC = 2
        # .WriteMachinePrefix

        self.DE = wNameBuffer
        # self.CopyData()
        # 

        # ; now get the machine number and convert it to text

        self.A = [wNamedObjectIndex]
        self.A = (self.A - TM01 - 1) & 0xFF
        self.B = "0"
        # .FirstDigit

        self.A = (self.A - 10) & 0xFF
        # Jump to c, .SecondDigit
        self.B = (self.B + 1) & 0xFF
        # Jump to .FirstDigit
        # .SecondDigit

        # 	add 10

        # Stack operation: push af
        self.A = self.B
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: pop af
        self.B = "0"
        # 	add b

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = "@"
        # 	ld [de], a

        # Stack operation: pop af
        # 	ld [wNamedObjectIndex], a

        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        return
        # 

        # LABEL: TechnicalPrefix:
        # 	db "TM"

        # LABEL: HiddenPrefix:
        # 	db "HM"

        # 

        # ; sets carry if item is HM, clears carry if item is not HM

        # ; Input: a = item ID

        # LABEL: IsItemHM:
        # Compare A with HM01
        # Jump to c, .notHM
        # Compare A with TM01
        return
        # .notHM

        self.A = self.A & self.A
        return
        # 

        # ; sets carry if move is an HM, clears carry if move is not an HM

        # ; Input: a = move ID

        # LABEL: IsMoveHM:
        self.HL = HMMoves
        self.DE = 1
        # Jump to IsInArray
        # 

        # LABEL: HMMoves:
        # INCLUDE "data/moves/hm_moves.asm"

        # 

        # LABEL: GetMoveName:
        # Stack operation: push hl
        self.A = MOVE_NAME
        # 	ld [wNameListType], a

        self.A = [wNamedObjectIndex]
        # 	ld [wNameListIndex], a

        self.A = BANK(MoveNames)
        # 	ld [wPredefBank], a

        # self.GetName()
        self.DE = wNameBuffer
        # Stack operation: pop hl
        return

