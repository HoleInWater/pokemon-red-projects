class Z80_engine_events_hidden_objects_bench_guys:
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
        # LABEL: PrintBenchGuyText
        # self.EnableAutoTextBoxDrawing()
        self.HL = BenchGuyTextPointers
        self.A = [wCurMap]
        self.B = self.A
        # .loop

        self.A = [hli]
        # Compare A with -1
        # 	ret z

        # Compare A with b
        # Jump to z, .match
        self.HL = (self.HL + 1) & 0xFF
        self.HL = (self.HL + 1) & 0xFF
        # Jump to .loop
        # .match

        self.A = [hli]
        self.B = self.A
        self.A = [wSpritePlayerStateData1FacingDirection]
        # Compare A with b
        # 

        # 	; bug: an 'inc hl' instruction is needed before looping back. When trying to

        # 	; talk to a bench guy from above, this Sprite Facing test will fail, and the

        # 	; next loop iteration will be misaligned within BenchGuyTextPointers table.

        # 	; As a result, the routine will miss the terminator byte, and continue to

        # 	; process data beyond the table boundary.

        # 	; It seems that it will only return after starting to read data from VRAM

        # 	; (According to Pan Docs, during PPU mode 3, reads return garbage value,

        # 	; usually $FF).

        # Jump to nz, .loop  #  player isn't facing the bench guy
        self.A = [hl]
        # Jump to PrintPredefTextID
        # 

        # INCLUDE "data/events/bench_guys.asm"

        # 

        # LABEL: ViridianCityPokecenterBenchGuyText:
        # 	text_far _ViridianCityPokecenterGuyText

        # 	text_end

        # 

        # LABEL: PewterCityPokecenterBenchGuyText:
        # 	text_far _PewterCityPokecenterGuyText

        # 	text_end

        # 

        # LABEL: CeruleanCityPokecenterBenchGuyText:
        # 	text_far _CeruleanPokecenterGuyText

        # 	text_end

        # 

        # LABEL: LavenderCityPokecenterBenchGuyText:
        # 	text_far _LavenderPokecenterGuyText

        # 	text_end

        # 

        # LABEL: MtMoonPokecenterBenchGuyText:
        # 	text_far _MtMoonPokecenterBenchGuyText

        # 	text_end

        # 

        # LABEL: RockTunnelPokecenterBenchGuyText:
        # 	text_far _RockTunnelPokecenterGuyText

        # 	text_end

        # 

        # LABEL: UnusedBenchGuyText1:
        # 	text_far _UnusedBenchGuyText1

        # 	text_end

        # 

        # LABEL: UnusedBenchGuyText2:
        # 	text_far _UnusedBenchGuyText2

        # 	text_end

        # 

        # LABEL: UnusedBenchGuyText3:
        # 	text_far _UnusedBenchGuyText3

        # 	text_end

        # 

        # LABEL: VermilionCityPokecenterBenchGuyText:
        # 	text_far _VermilionPokecenterGuyText

        # 	text_end

        # 

        # LABEL: CeladonCityPokecenterBenchGuyText:
        # 	text_far _CeladonCityPokecenterGuyText

        # 	text_end

        # 

        # LABEL: FuchsiaCityPokecenterBenchGuyText:
        # 	text_far _FuchsiaCityPokecenterGuyText

        # 	text_end

        # 

        # LABEL: CinnabarIslandPokecenterBenchGuyText:
        # 	text_far _CinnabarPokecenterGuyText

        # 	text_end

        # 

        # LABEL: SaffronCityPokecenterBenchGuyText:
        # 	text_asm

        # 	CheckEvent EVENT_BEAT_SILPH_CO_GIOVANNI

        self.HL = SaffronCityPokecenterBenchGuyText2
        # Jump to nz, .printText
        self.HL = SaffronCityPokecenterBenchGuyText1
        # .printText

        # self.PrintText()
        # Jump to TextScriptEnd
        # 

        # LABEL: SaffronCityPokecenterBenchGuyText1
        # 	text_far _SaffronCityPokecenterGuyText1

        # 	text_end

        # 

        # LABEL: SaffronCityPokecenterBenchGuyText2
        # 	text_far _SaffronCityPokecenterGuyText2

        # 	text_end

        # 

        # LABEL: CeladonCityHotelText:
        # 	text_far _CeladonCityHotelText

        # 	text_end


