class Z80_macros_vc:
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
        # MACRO vc_hook

        # 	IF DEF(_RED_VC) || DEF(_BLUE_VC)

        # LABEL: .VC_\1:
        # 	ENDC

        # ENDM

        # 

        # MACRO vc_hook_red

        # 	IF DEF(_RED_VC)

        # LABEL: .VC_\1:
        # 	ENDC

        # ENDM

        # 

        # MACRO vc_hook_blue

        # 	IF DEF(_BLUE_VC)

        # LABEL: .VC_\1:
        # 	ENDC

        # ENDM

        # 

        # MACRO vc_patch

        # 	IF DEF(_RED_VC) || DEF(_BLUE_VC)

        # 		ASSERT !DEF(CURRENT_VC_PATCH), "Already started a vc_patch"

        # 		DEF CURRENT_VC_PATCH EQUS "\1"

        # LABEL: .VC_{CURRENT_VC_PATCH}:
        # 	ENDC

        # ENDM

        # 

        # MACRO vc_patch_end

        # 	IF DEF(_RED_VC) || DEF(_BLUE_VC)

        # 		ASSERT DEF(CURRENT_VC_PATCH), "No vc_patch started"

        # LABEL: .VC_{CURRENT_VC_PATCH}_End:
        # 		PURGE CURRENT_VC_PATCH

        # 	ENDC

        # ENDM

        # 

        # MACRO vc_assert

        # 	IF DEF(_RED_VC) || DEF(_BLUE_VC)

        # 		ASSERT \#

        # 	ENDC

        # ENDM


