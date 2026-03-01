class Z80_home_load_font:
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
        # LABEL: LoadFontTilePatterns:
        # 	ldh a, [rLCDC]

        # 	bit B_LCDC_ENABLE, a

        # Jump to nz, .on
        # .off

        self.HL = FontGraphics
        self.DE = vFont
        self.BC = FontGraphicsEnd - FontGraphics
        self.A = BANK(FontGraphics)
        # Jump to FarCopyDataDouble  #  if LCD is off, transfer all at once
        # .on

        self.DE = FontGraphics
        self.HL = vFont
        # 	lb bc, BANK(FontGraphics), (FontGraphicsEnd - FontGraphics) / $8

        # Jump to CopyVideoDataDouble  #  if LCD is on, transfer during V-blank
        # 

        # LABEL: LoadTextBoxTilePatterns:
        # 	ldh a, [rLCDC]

        # 	bit B_LCDC_ENABLE, a

        # Jump to nz, .on
        # .off

        self.HL = TextBoxGraphics
        self.DE = vChars2 tile $60
        self.BC = TextBoxGraphicsEnd - TextBoxGraphics
        self.A = BANK(TextBoxGraphics)
        # Jump to FarCopyData2  #  if LCD is off, transfer all at once
        # .on

        self.DE = TextBoxGraphics
        self.HL = vChars2 tile $60
        # 	lb bc, BANK(TextBoxGraphics), (TextBoxGraphicsEnd - TextBoxGraphics) / $10

        # Jump to CopyVideoData  #  if LCD is on, transfer during V-blank
        # 

        # LABEL: LoadHpBarAndStatusTilePatterns:
        # 	ldh a, [rLCDC]

        # 	bit B_LCDC_ENABLE, a

        # Jump to nz, .on
        # .off

        self.HL = HpBarAndStatusGraphics
        self.DE = vChars2 tile $62
        self.BC = HpBarAndStatusGraphicsEnd - HpBarAndStatusGraphics
        self.A = BANK(HpBarAndStatusGraphics)
        # Jump to FarCopyData2  #  if LCD is off, transfer all at once
        # .on

        self.DE = HpBarAndStatusGraphics
        self.HL = vChars2 tile $62
        # 	lb bc, BANK(HpBarAndStatusGraphics), (HpBarAndStatusGraphicsEnd - HpBarAndStatusGraphics) / $10

        # Jump to CopyVideoData  #  if LCD is on, transfer during V-blank

