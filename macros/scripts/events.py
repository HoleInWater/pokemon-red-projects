class Z80_macros_scripts_events:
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
        # ;\1 = event index

        # ;\2 = return result in carry instead of zero flag

        # MACRO CheckEvent

        # 	DEF event_byte = ((\1) / 8)

        self.A = [wEventFlags + event_byte]
        # 

        # 	IF _NARG > 1

        # 		IF ((\1) % 8) == 7

        # 			add a

        # 		ELSE

        # 			REPT ((\1) % 8) + 1

        # 				rrca

        # 			ENDR

        # 		ENDC

        # 	ELSE

        # 		bit (\1) % 8, a

        # 	ENDC

        # ENDM

        # 

        # 

        # ;\1 = event index

        # MACRO CheckEventReuseA

        # 	IF event_byte != ((\1) / 8)

        # 		DEF event_byte = ((\1) / 8)

        self.A = [wEventFlags + event_byte]
        # 	ENDC

        # 

        # 	bit (\1) % 8, a

        # ENDM

        # 

        # 

        # ;\1 = event index

        # ;\2 = event index of the last event used before the branch

        # MACRO CheckEventAfterBranchReuseA

        # 	DEF event_byte = ((\2) / 8)

        # 	IF event_byte != ((\1) / 8)

        # 		DEF event_byte = ((\1) / 8)

        self.A = [wEventFlags + event_byte]
        # 	ENDC

        # 

        # 	bit (\1) % 8, a

        # ENDM

        # 

        # 

        # ;\1 = reg

        # ;\2 = event index

        # ;\3 = event index this event is relative to (optional, this is needed when there is a fixed flag address)

        # MACRO EventFlagBit

        # 	IF _NARG > 2

        # 		ld \1, ((\3) % 8) + ((\2) - (\3))

        # 	ELSE

        # 		ld \1, (\2) % 8

        # 	ENDC

        # ENDM

        # 

        # 

        # ;\1 = reg

        # ;\2 = event index

        # MACRO EventFlagAddress

        # 	DEF event_byte = ((\2) / 8)

        # 	ld \1, wEventFlags + event_byte

        # ENDM

        # 

        # 

        # ;\1 = event index

        # MACRO CheckEventHL

        # 	DEF event_byte = ((\1) / 8)

        self.HL = wEventFlags + event_byte
        # 	bit (\1) % 8, [hl]

        # ENDM

        # 

        # 

        # ;\1 = event index

        # MACRO CheckEventReuseHL

        # 	IF event_byte != ((\1) / 8)

        # 		DEF event_byte = ((\1) / 8)

        self.HL = wEventFlags + event_byte
        # 	ENDC

        # 

        # 	bit (\1) % 8, [hl]

        # ENDM

        # 

        # 

        # ; dangerous, only use when HL is guaranteed to be the desired value

        # ;\1 = event index

        # MACRO CheckEventForceReuseHL

        # 	DEF event_byte = ((\1) / 8)

        # 	bit (\1) % 8, [hl]

        # ENDM

        # 

        # 

        # ;\1 = event index

        # ;\2 = event index of the last event used before the branch

        # MACRO CheckEventAfterBranchReuseHL

        # 	DEF event_byte = ((\2) / 8)

        # 	IF event_byte != ((\1) / 8)

        # 		DEF event_byte = ((\1) / 8)

        self.HL = wEventFlags + event_byte
        # 	ENDC

        # 

        # 	bit (\1) % 8, [hl]

        # ENDM

        # 

        # 

        # ;\1 = event index

        # MACRO CheckAndSetEvent

        # 	DEF event_byte = ((\1) / 8)

        self.HL = wEventFlags + event_byte
        # 	bit (\1) % 8, [hl]

        # 	set (\1) % 8, [hl]

        # ENDM

        # 

        # 

        # ;\1 = event index

        # MACRO CheckAndResetEvent

        # 	DEF event_byte = ((\1) / 8)

        self.HL = wEventFlags + event_byte
        # 	bit (\1) % 8, [hl]

        # 	res (\1) % 8, [hl]

        # ENDM

        # 

        # 

        # ;\1 = event index

        # MACRO CheckAndSetEventA

        self.A = [wEventFlags + ((\1) / 8)]
        # 	bit (\1) % 8, a

        # 	set (\1) % 8, a

        # 	ld [wEventFlags + ((\1) / 8)], a

        # ENDM

        # 

        # 

        # ;\1 = event index

        # MACRO CheckAndResetEventA

        self.A = [wEventFlags + ((\1) / 8)]
        # 	bit (\1) % 8, a

        # 	res (\1) % 8, a

        # 	ld [wEventFlags + ((\1) / 8)], a

        # ENDM

        # 

        # 

        # ;\1 = event index

        # MACRO SetEvent

        # 	DEF event_byte = ((\1) / 8)

        self.HL = wEventFlags + event_byte
        # 	set (\1) % 8, [hl]

        # ENDM

        # 

        # 

        # ;\1 = event index

        # MACRO SetEventReuseHL

        # 	IF event_byte != ((\1) / 8)

        # 		DEF event_byte = ((\1) / 8)

        self.HL = wEventFlags + event_byte
        # 	ENDC

        # 

        # 	set (\1) % 8, [hl]

        # ENDM

        # 

        # 

        # ;\1 = event index

        # ;\2 = event index of the last event used before the branch

        # MACRO SetEventAfterBranchReuseHL

        # 	DEF event_byte = ((\2) / 8)

        # 	IF event_byte != ((\1) / 8)

        # 		DEF event_byte = ((\1) / 8)

        self.HL = wEventFlags + event_byte
        # 	ENDC

        # 

        # 	set (\1) % 8, [hl]

        # ENDM

        # 

        # 

        # ; dangerous, only use when HL is guaranteed to be the desired value

        # ;\1 = event index

        # MACRO SetEventForceReuseHL

        # 	DEF event_byte = ((\1) / 8)

        # 	set (\1) % 8, [hl]

        # ENDM

        # 

        # 

        # ;\1 = event index

        # ;\2 = event index

        # ;\3, \4, ... = additional (optional) event indices

        # MACRO SetEvents

        # 	SetEvent \1

        # 	REPT _NARG - 1

        # 		SetEventReuseHL \2

        # 		SHIFT

        # 	ENDR

        # ENDM

        # 

        # 

        # ;\1 = event index

        # MACRO ResetEvent

        # 	DEF event_byte = ((\1) / 8)

        self.HL = wEventFlags + event_byte
        # 	res (\1) % 8, [hl]

        # ENDM

        # 

        # 

        # ;\1 = event index

        # MACRO ResetEventReuseHL

        # 	IF event_byte != ((\1) / 8)

        # 		DEF event_byte = ((\1) / 8)

        self.HL = wEventFlags + event_byte
        # 	ENDC

        # 

        # 	res (\1) % 8, [hl]

        # ENDM

        # 

        # 

        # ;\1 = event index

        # ;\2 = event index of the last event used before the branch

        # MACRO ResetEventAfterBranchReuseHL

        # 	DEF event_byte = ((\2) / 8)

        # 	IF event_byte != ((\1) / 8)

        # 		DEF event_byte = ((\1) / 8)

        self.HL = wEventFlags + event_byte
        # 	ENDC

        # 

        # 	res (\1) % 8, [hl]

        # ENDM

        # 

        # 

        # ; dangerous, only use when HL is guaranteed to be the desired value

        # ;\1 = event index

        # MACRO ResetEventForceReuseHL

        # 	DEF event_byte = ((\1) / 8)

        # 	res (\1) % 8, [hl]

        # ENDM

        # 

        # 

        # ;\1 = event index

        # ;\2 = event index

        # ;\3 = event index (optional)

        # MACRO ResetEvents

        # 	ResetEvent \1

        # 	REPT _NARG - 1

        # 		ResetEventReuseHL \2

        # 		SHIFT

        # 	ENDR

        # ENDM

        # 

        # 

        # ;\1 = start

        # ;\2 = end

        # MACRO SetEventRange

        # 	DEF event_start_byte = ((\1) / 8)

        # 	DEF event_end_byte = ((\2) / 8)

        # 

        # 	IF event_end_byte < event_start_byte

        # 		FAIL "Incorrect argument order in SetEventRange."

        # 	ENDC

        # 

        # 	IF event_start_byte == event_end_byte

        self.A = [wEventFlags + event_start_byte]
        self.A = self.A | (1 << (((\2) % 8) + 1)) - (1 << ((\1) % 8))
        # 		ld [wEventFlags + event_start_byte], a

        # 	ELSE

        # 		DEF event_fill_start = event_start_byte + 1

        # 		DEF event_fill_count = event_end_byte - event_start_byte - 1

        # 

        # 		IF ((\1) % 8) == 0

        # 			DEF event_fill_start -= 1

        # 			DEF event_fill_count += 1

        # 		ELSE

        self.A = [wEventFlags + event_start_byte]
        self.A = self.A | $FF - ((1 << ((\1) % 8)) - 1)
        # 			ld [wEventFlags + event_start_byte], a

        # 		ENDC

        # 

        # 		IF ((\2) % 8) == 7

        # 			DEF event_fill_count += 1

        # 		ENDC

        # 

        # 		IF event_fill_count == 1

        self.HL = wEventFlags + event_fill_start
        # 			ld [hl], $ff

        # 		ENDC

        # 

        # 		IF event_fill_count > 1

        self.A = 0xff
        self.HL = wEventFlags + event_fill_start
        # 

        # 			REPT event_fill_count - 1

        # 				ld [hli], a

        # 			ENDR

        # 

        # 			ld [hl], a

        # 		ENDC

        # 

        # 		IF ((\2) % 8) == 0

        self.HL = wEventFlags + event_end_byte
        # 			set 0, [hl]

        # 		ELSE

        # 			IF ((\2) % 8) != 7

        self.A = [wEventFlags + event_end_byte]
        self.A = self.A | (1 << (((\2) % 8) + 1)) - 1
        # 				ld [wEventFlags + event_end_byte], a

        # 			ENDC

        # 		ENDC

        # 	ENDC

        # ENDM

        # 

        # 

        # ;\1 = start

        # ;\2 = end

        # ;\3 = assume a is 0 if present

        # MACRO ResetEventRange

        # 	DEF event_start_byte = ((\1) / 8)

        # 	DEF event_end_byte = ((\2) / 8)

        # 

        # 	IF event_end_byte < event_start_byte

        # 		FAIL "Incorrect argument order in ResetEventRange."

        # 	ENDC

        # 

        # 	IF event_start_byte == event_end_byte

        self.A = [wEventFlags + event_start_byte]
        self.A = self.A & ~((1 << (((\2) % 8) + 1)) - (1 << ((\1) % 8))) & $FF
        # 		ld [wEventFlags + event_start_byte], a

        # 	ELSE

        # 		DEF event_fill_start = event_start_byte + 1

        # 		DEF event_fill_count = event_end_byte - event_start_byte - 1

        # 

        # 		IF ((\1) % 8) == 0

        # 			DEF event_fill_start -= 1

        # 			DEF event_fill_count += 1

        # 		ELSE

        self.A = [wEventFlags + event_start_byte]
        self.A = self.A & ~($FF - ((1 << ((\1) % 8)) - 1)) & $FF
        # 			ld [wEventFlags + event_start_byte], a

        # 		ENDC

        # 

        # 		IF ((\2) % 8) == 7

        # 			DEF event_fill_count += 1

        # 		ENDC

        # 

        # 		IF event_fill_count == 1

        self.HL = wEventFlags + event_fill_start
        # 			ld [hl], 0

        # 		ENDC

        # 

        # 		IF event_fill_count > 1

        self.HL = wEventFlags + event_fill_start
        # 

        # 			; force xor a if we just to wrote to it above

        # 			IF (_NARG < 3) || (((\1) % 8) != 0)

        self.A = 0
        # 			ENDC

        # 

        # 			REPT event_fill_count - 1

        # 				ld [hli], a

        # 			ENDR

        # 

        # 			ld [hl], a

        # 		ENDC

        # 

        # 		IF ((\2) % 8) == 0

        self.HL = wEventFlags + event_end_byte
        # 			res 0, [hl]

        # 		ELSE

        # 			IF ((\2) % 8) != 7

        self.A = [wEventFlags + event_end_byte]
        self.A = self.A & ~((1 << (((\2) % 8) + 1)) - 1) & $FF
        # 				ld [wEventFlags + event_end_byte], a

        # 			ENDC

        # 		ENDC

        # 	ENDC

        # ENDM

        # 

        # 

        # ; returns whether both events are set in Z flag

        # ; This is counter-intuitive because the other event checks set the Z flag when

        # ; the event is not set, but this sets the Z flag when the event is set.

        # ;\1 = event index 1

        # ;\2 = event index 2

        # ;\3 = try to reuse a (optional)

        # MACRO CheckBothEventsSet

        # 	IF ((\1) / 8) == ((\2) / 8)

        # 		IF (_NARG < 3) || (((\1) / 8) != event_byte)

        # 			DEF event_byte = ((\1) / 8)

        self.A = [wEventFlags + ((\1) / 8)]
        # 		ENDC

        self.A = self.A & (1 << ((\1) % 8)) | (1 << ((\2) % 8))
        # Compare A with (1 << ((\1) % 8)) | (1 << ((\2) % 8))
        # 	ELSE

        # 		; This case doesn't happen in the original ROM.

        # 		IF ((\1) % 8) == ((\2) % 8)

        # Stack operation: push hl
        self.A = [wEventFlags + ((\1) / 8)]
        self.HL = wEventFlags + ((\2) / 8)
        self.A = self.A & [HL]
        # 			cpl

        # 			bit ((\1) % 8), a

        # Stack operation: pop hl
        # 		ELSE

        # Stack operation: push bc
        self.A = [wEventFlags + ((\1) / 8)]
        self.A = self.A & (1 << ((\1) % 8))
        self.B = self.A
        self.A = [wEventFlags + ((\2) / 8)]
        self.A = self.A & (1 << ((\2) % 8))
        self.A = self.A | self.B
        # Compare A with (1 << ((\1) % 8)) | (1 << ((\2) % 8))
        # Stack operation: pop bc
        # 		ENDC

        # 	ENDC

        # ENDM

        # 

        # 

        # ; returns the complement of whether either event is set in Z flag

        # ;\1 = event index 1

        # ;\2 = event index 2

        # ;\3 = try to reuse a (optional)

        # MACRO CheckEitherEventSet

        # 	IF ((\1) / 8) == ((\2) / 8)

        # 		IF (_NARG < 3) || (((\1) / 8) != event_byte)

        # 			DEF event_byte = ((\1) / 8)

        self.A = [wEventFlags + ((\1) / 8)]
        # 		ENDC

        self.A = self.A & (1 << ((\1) % 8)) | (1 << ((\2) % 8))
        # 	ELSE

        # 		; This case doesn't happen in the original ROM.

        # 		IF ((\1) % 8) == ((\2) % 8)

        # Stack operation: push hl
        self.A = [wEventFlags + ((\1) / 8)]
        self.HL = wEventFlags + ((\2) / 8)
        self.A = self.A | [HL]
        # 			bit ((\1) % 8), a

        # Stack operation: pop hl
        # 		ELSE

        # Stack operation: push bc
        self.A = [wEventFlags + ((\1) / 8)]
        self.A = self.A & (1 << ((\1) % 8))
        self.B = self.A
        self.A = [wEventFlags + ((\2) / 8)]
        self.A = self.A & (1 << ((\2) % 8))
        self.A = self.A | self.B
        # Stack operation: pop bc
        # 		ENDC

        # 	ENDC

        # ENDM

        # 

        # 

        # ; for handling fixed event bits when events are inserted/removed

        # ;\1 = event index

        # ;\2 = fixed flag bit

        # MACRO AdjustEventBit

        # 	IF ((\1) % 8) != (\2)

        # 		add ((\1) % 8) - (\2)

        # 	ENDC

        # ENDM


