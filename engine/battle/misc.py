class Z80_engine_battle_misc:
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
        # ; formats a string at wMovesString that lists the moves at wMoves

        # LABEL: FormatMovesString
        self.HL = wMoves
        self.DE = wMovesString
        self.B = 0x0
        # .printMoveNameLoop

        self.A = [hli]
        self.A = self.A & self.A  #  end of move list?
        # Jump to z, .printDashLoop  #  print dashes when no moves are left
        # Stack operation: push hl
        # 	ld [wNameListIndex], a

        self.A = BANK(MoveNames)
        # 	ld [wPredefBank], a

        self.A = MOVE_NAME
        # 	ld [wNameListType], a

        # self.GetName()
        self.HL = wNameBuffer
        # .copyNameLoop

        self.A = [hli]
        # Compare A with "@"
        # Jump to z, .doneCopyingName
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Jump to .copyNameLoop
        # .doneCopyingName

        self.A = self.B
        # 	ld [wNumMovesMinusOne], a

        self.B = (self.B + 1) & 0xFF
        self.A = "<NEXT>"
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: pop hl
        self.A = self.B
        # Compare A with NUM_MOVES
        # Jump to z, .done
        # Jump to .printMoveNameLoop
        # .printDashLoop

        self.A = "-"
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.B = (self.B + 1) & 0xFF
        self.A = self.B
        # Compare A with NUM_MOVES
        # Jump to z, .done
        self.A = "<NEXT>"
        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        # Jump to .printDashLoop
        # .done

        self.A = "@"
        # 	ld [de], a

        return
        # 

        # ; XXX this is called in a few places, but it doesn't appear to do anything useful

        # LABEL: InitList
        self.A = [wInitListType]
        # Compare A with INIT_ENEMYOT_LIST
        # Jump to nz, .notEnemy
        self.HL = wEnemyPartyCount
        self.DE = wEnemyMonOT
        self.A = ENEMYOT_NAME
        # Jump to .done
        # .notEnemy

        # Compare A with INIT_PLAYEROT_LIST
        # Jump to nz, .notPlayer
        self.HL = wPartyCount
        self.DE = wPartyMonOT
        self.A = PLAYEROT_NAME
        # Jump to .done
        # .notPlayer

        # Compare A with INIT_MON_LIST
        # Jump to nz, .notMonster
        self.HL = wItemList
        self.DE = MonsterNames
        self.A = MONSTER_NAME
        # Jump to .done
        # .notMonster

        # Compare A with INIT_BAG_ITEM_LIST
        # Jump to nz, .notBag
        self.HL = wNumBagItems
        self.DE = ItemNames
        self.A = ITEM_NAME
        # Jump to .done
        # .notBag

        self.HL = wItemList
        self.DE = ItemNames
        self.A = ITEM_NAME
        # .done

        # 	ld [wNameListType], a

        self.A = self.L
        # 	ld [wListPointer], a

        self.A = self.H
        # 	ld [wListPointer + 1], a

        self.A = self.E
        # 	ld [wUnusedNamePointer], a

        self.A = self.D
        # 	ld [wUnusedNamePointer + 1], a

        self.BC = ItemPrices
        self.A = self.C
        # 	ld [wItemPrices], a

        self.A = self.B
        # 	ld [wItemPrices + 1], a

        return
        # 

        # ; get species of mon e in list [wMonDataLocation] for LoadMonData

        # LABEL: GetMonSpecies
        self.HL = wPartySpecies
        self.A = [wMonDataLocation]
        self.A = self.A & self.A
        # Jump to z, .getSpecies
        self.A = (self.A - 1) & 0xFF
        # Jump to z, .enemyParty
        self.HL = wBoxSpecies
        # Jump to .getSpecies
        # .enemyParty

        self.HL = wEnemyPartySpecies
        # .getSpecies

        self.D = 0
        self.HL = (self.HL + DE) & 0xFF
        self.A = [hl]
        # 	ld [wCurPartySpecies], a

        return

