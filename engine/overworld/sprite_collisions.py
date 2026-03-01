class Z80_engine_overworld_sprite_collisions:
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
        # LABEL: _UpdateSprites:
        self.H = HIGH(wSpriteStateData1)
        self.H = (self.H + 1) & 0xFF
        self.A = SPRITESTATEDATA2_IMAGEBASEOFFSET
        # .spriteLoop

        self.L = self.A
        self.A = (self.A - SPRITESTATEDATA2_IMAGEBASEOFFSET) & 0xFF
        self.C = self.A
        # 	ldh [hCurrentSpriteOffset], a

        self.A = [hl]
        self.A = self.A & self.A
        # Jump to z, .skipSprite  #  tests SPRITESTATEDATA2_IMAGEBASEOFFSET
        # Stack operation: push hl
        # Stack operation: push de
        # Stack operation: push bc
        # self..updateCurrentSprite()
        # Stack operation: pop bc
        # Stack operation: pop de
        # Stack operation: pop hl
        # .skipSprite

        self.A = self.L
        # 	add $10             ; move to next sprite

        # Compare A with SPRITESTATEDATA2_IMAGEBASEOFFSET  #  test for overflow (back at beginning)
        # Jump to nz, .spriteLoop
        return
        # .updateCurrentSprite

        # Compare A with $1
        # Jump to nz, UpdateNonPlayerSprite
        # Jump to UpdatePlayerSprite
        # 

        # LABEL: UpdateNonPlayerSprite
        self.A = (self.A - 1) & 0xFF
        # 	swap a

        # 	ldh [hTilePlayerStandingOn], a  ; $10 * sprite#

        self.A = [wNPCMovementScriptSpriteOffset]  #  some sprite offset?
        self.B = self.A
        # 	ldh a, [hCurrentSpriteOffset]

        # Compare A with b
        # Jump to nz, .unequal
        # Jump to DoScriptedNPCMovement
        # .unequal

        # Jump to UpdateNPCSprite
        # 

        # ; This detects if the current sprite (whose offset is at hCurrentSpriteOffset)

        # ; is going to collide with another sprite by looping over the other sprites.

        # ; The current sprite's offset will be labelled with i (e.g. i#SPRITESTATEDATA1_PICTUREID).

        # ; The loop sprite's offset will labelled with j (e.g. j#SPRITESTATEDATA1_PICTUREID).

        # ;

        # ; Note that the Y coordinate of the sprite (in [k#SPRITESTATEDATA1_YPIXELS])

        # ; is one of the following 9 values when the sprite is aligned with the grid:

        # ; $fc, $0c, $1c, $2c, ..., $7c.

        # ; The reason that 4 is added below to the coordinate is to make it align with a

        # ; multiple of $10 to make comparisons easier.

        # LABEL: DetectCollisionBetweenSprites
        # 	nop

        # 

        self.H = HIGH(wSpriteStateData1)
        # 	ldh a, [hCurrentSpriteOffset]

        # 	add LOW(wSpriteStateData1)

        self.L = self.A
        # 

        self.A = [hl]  #  a = [i#SPRITESTATEDATA1_PICTUREID] (0 if slot is unused)
        self.A = self.A & self.A  #  is this sprite slot slot used?
        # 	ret z ; return if not used

        # 

        self.A = self.L
        # 	add 3

        self.L = self.A
        # 

        self.A = [hli]  #  a = [i#SPRITESTATEDATA1_YSTEPVECTOR] (-1, 0, or 1)
        # self.SetSpriteCollisionValues()
        # 

        self.A = [hli]  #  a = [i#SPRITESTATEDATA1_YPIXELS]
        # 	add 4 ; align with multiple of $10

        # 

        # ; The effect of the following 3 lines is to

        # ; add 7 to a if moving south or

        # ; subtract 7 from a if moving north.

        # 	add b

        self.A = self.A & $F0
        self.A = self.A | self.C
        # 

        # 	ldh [hCollidingSpriteTempYValue], a ; y adjusted for direction of movement

        # 

        self.A = [hli]  #  a = [i#SPRITESTATEDATA1_XSTEPVECTOR] (-1, 0, or 1)
        # self.SetSpriteCollisionValues()
        self.A = [hl]  #  a = [i#SPRITESTATEDATA1_XPIXELS]
        # 

        # ; The effect of the following 3 lines is to

        # ; add 7 to a if moving east or

        # ; subtract 7 from a if moving west.

        # 	add b

        self.A = self.A & $F0
        self.A = self.A | self.C
        # 

        # 	ldh [hCollidingSpriteTempXValue], a ; x adjusted for direction of movement

        # 

        self.A = self.L
        # 	add 7

        self.L = self.A
        # 

        self.A = 0
        # 	ld [hld], a ; zero [i#SPRITESTATEDATA1_0D] XXX what's this for?

        # 	ld [hld], a ; zero [i#SPRITESTATEDATA1_COLLISIONDATA]

        # 

        # 	ldh a, [hCollidingSpriteTempXValue]

        # 	ld [hld], a ; [i#SPRITESTATEDATA1_XADJUSTED]

        # 	ldh a, [hCollidingSpriteTempYValue]

        # 	ld [hl], a ; [i#SPRITESTATEDATA1_YADJUSTED]

        # 

        self.A = 0  #  zero the loop counter
        # 

        # .loop

        # 	ldh [hCollidingSpriteOffset], a

        # 	swap a

        self.E = self.A
        # 	ldh a, [hCurrentSpriteOffset]

        # Compare A with e  #  does the loop sprite match the current sprite?
        # Jump to z, .next  #  go to the next sprite if they match
        # 

        self.D = self.H
        self.A = [de]  #  a = [j#SPRITESTATEDATA1_PICTUREID] (0 if slot is unused)
        self.A = self.A & self.A  #  is this sprite slot slot used?
        # Jump to z, .next  #  go the next sprite if not used
        # 

        self.E = (self.E + 1) & 0xFF
        self.E = (self.E + 1) & 0xFF
        self.A = [de]  #  a = [j#SPRITESTATEDATA1_IMAGEINDEX] ($ff means the sprite is offscreen)
        self.A = (self.A + 1) & 0xFF
        # Jump to z, .next  #  go the next sprite if offscreen
        # 

        # 	ldh a, [hCurrentSpriteOffset]

        # 	add 10

        self.L = self.A
        # 

        self.E = (self.E + 1) & 0xFF
        self.A = [de]  #  a = [j#SPRITESTATEDATA1_YSTEPVECTOR]
        # self.SetSpriteCollisionValues()
        # 

        self.E = (self.E + 1) & 0xFF
        self.A = [de]  #  a = [j#SPRITESTATEDATA1_YPIXELS]
        # 	add 4 ; align with multiple of $10

        # 

        # ; The effect of the following 3 lines is to

        # ; add 7 to a if moving south or

        # ; subtract 7 from a if moving north.

        # 	add b

        self.A = self.A & $F0
        self.A = self.A | self.C
        # 

        self.A = (self.A - [HL]) & 0xFF  #  subtract [i#SPRITESTATEDATA1_YADJUSTED] from [j#SPRITESTATEDATA1_YADJUSTED]
        # 

        # ; calculate the absolute value of the difference to get the distance

        # Jump to nc, .noCarry1
        # 	cpl

        self.A = (self.A + 1) & 0xFF
        # .noCarry1

        # 	ldh [hCollidingSpriteTempYValue], a ; store the distance between the two sprites' adjusted Y values

        # 

        # ; Use the carry flag set by the above subtraction to determine which sprite's

        # ; Y coordinate is larger. This information is used later to set

        # ; [i#SPRITESTATEDATA1_COLLISIONDATA].

        # ; The following 5 lines set the lowest 2 bits of c, which are later shifted left by 2.

        # ; If sprite i's Y is larger, set lowest 2 bits of c to 10.

        # ; If sprite j's Y is larger or both are equal, set lowest 2 bits of c to 01.

        # Stack operation: push af
        # 	rl c

        # Stack operation: pop af
        # 	ccf

        # 	rl c

        # 

        # ; If sprite i's delta Y is 0, then b = 7, else b = 9.

        self.B = 7
        self.A = [hl]  #  a = [i#SPRITESTATEDATA1_YADJUSTED]
        self.A = self.A & $F
        # Jump to z, .next1
        self.B = 9
        # 

        # .next1

        # 	ldh a, [hCollidingSpriteTempYValue] ; a = distance between adjusted Y coordinates

        self.A = (self.A - self.B) & 0xFF
        # 	ldh [hCollidingSpriteAdjustedDistance], a

        self.A = self.B
        # 	ldh [hCollidingSpriteTempYValue], a ; store 7 or 9 depending on sprite i's delta Y

        # Jump to c, .checkXDistance
        # 

        # ; If sprite j's delta Y is 0, then b = 7, else b = 9.

        self.B = 7
        self.E = (self.E - 1) & 0xFF
        self.A = [de]  #  a = [j#SPRITESTATEDATA1_YSTEPVECTOR]
        self.E = (self.E + 1) & 0xFF
        self.A = self.A & self.A
        # Jump to z, .next2
        self.B = 9
        # 

        # .next2

        # 	ldh a, [hCollidingSpriteAdjustedDistance]

        self.A = (self.A - self.B) & 0xFF  #  adjust distance using sprite j's direction
        # Jump to z, .checkXDistance
        # Jump to nc, .next  #  go to next sprite if distance is still positive after both adjustments
        # 

        # .checkXDistance

        self.E = (self.E + 1) & 0xFF
        self.L = (self.L + 1) & 0xFF
        self.A = [de]  #  a = [j#SPRITESTATEDATA1_XSTEPVECTOR]
        # 

        # Stack operation: push bc
        # 

        # self.SetSpriteCollisionValues()
        self.E = (self.E + 1) & 0xFF
        self.A = [de]  #  a = [j#SPRITESTATEDATA1_XPIXELS]
        # 

        # ; The effect of the following 3 lines is to

        # ; add 7 to a if moving east or

        # ; subtract 7 from a if moving west.

        # 	add b

        self.A = self.A & $F0
        self.A = self.A | self.C
        # 

        # Stack operation: pop bc
        # 

        self.A = (self.A - [HL]) & 0xFF  #  subtract [i#SPRITESTATEDATA1_XADJUSTED] from [j#SPRITESTATEDATA1_XADJUSTED]
        # 

        # ; calculate the absolute value of the difference to get the distance

        # Jump to nc, .noCarry2
        # 	cpl

        self.A = (self.A + 1) & 0xFF
        # .noCarry2

        # 	ldh [hCollidingSpriteTempXValue], a ; store the distance between the two sprites' adjusted X values

        # 

        # ; Use the carry flag set by the above subtraction to determine which sprite's

        # ; X coordinate is larger. This information is used later to set

        # ; [i#SPRITESTATEDATA1_COLLISIONDATA].

        # ; The following 5 lines set the lowest 2 bits of c.

        # ; If sprite i's X is larger, set lowest 2 bits of c to 10.

        # ; If sprite j's X is larger or both are equal, set lowest 2 bits of c to 01.

        # Stack operation: push af
        # 	rl c

        # Stack operation: pop af
        # 	ccf

        # 	rl c

        # 

        # ; If sprite i's delta X is 0, then b = 7, else b = 9.

        self.B = 7
        self.A = [hl]  #  a = [i#SPRITESTATEDATA1_XADJUSTED]
        self.A = self.A & $F
        # Jump to z, .next3
        self.B = 9
        # 

        # .next3

        # 	ldh a, [hCollidingSpriteTempXValue] ; a = distance between adjusted X coordinates

        self.A = (self.A - self.B) & 0xFF
        # 	ldh [hCollidingSpriteAdjustedDistance], a

        self.A = self.B
        # 	ldh [hCollidingSpriteTempXValue], a ; store 7 or 9 depending on sprite i's delta X

        # Jump to c, .collision
        # 

        # ; If sprite j's delta X is 0, then b = 7, else b = 9.

        self.B = 7
        self.E = (self.E - 1) & 0xFF
        self.A = [de]  #  a = [j#SPRITESTATEDATA1_XSTEPVECTOR]
        self.E = (self.E + 1) & 0xFF
        self.A = self.A & self.A
        # Jump to z, .next4
        self.B = 9
        # 

        # .next4

        # 	ldh a, [hCollidingSpriteAdjustedDistance]

        self.A = (self.A - self.B) & 0xFF  #  adjust distance using sprite j's direction
        # Jump to z, .collision
        # Jump to nc, .next  #  go to next sprite if distance is still positive after both adjustments
        # 

        # .collision

        # 	ldh a, [hCollidingSpriteTempXValue] ; a = 7 or 9 depending on sprite i's delta X

        self.B = self.A
        # 	ldh a, [hCollidingSpriteTempYValue] ; a = 7 or 9 depending on sprite i's delta Y

        self.L = (self.L + 1) & 0xFF
        # 

        # ; If delta X isn't 0 and delta Y is 0, then b = %0011, else b = %1100.

        # ; (note that normally if delta X isn't 0, then delta Y must be 0 and vice versa)

        # Compare A with b
        # Jump to c, .next5
        self.B = %1100
        # Jump to .next6
        # .next5

        self.B = %0011
        # 

        # .next6

        self.A = self.C  #  c has 2 bits set (one of bits 0-1 is set for the X axis and one of bits 2-3 for the Y axis)
        self.A = self.A & self.B  #  we select either the bit in bits 0-1 or bits 2-3 based on the calculation immediately above
        self.A = self.A | [HL]  #  or with existing collision direction bits in [i#SPRITESTATEDATA1_COLLISIONDATA]
        # 	ld [hl], a ; store new value

        self.A = self.C  #  useless code because a is overwritten before being used again
        # 

        # ; set bit in [i#SPRITESTATEDATA1_0E] or [i#SPRITESTATEDATA1_0F]

        # ; to indicate which sprite the collision occurred with

        self.L = (self.L + 1) & 0xFF
        self.L = (self.L + 1) & 0xFF
        # 	ldh a, [hCollidingSpriteOffset]

        self.DE = SpriteCollisionBitTable
        # 	add a

        # 	add e

        self.E = self.A
        # Jump to nc, .noCarry3
        self.D = (self.D + 1) & 0xFF
        # .noCarry3

        self.A = [de]
        self.A = self.A | [HL]
        # 	ld [hli], a

        self.DE = (self.DE + 1) & 0xFF
        self.A = [de]
        self.A = self.A | [HL]
        # 	ld [hl], a

        # 

        # .next

        # 	ldh a, [hCollidingSpriteOffset]

        self.A = (self.A + 1) & 0xFF
        # Compare A with $10
        # Jump to nz, .loop
        return
        # 

        # ; takes delta X or delta Y in a

        # ; b = delta X/Y

        # ; c = 0 if delta X/Y is 0

        # ; c = 7 if delta X/Y is 1

        # ; c = 9 if delta X/Y is -1

        # LABEL: SetSpriteCollisionValues
        self.A = self.A & self.A
        self.B = 0
        self.C = 0
        # Jump to z, .done
        self.C = 9
        # Compare A with -1
        # Jump to z, .ok
        self.C = 7
        self.A = 0
        # .ok

        self.B = self.A
        # .done

        return
        # 

        # LABEL: SpriteCollisionBitTable
        # FOR n, $10

        # 	bigdw 1 << n

        # ENDR


