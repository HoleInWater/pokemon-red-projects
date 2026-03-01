// Converted from audio/music/unusedsong.asm
class audio_music_unusedsong {
    // Z80 Registers
    A: number = 0;
    B: number = 0;
    C: number = 0;
    D: number = 0;
    E: number = 0;
    H: number = 0;
    L: number = 0;
    F: number = 0;
    HL: number = 0;
    DE: number = 0;
    BC: number = 0;
    PC: number = 0;
    SP: number = 0xFFFF;
    memory: number[] = new Array(65536).fill(0);
    
    // Original Z80 code as reference
    /*
Music_UnusedSong_Ch1::
	tempo 144
	volume 7, 7
	vibrato 5, 1, 6
.mainloop:
	note_type 12, 1, 0
	octave 6
	note E_, 1
	rest 1
	octave 5
	note B_, 1
	rest 1
	octave 6
	note C#, 1
	rest 1
	octave 5
	note B_, 1
	octave 6
	note E_, 1
	rest 4
	note E_, 2
	rest 2
	note D#, 1
	rest 1
	octave 5
	note B_, 1
	rest 1
	octave 6
	note C#, 1
	rest 1
	octave 5
	note B_, 1
	octave 6
	note D#, 1
	rest 8
	note C#, 1
	rest 1
	note D#, 1
	rest 1
	note C#, 1
	octave 5
	note B_, 1
	rest 2
	octave 6
	note C#, 1
	rest 1
	note D#, 1
	rest 1
	note C#, 1
	octave 5
	note B_, 1
	rest 2
	octave 6
	note D#, 4
	note C#, 4
	note D#, 1
	note E_, 1
	rest 1
	note F#, 1
	rest 1
	octave 5
	note B_, 2
	rest 1
	octave 6
	note E_, 1
	rest 1
	octave 5
	note B_, 1
	rest 1
	octave 6
	note C#, 1
	rest 1
	octave 5
	note B_, 1
	octave 6
	note E_, 1
	rest 8
	note D#, 1
	rest 1
	octave 5
	note B_, 1
	rest 1
	octave 6
	note C#, 1
	rest 1
	octave 5
	note B_, 1
	octave 6
	note D#, 1
	rest 4
	octave 5
	note B_, 2
	rest 2
	octave 6
	note C#, 1
	rest 1
	note D#, 1
	rest 1
	note C#, 1
	octave 5
	note B_, 1
	rest 2
	octave 6
	note C#, 1
	rest 1
	note D#, 1
	rest 1
	note E_, 1
	note F#, 1
	rest 2
	note F#, 4
	note E_, 4
	note F#, 1
	note G#, 1
	rest 1
	note F#, 1
	rest 1
	note D#, 2
	rest 3
	octave 5
	note A_, 2
	rest 2
	note B_, 2
	rest 2
	octave 6
	note C#, 2
	rest 2
	note E_, 2
	note F#, 8
	rest 2
	note E_, 2
	note D#, 2
	note C#, 2
	rest 2
	octave 5
	note G#, 2
	rest 2
	note A_, 2
	rest 2
	note B_, 2
	rest 2
	octave 6
	note D#, 2
	note E_, 8
	rest 2
	note D#, 2
	note C#, 2
	note D#, 2
	octave 5
	note A_, 2
	note G#, 2
	note A_, 2
	note A#, 1
	note B_, 1
	rest 4
	note F#, 2
	rest 2
	note B_, 2
	note A#, 2
	note B_, 2
	octave 6
	note C_, 1
	note C#, 1
	rest 8
	octave 5
	note F#, 2
	note F_, 2
	note F#, 2
	note G#, 2
	note A_, 2
	octave 6
	note E_, 2
	note D#, 2
	note C#, 2
	octave 5
	note B_, 2
	rest 6
	note B_, 2
	rest 6
	sound_loop 0, .mainloop

	sound_ret ; unused

Music_UnusedSong_Ch2::
	tempo 144
	volume 7, 7
	toggle_perfect_pitch
	vibrato 6, 1, 5
.mainloop:
	note_type 12, 1, 0
	octave 6
	note E_, 1
	rest 1
	note G#, 1
	rest 1
	note F#, 1
	rest 1
	note A_, 1
	note G#, 1
	rest 8
	note D#, 1
	rest 1
	note F#, 1
	rest 1
	note E_, 1
	rest 1
	note G#, 1
	note F#, 1
	rest 4
	octave 5
	note B_, 2
	rest 2
	octave 6
	note C#, 1
	rest 1
	note D#, 1
	rest 1
	note E_, 1
	note F#, 1
	rest 2
	note C#, 1
	rest 1
	note D#, 1
	rest 1
	note E_, 1
	note F#, 1
	rest 2
	note F#, 4
	note E_, 4
	note F#, 1
	note G#, 1
	rest 1
	note F#, 1
	rest 1
	note D#, 2
	rest 1
	note E_, 1
	rest 1
	note G#, 1
	rest 1
	note F#, 1
	rest 1
	note A_, 1
	note G#, 1
	rest 4
	note E_, 2
	rest 2
	note D#, 1
	rest 1
	note F#, 1
	rest 1
	note E_, 1
	rest 1
	note G#, 1
	note F#, 1
	rest 8
	note C#, 1
	rest 1
	note D#, 1
	rest 1
	note E_, 1
	note F#, 1
	rest 2
	note C#, 1
	rest 1
	note D#, 1
	rest 1
	note E_, 1
	note F#, 1
	rest 2
	note F#, 4
	note E_, 4
	note F#, 1
	note G#, 1
	rest 1
	note B_, 1
	rest 1
	note F#, 2
	rest 1
	note C#, 2
	rest 2
	note D#, 2
	rest 2
	note E_, 2
	rest 2
	note G#, 2
	rest 2
	note D#, 8
	rest 2
	note E_, 2
	note D#, 2
	note C#, 2
	octave 5
	note B_, 2
	rest 2
	octave 6
	note C#, 2
	rest 2
	note D#, 2
	rest 2
	note F#, 2
	rest 2
	note C#, 8
	rest 2
	note D#, 2
	note C#, 2
	octave 5
	note B_, 2
	note A_, 2
	note G#, 2
	note A_, 2
	note G#, 1
	note F#, 1
	rest 8
	note B_, 2
	note A#, 2
	note B_, 2
	note A_, 1
	note G#, 1
	rest 4
	note G#, 2
	rest 2
	note F#, 2
	note F_, 2
	note F#, 2
	note G#, 2
	note A_, 2
	note E_, 2
	note C#, 2
	note E_, 2
	note F#, 2
	rest 6
	note D#, 2
	rest 6
	sound_loop 0, .mainloop

	sound_ret ; unused

    */
    
    run() {
        // TODO: Implement game logic based on Z80 code above
        console.log("Running audio_music_unusedsong");
    }
}
