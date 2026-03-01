class Z80_scripts_RedsHouse2F:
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
        # LABEL: RedsHouse2F_Script
        # self.EnableAutoTextBoxDrawing()
        self.HL = RedsHouse2F_ScriptPointers
        self.A = [wRedsHouse2FCurScript]
        # Jump to CallFunctionInTable
        # 

        # LABEL: RedsHouse2F_ScriptPointers
        # 	def_script_pointers

        # 	dw_const RedsHouse2FDefaultScript, SCRIPT_REDSHOUSE2F_DEFAULT

        # 	dw_const RedsHouse2FNoopScript,    SCRIPT_REDSHOUSE2F_NOOP

        # 

        # LABEL: RedsHouse2FDefaultScript
        self.A = 0
        # 	ldh [hJoyHeld], a

        self.A = PLAYER_DIR_UP
        # 	ld [wPlayerMovingDirection], a

        self.A = SCRIPT_REDSHOUSE2F_NOOP
        # 	ld [wRedsHouse2FCurScript], a

        return
        # 

        # LABEL: RedsHouse2FNoopScript
        return
        # 

        # LABEL: RedsHouse2F_TextPointers
        # 	def_text_pointers

        # 

        # 	text_end ; unused


