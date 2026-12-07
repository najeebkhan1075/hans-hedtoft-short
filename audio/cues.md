# SS Hans Hedtoft - soundtrack cue sheet

All sound is original: synthesized in numpy/scipy by `sfx_gen.py` / `instruments.py`, placed by `sfx.py` / `music.py`, mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch).

## Files
| file | content |
|---|---|
| `mix.wav` | final mix, 48 kHz, stereo, 24-bit, 3,008,806 samples = 62.683 s |
| `stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain (they sum to the mix before the master limiter) |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.0 LUFS**, true peak **-1.2 dBTP**, LRA 2.1 LU, max momentary -9.4 LUFS, max short-term -11.4 LUFS
- Stems: voice -13.7 LUFS, music -24.2 LUFS, sfx -31.8 LUFS (voice gain +6.54 dB, same gain on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.2 dBTP): max gain reduction 4.74 dB, active (>0.1 dB) on 17.32 % of samples, >0.5 dB on 8.67 %

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.2 LUFS
  Loudness range:
    LRA:         2.1 LU
    Threshold: -34.2 LUFS
    LRA low:   -15.1 LUFS
    LRA high:  -13.0 LUFS
  True peak:
    Peak:       -1.2 dBFS
```

## Voice on top: per-section loudness (LUFS, integrated per stem, at mix gain)
bed = music + sfx. margin = voice - bed (integrated over the section). speech median / p10 = median and 10th percentile of the 400 ms momentary margin (voice - bed) over windows centred on spoken words.

| section (shots) | time s | voice | music | sfx | bed | margin LU | speech median LU | speech p10 LU |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-4.71 | -11.6 | -21.1 | -42.9 | -21.1 | 9.5 | 9.9 | 6.6 |
| setting | 4.71-14.98 | -13.2 | -23.7 | -31.0 | -23.8 | 10.7 | 9.6 | 3.9 |
| action | 14.98-28.23 | -13.7 | -24.0 | -39.0 | -24.8 | 11.1 | 22.0 | 7.2 |
| burst (dropout) | 28.23-36.66 | -14.4 | -24.7 | -28.2 | -23.0 | 8.6 | 7.6 | 1.8 |
| return | 36.66-42.08 | -13.3 | -25.3 | -34.9 | -24.9 | 11.6 | 10.1 | 5.7 |
| bowl | 42.08-47.77 | -14.4 | -25.9 | -29.0 | -25.0 | 10.6 | 10.6 | 3.6 |
| consequence | 47.77-53.35 | -13.5 | -24.1 | -36.1 | -23.8 | 10.2 | 11.1 | 4.9 |
| callback | 53.35-62.68 | -14.8 | -26.2 | -39.9 | -26.2 | 11.4 | 13.0 | 8.3 |

## Music map (original march, Bb major, 120 bpm: quarter note = footfall)
Music target per section, LU under the voice (after a -3 dB speech duck keyed from words.json): hook -9.5, setting -10.5, action -10.0, return -12.0, bowl -11.5, consequence -10.5, callback -11.0. Applied section gains (dB): hook -10.5, setting -8.7, action -7.4, return -9.8, bowl -10.5, consequence -7.5, callback -10.8, dropout -7.4.

Rides (music only, dB): 4.60-5.10 s -3.0, 15.80-16.30 s -4.0, 56.80-57.30 s -3.0 - so quiet sentence-final words stay on top and the band blooms in the gaps after them.

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | hook: theme A1-A2 tutti, 7 whistlers, tuba/after-beats/snare; snare fill 3.0-3.95 under 'killed eight people.' |
| 6.90 | 207 | setting: theme A1-A2 light (glock + fife, tuba on 1/3, horns on 2/4, light snare) |
| 8.40 | 252 | full band: theme A3-A4 (cymbal) under the great vat holding thousands of barrels of porter |
| 16.00 | 480 | action: soft oompah as Crick watches the hoop, snare roll crescendo into the dead stop |
| 18.10 | 543 | DEAD STOP on the burst - music silent through the burst, the wave and the deadpan |
| 42.35 | 1270 | warm return: pad Bb - Eb/Bb - Bb - F7, soft low brass, vibes on 'Luckily, the brewery survived...' |
| 54.50 | 1635 | balloon: music-box theme A1 over the balloon analogy |
| 57.00 | 1710 | consequence: march returns soft, 6 whistlers, theme A1-A2 |
| 63.40 | 1902 | callback: relaxed swung version, laid-back vibes melody, walking pizzicato bass, brushes |
| 67.20 | 2016 | final Bb chord on 'drowned in beer', rings out, faded to silence at 67.60 |

## SFX events
Level convention: every EVENT has a naive level (LU vs the voice stem, as the event's max momentary loudness); applied = naive - 6 dB (standard mix rule) + distance/intensity offsets. BEDS are integrated loudness, not reduced. 'mix LUFS' = the event's max momentary loudness in the final mix (voice stem = -13.7 LUFS integrated).

| # | time s | frame | cue | what | naive LU | applied LU | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.0 | amb_farm (bed, integrated) | cold Arctic air: wind, sea, distant gulls (hook-setting) | -29 | -29.0 | -42.7 | +0.00 |
| 2 | 4.705 | 141.2 | family_murmur | passengers murmur on deck | -10 | -16.0 | -29.8 | +0.00 |
| 3 | 20.735 | 622.0 | warning_clank | archives crates aboard: hull clank | -7 | -13.0 | -26.7 | +0.00 |
| 4 | 28.229 | 846.9 | amb_blast (bed, integrated) | storm wind and sea rumble bed (strike-search) | -18 | -18.0 | -31.7 | +0.00 |
| 5 | 28.229 | 846.9 | impact_boom | iceberg impact boom, then quiet | -12 | -18.0 | -31.7 | +0.00 |
| 6 | 28.229 | 846.9 | release_clank | iceberg strike crash | -10 | -16.0 | -29.7 | +0.00 |
| 7 | 31.224 | 936.7 | exploded_hit | rescue search: wave and hull groan | -6 | -12.0 | -25.7 | +0.00 |
| 8 | 31.224 | 936.7 | fall_whistle | rescue ships in heavy seas whoosh | -6 | -12.0 | -25.7 | +0.00 |
| 9 | 32.724 | 981.7 | house_wreck | heavy sea against the hull | -5 | -11.0 | -24.7 | +0.00 |
| 10 | 36.422 | 1092.7 | doors_smash | hushed sea, memorial quiet | -5 | -11.0 | -24.7 | +0.00 |
| 11 | 36.658 | 1099.7 | amb_farm2 (bed, integrated) | quiet sea returns (luckily-analogy-memorial) | -30 | -30.0 | -43.7 | +0.00 |
| 12 | 39.099 | 1173.0 | hands_strain | compartment strain whoosh | -10 | -16.0 | -29.7 | +0.00 |
| 13 | 42.079 | 1262.4 | cat_bell | egg box clink in sink | -16 | -22.0 | -35.7 | +0.20 |
| 14 | 42.079 | 1262.4 | empty_swell | sink water swell | -10 | -16.0 | -29.7 | +0.00 |
| 15 | 42.079 | 1262.4 | squeeze_creak | hull steel creaks | -9 | -15.0 | -28.7 | +0.00 |
| 16 | 44.035 | 1321.0 | empty_pop | egg box settling soft pop | -5 | -11.0 | -24.7 | +0.00 |
| 17 | 47.770 | 1433.1 | chickens_gone | hushed memorial murmur | -13 | -19.0 | -33.0 | +0.00 |
| 18 | 47.770 | 1433.1 | survived_clank | search ends / airfield quiet clanks | -11 | -17.0 | -30.7 | +0.00 |
| 19 | 53.353 | 1600.6 | crater_steps | footsteps by the memorial | -16 | -22.0 | -35.7 | +0.00 |
| 20 | 54.153 | 1624.6 | theatre_step | quiet footstep 2/3 by the memorial | -16 | -22.0 | -35.7 | +0.20 |
| 21 | 54.953 | 1648.6 | theatre_step | quiet footstep 3/3 by the memorial | -16 | -22.0 | -35.7 | +0.00 |
| 22 | 61.783 | 1853.5 | final_chime | soft triangle chime on the final chord | -12 | -18.0 | -31.7 | +0.30 |
