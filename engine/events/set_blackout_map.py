class Z80_engine_events_set_blackout_map:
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
        # LABEL: SetLastBlackoutMap
        # ; Set the map to return to when

        # ; blacking out or using Teleport or Dig.

        # ; Safari rest houses don't count.

        # 

        # Stack operation: push hl
        self.HL = SafariZoneRestHouses
        self.A = [wCurMap]
        self.B = self.A
        # .loop

        self.A = [hli]
        # Compare A with -1
        # Jump to z, .notresthouse
        # Compare A with b
        # Jump to nz, .loop
        # Jump to .done
        # 

        # .notresthouse

        self.A = [wLastMap]
        # 	ld [wLastBlackoutMap], a

        # .done

        # Stack operation: pop hl
        return
        # 

        # INCLUDE "data/maps/rest_house_maps.asm"


