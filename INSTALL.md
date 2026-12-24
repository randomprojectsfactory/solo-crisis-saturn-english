# Installing Solo Crisis English · v1.0 Final

**Already using RC1? No update needed.** The game and patch are identical.

For a new installation, use a clean Japanese **Solo Crisis** disc dump, product **T-23501G**, revision **1M**, with separate data and audio tracks. Keep the originals and back up your saves.

[Download the release](https://github.com/randomprojectsfactory/solo-crisis-saturn-english/releases/tag/v1.0). The ZIP includes the xdelta patch and the [guided installer](README.md#apply-the-patch). If you already use a patcher, the same xdelta file is available on its own.

The examples below use the standalone filename `Solo-Crisis-English-v1.0.xdelta`. The ZIP still contains `Solo-Crisis-English-v1.0-rc1.xdelta`. Both files have the same SHA-256. Leave the name inside the ZIP intact so the installer can find the patch. If you patch manually with that copy, use its original filename in the command below.

## Check the source

The installer expects these three files in one folder. The CUE refers to both BINs by name.

```text
Solo Crisis (Japan) (1M) (Track 1).bin
Solo Crisis (Japan) (1M) (Track 2).bin
Solo Crisis (Japan) (1M).cue
```

Track 1 is raw MODE1/2352 data. Track 2 is audio with a two-second pregap in the BIN. A merged BIN, a CHD, an ISO or a different pressing cannot be used directly. Renaming a file does not change its format.

## SHA-256

| File | SHA-256 |
| --- | --- |
| Japanese Track 1 | `08af7244e94ed5659047b6d95500745c535ac0c06d7924578706d030f5767016` |
| Track 2, both editions | `865c567214bc3e10ede3e02360202bd36f06ffe3089b75c840ace4b3596a0a87` |
| CUE, both editions | `6611e675cecd2e60dbe6312f6114a88d69b1a6b06fc11b5078681aac5b6733fb` |
| `Solo-Crisis-English-v1.0.xdelta` | `31b06e75e89204ece778ce13ce74a87ef6e24366574bc15bf97f629d4bb8ce8a` |
| English Track 1 | `2611f5de6a9a631baf1a0af4d68f92ec3ccc26ea0d2efb1724f9c719cf6f6c98` |

For the ZIP and standalone patch, compare your download against [SHA256SUMS.txt](https://github.com/randomprojectsfactory/solo-crisis-saturn-english/releases/download/v1.0/SHA256SUMS.txt). To check one file, replace `filename` below with its path.

| System | Command |
| --- | --- |
| macOS | `shasum -a 256 "filename"` |
| Linux | `sha256sum "filename"` |
| Windows PowerShell | `Get-FileHash "filename" -Algorithm SHA256` |

## Manual installation

1. Verify the Japanese files and the patch against the table. If the installer reports a difference, check your dump. Even a change in line endings changes the CUE hash.
2. Create an empty **Solo Crisis English** folder beside the Japanese one. Copy Track 2 and the CUE into it. Keep the audio filename exactly as it appears in the CUE.
3. In an xdelta3-compatible patcher, use **Japanese Track 1** as the source and **Solo-Crisis-English-v1.0.xdelta** as the patch. Save the output to the **new** folder with the exact original Track 1 filename.
4. Verify the resulting **English Track 1** hash. The CUE may be renamed to **Solo Crisis - English test.cue** to match the installer. Its contents stay unchanged.
5. Open the CUE from the English folder. Keep both BINs beside it. On Satiator, copy the entire folder to the SD card.

For the command line, put the patch alongside the two folders and run this from their parent directory after step 2.

```sh
xdelta3 -d -s "Solo Crisis (Japan) (1M)/Solo Crisis (Japan) (1M) (Track 1).bin" "Solo-Crisis-English-v1.0.xdelta" "Solo Crisis English/Solo Crisis (Japan) (1M) (Track 1).bin"
```

## If something goes wrong

- **Existing destination** · The installer refuses to replace a prior output folder. Move that folder somewhere safe before trying again.
- **Missing xdelta3** · Check that `xdelta3 -V` runs in the same terminal. A graphical patcher can also apply the standalone file using the manual steps.
- **Missing music or failure to boot** · Check the CUE references, both track names and the audio hash. Start from the CUE.
- **Upgrading a playtest** · Start with a fresh boot and use the in-game load command. An emulator save state can restore code from the previous build.

If you still need help, [file a report](https://github.com/randomprojectsfactory/solo-crisis-saturn-english/issues/new/choose) with the error and your hashes. Keep your disc files private.
