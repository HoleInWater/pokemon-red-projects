class Z80_scripts_CeruleanCaveB1F:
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
        # LABEL: CeruleanCaveB1F_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = CeruleanCaveB1FTrainerHeaders
        self.DE = CeruleanCaveB1F_ScriptPointers
        self.A = [wCeruleanCaveB1FCurScript]
        # self.ExecuteCurMapScriptInTable()
        # 	ld [wCeruleanCaveB1FCurScript], a

        return
        # 

        # LABEL: CeruleanCaveB1F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const CheckFightingMapTrainers,              SCRIPT_CERULEANCAVEB1F_DEFAULT

        # 	dw_const DisplayEnemyTrainerTextAndStartBattle, SCRIPT_CERULEANCAVEB1F_START_BATTLE

        # 	dw_const EndTrainerBattle,                      SCRIPT_CERULEANCAVEB1F_END_BATTLE

        # 

        # LABEL: CeruleanCaveB1F_TextPointers
        # 	def_text_pointers

        # 	dw_const CeruleanCaveB1FMewtwoText, TEXT_CERULEANCAVEB1F_MEWTWO

        # 	dw_const PickUpItemText,            TEXT_CERULEANCAVEB1F_ULTRA_BALL

        # 	dw_const PickUpItemText,            TEXT_CERULEANCAVEB1F_MAX_REVIVE

        # 

        # LABEL: CeruleanCaveB1FTrainerHeaders
        # 	def_trainers

        # LABEL: MewtwoTrainerHeader
        # 	trainer EVENT_BEAT_MEWTWO, 0, MewtwoBattleText, MewtwoBattleText, MewtwoBattleText

        # 	db -1 ; end

        # 

        # LABEL: CeruleanCaveB1FMewtwoText
        # 	text_asm

        self.HL = MewtwoTrainerHeader
        # self.TalkToTrainer()
        # Jump to TextScriptEnd
        # 

        # LABEL: MewtwoBattleText
        # 	text_far _MewtwoBattleText

        # 	text_asm

        self.A = MEWTWO
        # self.PlayCry()
        # self.WaitForSoundToFinish()
        # Jump to TextScriptEnd

