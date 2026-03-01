class Z80_engine_menus_display_text_id_init:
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
        # ; function that performs initialization for DisplayTextID

        # LABEL: DisplayTextIDInit:
        self.A = 0
        # 	ld [wListMenuID], a

        self.A = [wAutoTextBoxDrawingControl]
        # 	bit BIT_NO_AUTO_TEXT_BOX, a

        # Jump to nz, .skipDrawingTextBoxBorder
        # 	ldh a, [hTextID]

        self.A = self.A & self.A
        # Jump to nz, .notStartMenu
        # ; if text ID is 0 (i.e. the start menu)

        # ; Note that the start menu text border is also drawn in the function directly

        # ; below this, so this seems unnecessary.

        # 	CheckEvent EVENT_GOT_POKEDEX

        # ; start menu with pokedex

        # 	hlcoord 10, 0

        self.B = 0x0e
        self.C = 0x08
        # Jump to nz, .drawTextBoxBorder
        # ; start menu without pokedex

        # 	hlcoord 10, 0

        self.B = 0x0c
        self.C = 0x08
        # Jump to .drawTextBoxBorder
        # ; if text ID is not 0 (i.e. not the start menu) then do a standard dialogue text box

        # .notStartMenu

        # 	hlcoord 0, 12

        self.B = 0x04
        self.C = 0x12
        # .drawTextBoxBorder

        # self.TextBoxBorder()
        # .skipDrawingTextBoxBorder

        self.HL = wFontLoaded
        # 	set BIT_FONT_LOADED, [hl]

        self.HL = wMiscFlags
        # 	bit BIT_NO_SPRITE_UPDATES, [hl]

        # 	res BIT_NO_SPRITE_UPDATES, [hl]

        # Jump to nz, .skipMovingSprites
        # self.UpdateSprites()
        # .skipMovingSprites

        # ; loop to copy [x#SPRITESTATEDATA1_FACINGDIRECTION] to

        # ; [x#SPRITESTATEDATA2_ORIGFACINGDIRECTION] for each non-player sprite

        # ; this is done because when you talk to an NPC, they turn to look your way

        # ; the original direction they were facing must be restored after the dialogue is over

        self.HL = wSprite01StateData1FacingDirection
        self.C = 0x0f
        self.DE = 0x10
        # .spriteFacingDirectionCopyLoop

        self.A = [hl]  #  x#SPRITESTATEDATA1_FACINGDIRECTION
        self.H = (self.H + 1) & 0xFF
        # 	ld [hl], a ; [x#SPRITESTATEDATA2_ORIGFACINGDIRECTION]

        self.H = (self.H - 1) & 0xFF
        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .spriteFacingDirectionCopyLoop
        # ; loop to force all the sprites in the middle of animation to stand still

        # ; (so that they don't like they're frozen mid-step during the dialogue)

        self.HL = wSpritePlayerStateData1ImageIndex
        self.DE = 0x10
        self.C = self.E
        # .spriteStandStillLoop

        self.A = [hl]
        # Compare A with $ff  #  is the sprite visible?
        # Jump to z, .nextSprite
        # ; if it is visible

        self.A = self.A & $FC
        # 	ld [hl], a

        # .nextSprite

        self.HL = (self.HL + DE) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .spriteStandStillLoop
        self.B = HIGH(vBGMap1)
        # self.CopyScreenTileBufferToVRAM()  #  transfer background in WRAM to VRAM
        self.A = 0
        # 	ldh [hWY], a ; put the window on the screen

        # self.LoadFontTilePatterns()
        self.A = 0x01
        # 	ldh [hAutoBGTransferEnabled], a ; enable continuous WRAM to VRAM transfer each V-blank

        return

