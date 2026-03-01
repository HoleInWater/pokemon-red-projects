class Z80_engine_overworld_emotion_bubbles:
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
        # LABEL: EmotionBubble
        self.A = [wWhichEmotionBubble]
        self.C = self.A
        self.B = 0
        self.HL = EmotionBubblesPointerTable
        self.HL = (self.HL + BC) & 0xFF
        self.HL = (self.HL + BC) & 0xFF
        self.E = [hl]
        self.HL = (self.HL + 1) & 0xFF
        self.D = [hl]
        self.HL = vChars1 tile $78
        # 	lb bc, BANK(EmotionBubbles), 4

        # self.CopyVideoData()
        self.A = [wUpdateSpritesEnabled]
        # Stack operation: push af
        self.A = 0xff
        # 	ld [wUpdateSpritesEnabled], a

        self.A = [wMovementFlags]
        # 	bit BIT_LEDGE_OR_FISHING, a ; are the last 4 OAM entries reserved for a shadow or fishing rod?

        self.HL = wShadowOAMSprite35Attributes
        self.DE = wShadowOAMSprite39Attributes
        # Jump to z, .next
        self.HL = wShadowOAMSprite31Attributes
        self.DE = wShadowOAMSprite35Attributes
        # 

        # ; Copy OAM data 16 bytes forward to make room for emotion bubble OAM data at the

        # ; start of the OAM buffer.

        # .next

        self.BC = 0x90
        # .loop

        self.A = [hl]
        # 	ld [de], a

        self.HL = (self.HL - 1) & 0xFF
        self.DE = (self.DE - 1) & 0xFF
        self.BC = (self.BC - 1) & 0xFF
        self.A = self.C
        self.A = self.A | self.B
        # Jump to nz, .loop
        # 

        # ; get the screen coordinates of the sprite the bubble is to be displayed above

        self.HL = wSpritePlayerStateData1YPixels
        self.A = [wEmotionBubbleSpriteIndex]
        # 	swap a

        self.C = self.A
        self.B = 0
        self.HL = (self.HL + BC) & 0xFF
        self.A = [hli]
        self.B = self.A
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]
        # 	add $8

        self.C = self.A
        # 

        self.DE = EmotionBubblesOAMBlock
        self.A = 0
        # self.WriteOAMBlock()
        self.C = 60
        # self.DelayFrames()
        # Stack operation: pop af
        # 	ld [wUpdateSpritesEnabled], a

        # self.DelayFrame()
        # Jump to UpdateSprites
        # 

        # LABEL: EmotionBubblesPointerTable
        # ; entries correspond to *_BUBBLE constants

        # 	dw ShockEmote

        # 	dw QuestionEmote

        # 	dw HappyEmote

        # 

        # LABEL: EmotionBubblesOAMBlock
        # ; tile ID, attributes

        # 	db $f8, 0

        # 	db $f9, 0

        # 	db $fa, 0

        # 	db $fb, 0

        # 

        # LABEL: EmotionBubbles
        # ShockEmote:    INCBIN "gfx/emotes/shock.2bpp"

        # QuestionEmote: INCBIN "gfx/emotes/question.2bpp"

        # HappyEmote:    INCBIN "gfx/emotes/happy.2bpp"


