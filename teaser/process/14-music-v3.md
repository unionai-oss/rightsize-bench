# Music v3: the bench cut gets its own track (2026-12-16)

Feedback: the bench cut's music should sound different from the Union Startup Program teaser
(youtube.com/watch?v=7DesS_EQC7E), which was built with this same darksynth generator. Measured
on the two tracks (librosa, `audio.py` v2): both 129 BPM by beat tracking, the same chroma profile
(F/E/F#/A on top, F major / D minor by key profile), and the same band balance (<60 Hz 62-63 %,
60-250 Hz 32 %). In practice they were the same track.

The 150 s cut now uses `compose_halftime` in `src/audio.py` (`STYLE = {"150": "halftime"}`). The
30 s and 60 s cuts keep `compose_darksynth`; their audio is byte-identical to before (md5 checked on
cut 30). The bar grid stays at 128 BPM because every shot is cut on bars. The bench cut is
`steady` (no kick-synced picture pulse), so the drum pattern could change freely. Only the audio
was re-synthesized: the MP4 was remuxed with `-c:v copy`, and the poster is unchanged.

| darksynth (startup teaser, 30/60 s cuts) | half-time night garage (bench cut) |
|---|---|
| A harmonic minor, Am(add9)-Fmaj7-Dm7-E7 (i-VI-iv-V) | E-flat minor, Ebm9-Abm(add9)-Bmaj7#11-Bbm7 (i-iv-VI-v, no leading tone) |
| Four-on-the-floor, clap on 2 and 4 | Half time: 2-step kick (16ths 0/7/10, +14 in odd drop bars), one snare on beat 3, rim ghosts |
| Straight ring-modulated metal hats | Swung (58 %) noise hats and shaker, tom fills every 4th bar |
| Hard saturated kick, heavy sidechain pump | Round 808-style kick, gentle duck |
| Rolling 16th reese bass (saws) | FM sub bass on a 3-3-2 rhythm (root, octave, fifth) |
| Supersaw pads | Triangle pads + FM electric-piano stabs (syncopated 16ths 2/7/10) |
| 16th pulse arp | FM mallets on dotted 8ths (3 over 4, drifting across bar lines) |
| Gritty saw lead riff (drops) | Vowel-formant "ah" lead (drops, alternate groove bars) |
| Dotted-8th ping-pong, 2.6 s verb | Quarter-triplet ping-pong, 3.4 s hall |
| Rain hiss/crackle, saw drone | Breathing mid-band air, sine organ drone |
| Lock-in chime on A3 + E4 | Chime on Eb4 + Bb4 (in key); risers start on Eb2 |

Measured after the change (bench cut vs startup teaser): beat tracking 86 vs 129 BPM (the half-time
feel), key profile D# minor vs F major / D minor, spectral centroid 1410 vs 1824 Hz, band balance
<60 Hz 46 % / 60-250 Hz 49 % (vs 62 % / 33 %). Loudness -13.9 LUFS, true peak -2.5 dBFS. The SFX
(keys, whooshes, impacts) are shared between the two tracks and unchanged.
