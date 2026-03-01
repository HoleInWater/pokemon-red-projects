class Z80_engine_battle_draw_hud_pokeball_gfx:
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
        # LABEL: DrawAllPokeballs
        # self.LoadPartyPokeballGfx()
        # self.SetupOwnPartyPokeballs()
        self.A = [wIsInBattle]
        self.A = (self.A - 1) & 0xFF
        # 	ret z ; return if wild pokémon

        # Jump to SetupEnemyPartyPokeballs
        # 

        # LABEL: DrawEnemyPokeballs
        # self.LoadPartyPokeballGfx()
        # Jump to SetupEnemyPartyPokeballs
        # 

        # LABEL: LoadPartyPokeballGfx
        self.DE = PokeballTileGraphics
        self.HL = vSprites tile $31
        # 	lb bc, BANK(PokeballTileGraphics), (PokeballTileGraphicsEnd - PokeballTileGraphics) / $10

        # Jump to CopyVideoData
        # 

        # LABEL: SetupOwnPartyPokeballs
        # self.PlacePlayerHUDTiles()
        self.HL = wPartyMon1
        self.DE = wPartyCount
        # self.SetupPokeballs()
        self.A = 0x60
        self.HL = wBaseCoordX
        # 	ld [hli], a

        # 	ld [hl], a

        self.A = 8
        # 	ld [wHUDPokeballGfxOffsetX], a

        self.HL = wShadowOAM
        # Jump to WritePokeballOAMData
        # 

        # LABEL: SetupEnemyPartyPokeballs
        # self.PlaceEnemyHUDTiles()
        self.HL = wEnemyMons
        self.DE = wEnemyPartyCount
        # self.SetupPokeballs()
        self.HL = wBaseCoordX
        self.A = 0x48
        # 	ld [hli], a

        # 	ld [hl], $20

        self.A = -8
        # 	ld [wHUDPokeballGfxOffsetX], a

        self.HL = wShadowOAMSprite06
        # Jump to WritePokeballOAMData
        # 

        # LABEL: SetupPokeballs
        self.A = [de]
        # Stack operation: push af
        self.DE = wBuffer
        self.C = 0xPARTY_LENGT
        self.A = 0x34  #  empty pokeball
        # .emptyloop

        # 	ld [de], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .emptyloop
        # Stack operation: pop af
        self.DE = wBuffer
        # .monloop

        # Stack operation: push af
        # self.PickPokeball()
        self.DE = (self.DE + 1) & 0xFF
        # Stack operation: pop af
        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .monloop
        return
        # 

        # LABEL: PickPokeball
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hli]
        self.A = self.A & self.A
        # Jump to nz, .alive
        self.A = [hl]
        self.A = self.A & self.A
        self.B = 0x33  #  crossed ball (fainted)
        # Jump to z, .done_fainted
        # .alive

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        self.A = [hl]  #  status
        self.A = self.A & self.A
        self.B = 0x32  #  black ball (status)
        # Jump to nz, .done
        self.B = (self.B - 1) & 0xFF  #  regular ball
        # Jump to .done
        # .done_fainted

        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # .done

        self.A = self.B
        # 	ld [de], a

        self.BC = wPartyMon2 - wPartyMon1Status
        self.HL = (self.HL + BC) & 0xFF  #  next mon struct
        return
        # 

        # LABEL: WritePokeballOAMData
        self.DE = wBuffer
        self.C = 0xPARTY_LENGT
        # .loop

        self.A = [wBaseCoordY]
        # 	ld [hli], a

        self.A = [wBaseCoordX]
        # 	ld [hli], a

        self.A = [de]
        # 	ld [hli], a

        self.A = 0
        # 	ld [hli], a

        self.A = [wBaseCoordX]
        self.B = self.A
        self.A = [wHUDPokeballGfxOffsetX]
        # 	add b

        # 	ld [wBaseCoordX], a

        self.DE = (self.DE + 1) & 0xFF
        self.C = (self.C - 1) & 0xFF
        # Jump to nz, .loop
        return
        # 

        # LABEL: PlacePlayerHUDTiles
        self.HL = PlayerBattleHUDGraphicsTiles
        self.DE = wHUDGraphicsTiles
        self.BC = 0x3
        # self.CopyData()
        # 	hlcoord 18, 10

        self.DE = -1
        # Jump to PlaceHUDTiles
        # 

        # LABEL: PlayerBattleHUDGraphicsTiles
        # ; The tile numbers for specific parts of the battle display for the player's pokemon

        # 	db $73 ; unused ($73 is hardcoded into the routine that uses these bytes)

        # 	db $77 ; lower-right corner tile of the HUD

        # 	db $6F ; lower-left triangle tile of the HUD

        # 

        # LABEL: PlaceEnemyHUDTiles
        self.HL = EnemyBattleHUDGraphicsTiles
        self.DE = wHUDGraphicsTiles
        self.BC = 0x3
        # self.CopyData()
        # 	hlcoord 1, 2

        self.DE = 0x1
        # Jump to PlaceHUDTiles
        # 

        # LABEL: EnemyBattleHUDGraphicsTiles
        # ; The tile numbers for specific parts of the battle display for the enemy

        # 	db $73 ; unused ($73 is hardcoded in the routine that uses these bytes)

        # 	db $74 ; lower-left corner tile of the HUD

        # 	db $78 ; lower-right triangle tile of the HUD

        # 

        # LABEL: PlaceHUDTiles
        # 	ld [hl], $73

        self.BC = 0xSCREEN_WIDT
        self.HL = (self.HL + BC) & 0xFF
        self.A = [wHUDGraphicsTiles + 1]  #  leftmost tile
        # 	ld [hl], a

        self.A = 8
        # .loop

        self.HL = (self.HL + DE) & 0xFF
        # 	ld [hl], $76

        self.A = (self.A - 1) & 0xFF
        # Jump to nz, .loop
        self.HL = (self.HL + DE) & 0xFF
        self.A = [wHUDGraphicsTiles + 2]  #  rightmost tile
        # 	ld [hl], a

        return
        # 

        # LABEL: SetupPlayerAndEnemyPokeballs
        # self.LoadPartyPokeballGfx()
        self.HL = wPartyMons
        self.DE = wPartyCount
        # self.SetupPokeballs()
        self.HL = wBaseCoordX
        self.A = 0x50
        # 	ld [hli], a

        # 	ld [hl], $40

        self.A = 8
        # 	ld [wHUDPokeballGfxOffsetX], a

        self.HL = wShadowOAM
        # self.WritePokeballOAMData()
        self.HL = wEnemyMons
        self.DE = wEnemyPartyCount
        # self.SetupPokeballs()
        self.HL = wBaseCoordX
        self.A = 0x50
        # 	ld [hli], a

        # 	ld [hl], $68

        self.HL = wShadowOAMSprite06
        # Jump to WritePokeballOAMData
        # 

        # ; four tiles: pokeball, black pokeball (status ailment), crossed out pokeball (fainted) and pokeball slot (no mon)

        # LABEL: PokeballTileGraphics:
        # 	INCBIN "gfx/battle/balls.2bpp"

        # LABEL: PokeballTileGraphicsEnd

