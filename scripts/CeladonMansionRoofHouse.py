class Z80_scripts_CeladonMansionRoofHouse:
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
        # LABEL: CeladonMansionRoofHouse_Script
        # Jump to EnableAutoTextBoxDrawing
        # 

        # LABEL: CeladonMansionRoofHouse_TextPointers
        # 	def_text_pointers

        # 	dw_const CeladonMansionRoofHouseHikerText,         TEXT_CELADONMANSION_ROOF_HOUSE_HIKER

        # 	dw_const CeladonMansionRoofHouseEeveePokeballText, TEXT_CELADONMANSION_ROOF_HOUSE_EEVEE_POKEBALL

        # 

        # LABEL: CeladonMansionRoofHouseHikerText
        # 	text_far _CeladonMansionRoofHouseHikerText

        # 	text_end

        # 

        # LABEL: CeladonMansionRoofHouseEeveePokeballText
        # 	text_asm

        # 	lb bc, EEVEE, 25

        # self.GivePokemon()
        # Jump to nc, .party_full
        self.A = HS_CELADON_MANSION_EEVEE_GIFT
        # 	ld [wMissableObjectIndex], a

        # 	predef HideObject

        # .party_full

        # Jump to TextScriptEnd

