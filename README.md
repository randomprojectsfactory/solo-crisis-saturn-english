# Solo Crisis · English translation

**Sega Saturn · ソロ・クライシス · Quintet, 1998**

[**Download v1.0 Final (ZIP)**](https://github.com/randomprojectsfactory/solo-crisis-saturn-english/releases/download/v1.0/Solo-Crisis-English-v1.0.zip) · [**English manual (PDF)**](https://github.com/randomprojectsfactory/solo-crisis-saturn-english/releases/download/v1.0/Solo-Crisis-English-Manual.pdf) · [**English strategy guide (PDF)**](https://github.com/randomprojectsfactory/solo-crisis-saturn-english/releases/download/v1.0/Solo-Crisis-English-Guide.pdf) Thanks to Tea for both edit and translation of these.

[Release and checksums](https://github.com/randomprojectsfactory/solo-crisis-saturn-english/releases/tag/v1.0) · [Getting started](GETTING_STARTED.md) · [Report a problem](https://github.com/randomprojectsfactory/solo-crisis-saturn-english/issues/new/choose)

**Already using RC1? No update needed.** Nothing in the game has changed since RC1. The ZIP and standalone patch are byte-for-byte identical to RC1. The folder, files and notes inside the ZIP still refer to `v1.0-rc1`. Leave the filenames as they are.

Build a village on one side of the world and listen to the monsters beneath it. The same patch of land can hold your house above and an enemy below. Learn their language and you can hear their plans before they strike.

This unofficial English translation covers the opening film, menus, tutorial, recruitment scenes and monster dialogue. The Word Book keeps the original symbol puzzle. You still have to work out what the monsters are saying.

You need your own Japanese **1M** disc dump.

## Screenshots

| Opening · The forest | Opening · The holy war |
| :---: | :---: |
| ![Subtitled forest scene, Once, people walked with God.](screenshots/opening-forest.png) | ![Subtitled battle scene, Which world will survive this holy war?](screenshots/opening-battle.png) |
| **Samson on the map** | **Listening to monsters** |
| ![Samson’s name and HP on the field](screenshots/samson.png) | ![Monster symbols with some guesses filled in](screenshots/listen.png) |
| **Word Book** | **Saving during a stage** |
| ![Word Book with the scrolling list of 149 choices](screenshots/word-book.png) | ![Save your game prompt with Yes selected](screenshots/save.png) |

All six screenshots are unedited frames captured in Beetle Saturn running the English build.

## Apply the patch

1. Download and extract **[Solo-Crisis-English-v1.0.zip](https://github.com/randomprojectsfactory/solo-crisis-saturn-english/releases/download/v1.0/Solo-Crisis-English-v1.0.zip)**. The automatic GitHub source archives omit the patch.
2. Install [Python 3.9 or newer](https://www.python.org/downloads/) and [xdelta3](https://github.com/jmacd/xdelta/releases). Make sure you can run `xdelta3` from a terminal.
3. Open a terminal in the extracted folder. Use the command for your system, replacing the example path with the folder containing your original BIN and CUE files.

**macOS or Linux**

```sh
python3 apply.py "/path/to/Solo Crisis (Japan) (1M)"
```

**Windows**

```powershell
py -3 apply.py "D:\Games\Solo Crisis (Japan) (1M)"
```

The installer checks the patch and all three input files. It creates a separate **Solo Crisis English** folder next to your source folder and verifies the result. Open **Solo Crisis - English test.cue** in Beetle Saturn. For Satiator, copy the entire output folder to your SD card and launch the CUE. Back up existing saves first.

Prefer a graphical patcher? See [manual installation, exact filenames and SHA-256 hashes](INSTALL.md). Only **Track 1** changes. Keep the original audio track and CUE layout.

## Getting started

Choose **Tutorial Stage**. Select a builder with **A** and use **Build House** on level ground. People who move in generate SP for miracles. **End Action** finishes one servant’s move. **End Turn** hands play to the enemy.

Try **Listen** after moving. A chime means there’s a building on the other side. A cry means there’s a monster. Once you leave the tutorial, open **C → Word Book** to compare the symbols you’ve heard. **DIC.** on the menu tracks how much of the book you’ve filled in.

The [quick guide](GETTING_STARTED.md) covers crossing between worlds, all eight miracles, your first word, saving and the optional cheat reports.

## Translation notes

[Read about the English version](TRANSLATION_NOTES.md), including the choice of fonts, the names and why the miracle descriptions sound like riddles.

**Spoilers** · The [Japanese and English script table](TRANSLATIONS.md) lists all 608 entries, including the solutions to monster messages.

## Testing and feedback

The translation has been tested on a **Sega Saturn with a Satiator** and in **Beetle Saturn**. The [testing notes](TESTING.md) explain what was checked in the release build and where further playthroughs will help.

[Open an issue](https://github.com/randomprojectsfactory/solo-crisis-saturn-english/issues/new/choose) with your stage, what you did, your setup and a screenshot if possible. Please leave game files out of reports.

## Credits and licence

English translation and patch by [randomprojectsfactory](https://github.com/randomprojectsfactory). Original game by Quintet for the SEGA Saturn. This is a free fan project. The download includes the patch, an installer and documentation. You supply the disc.

See the [custom licence](LICENSE.MD) for attribution, non-commercial sharing, share-alike and other restrictions. [Third-party notices](THIRD_PARTY_NOTICES.md) cover the original game, platform and tools.
