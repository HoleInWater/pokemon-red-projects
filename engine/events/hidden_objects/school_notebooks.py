class Z80_engine_events_hidden_objects_school_notebooks:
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
        # LABEL: PrintNotebookText
        # self.EnableAutoTextBoxDrawing()
        self.A = 0x1
        # 	ld [wDoNotWaitForButtonPressAfterDisplayingText], a

        self.A = [wHiddenObjectFunctionArgument]
        # Jump to PrintPredefTextID
        # 

        # LABEL: TMNotebook:
        # 	text_far TMNotebookText

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: ViridianSchoolNotebook:
        # 	text_asm

        self.HL = ViridianSchoolNotebookText1
        # self.PrintText()
        # self.TurnPageSchoolNotebook()
        # Jump to nz, .doneReading
        self.HL = ViridianSchoolNotebookText2
        # self.PrintText()
        # self.TurnPageSchoolNotebook()
        # Jump to nz, .doneReading
        self.HL = ViridianSchoolNotebookText3
        # self.PrintText()
        # self.TurnPageSchoolNotebook()
        # Jump to nz, .doneReading
        self.HL = ViridianSchoolNotebookText4
        # self.PrintText()
        self.HL = ViridianSchoolNotebookText5
        # self.PrintText()
        # .doneReading

        # Jump to TextScriptEnd
        # 

        # LABEL: TurnPageSchoolNotebook
        self.HL = TurnPageText
        # self.PrintText()
        # self.YesNoChoice()
        self.A = [wCurrentMenuItem]
        self.A = self.A & self.A
        return
        # 

        # LABEL: TurnPageText
        # 	text_far _TurnPageText

        # 	text_end

        # 

        # LABEL: ViridianSchoolNotebookText5
        # 	text_far _ViridianSchoolNotebookText5

        # 	text_waitbutton

        # 	text_end

        # 

        # LABEL: ViridianSchoolNotebookText1
        # 	text_far _ViridianSchoolNotebookText1

        # 	text_end

        # 

        # LABEL: ViridianSchoolNotebookText2
        # 	text_far _ViridianSchoolNotebookText2

        # 	text_end

        # 

        # LABEL: ViridianSchoolNotebookText3
        # 	text_far _ViridianSchoolNotebookText3

        # 	text_end

        # 

        # LABEL: ViridianSchoolNotebookText4
        # 	text_far _ViridianSchoolNotebookText4

        # 	text_end


