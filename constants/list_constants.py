class Z80_constants_list_constants:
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
        # ; list menu IDs

        # 	const_def

        # 	const PCPOKEMONLISTMENU  ; $00 ; PC pokemon withdraw/deposit lists

        # 	const MOVESLISTMENU      ; $01 ; XXX where is this used?

        # 	const PRICEDITEMLISTMENU ; $02 ; Pokemart buy menu / Pokemart buy/sell choose quantity menu

        # 	const ITEMLISTMENU       ; $03 ; Start menu Item menu / Pokemart sell menu

        # 	const SPECIALLISTMENU    ; $04 ; list of special "items" e.g. floor list in elevators / list of badges

        # 

        # ; NamePointers indexes (see home/names2.asm)

        # 	const_def 1

        # 	const MONSTER_NAME  ; 1

        # 	const MOVE_NAME     ; 2

        # 	const UNUSED_NAME   ; 3

        # 	const ITEM_NAME     ; 4

        # 	const PLAYEROT_NAME ; 5

        # 	const ENEMYOT_NAME  ; 6

        # 	const TRAINER_NAME  ; 7

        # 

        # 	const_def 1

        # 	const INIT_ENEMYOT_LIST    ; 1

        # 	const INIT_BAG_ITEM_LIST   ; 2

        # 	const INIT_OTHER_ITEM_LIST ; 3

        # 	const INIT_PLAYEROT_LIST   ; 4

        # 	const INIT_MON_LIST        ; 5


