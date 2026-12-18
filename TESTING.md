# Testing Solo Crisis English · RC1

The public patch reconstructs playtest **3.0.4**. The [install guide](INSTALL.md#sha-256) identifies the exact data track. If you already have that track, you have the same game as RC1.

## Where it was played

- **Sega Saturn with Satiator** · Hardware playtesting of the English project covered the opening, gameplay, interface and land-grant sequence. This was done across playtest builds. We welcome reports from longer campaigns on RC1.
- **Beetle Saturn** · The final checks used the verified 3.0.4 image. The screenshots in the README come directly from this run.

## Release checks

| Area | What was checked |
| --- | --- |
| Patch | Applied the xdelta to a clean Japanese 1M dump and compared both BINs and the CUE with the tested English image. The audio track and CUE contents are unchanged. |
| Installer | Tested on macOS with a clean source, missing or damaged inputs, a failed decoder and a pre-existing output folder. The installer leaves the originals in place. Windows and Linux installations still need independent confirmation. |
| Text | Compared all 608 reference entries with the translation inventory. Checked line widths, name fields, command frames, status panels and space for the advance arrow. |
| Word Book | Checked all 185 decoded messages, short and long guesses, paging and the transition to a solved sentence. Tested a long message that could previously overwrite other data. |
| Stages | Loaded all 27 maps, including the tutorial, in controlled emulator tests. Checked transitions through the first land grant and promotion, both campaign endings, credits and return to the opening. |
| Saves | Checked fresh emulator starts with saves from the Japanese game and English playtests 3.0.2, 3.0.3 and 3.0.4. Checked the Word Book guesses and history, backup cartridge and full-memory warning. |
| Opening | Checked the prologue and 20 subtitles against their cue times and verified audio timing. |

Stage loading and ending tests used shortcuts in emulator memory. They establish that those scenes load and display. A full campaign played without shortcuts can still uncover problems between them.

## Small visual issues

- After the last subtitle, around 1:59, the caption strip hides a few pixels of a passing star for four frames.
- Some of the original grey staff credits briefly blend into bright terrain.

## What to report

A report is especially helpful for a late-stage conversation, a save that won’t resume or an on-screen label that gets clipped. Include the stage, your last action, console or emulator setup, and a screenshot if you have one. For text corrections, the [script table](TRANSLATIONS.md) gives each entry a number and contains spoilers.

[Report an issue](https://github.com/randomprojectsfactory/solo-crisis-saturn-english/issues/new/choose) · [Back to the project](README.md)
