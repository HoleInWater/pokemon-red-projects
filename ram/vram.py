class Z80_ram_vram:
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
        # SECTION "VRAM", VRAM

        # 

        # UNION

        # ; generic

        # vChars0:: ds $80 tiles

        # vChars1:: ds $80 tiles

        # vChars2:: ds $80 tiles

        # vBGMap0:: ds TILEMAP_AREA

        # vBGMap1:: ds TILEMAP_AREA

        # 

        # NEXTU

        # ; battle/menu

        # vSprites::  ds $80 tiles

        # vFont::     ds $80 tiles

        # vFrontPic:: ds 7 * 7 tiles

        # vBackPic::  ds 7 * 7 tiles

        # 

        # NEXTU

        # ; overworld

        # vNPCSprites::  ds $80 tiles

        # vNPCSprites2:: ds $80 tiles

        # vTileset::     ds $80 tiles

        # 

        # NEXTU

        # ; title

        # 	ds $80 tiles

        # vTitleLogo::  ds $80 tiles

        # 	ds 7 * 7 tiles

        # vTitleLogo2:: ds 30 tiles

        # 

        # ENDU

        # 

        # ENDSECTION


