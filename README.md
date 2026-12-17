# BattleShip 6P

Play local VS with up to six players on one Windows PC. Supports Time, Stock, free-for-all, 3v3 and 2v2v2. This unofficial modification builds on [JRickey's BattleShip](https://github.com/JRickey/BattleShip).

## Install on Windows x64

1. [Download the latest Windows ZIP](https://github.com/zainverse/BattleShip-6P/releases/latest/download/BattleShip-6P-windows-x64.zip) and extract it to a new writable folder.
2. Place your own US v1.0 dump named `baserom.us.z64` next to `BattleShip.exe`. The expected SHA-1 is `e2929e10fccc0aa84e5776227e798abc07cedabf`.
3. Run `BattleShip.exe` and allow time for first-run extraction. No ROM or extracted game archive is included.

Use a separate folder for each update. Keep your previous folder as a backup. With the game closed, you can copy over `ssb64_save.bin` and, if you customized controls, `BattleShip.cfg.json`. Download updates from this repository's Releases page.

## Start a six-human match

1. Open VS and enter character select. P1–P4 choose normally. Press P5 Start (keypad 0) and P6 Start (equals on the top row). Enable Num Lock for the keypad.
2. Watch the orange and cyan strips below the panels. Left and right cycle fighters. Up and down cycle outfits or teams. B leaves. Choices are live, with no extra confirmation needed. Use Start after everyone has picked. Select a stage.
3. For four players, set both extras to Off or use B on each extra slot before starting. Keep **Fill empty slots with CPUs** off. The normal four-column HUD and results are retained.
4. For 3v3 split the players evenly between Red and Blue. For 2v2v2 put two on each of Red, Blue and Green. Use Team Battle on the normal select screen. Team outfits take precedence over individual colors.

**Esc → Settings → Extra VS Players** also sets each extra slot to Off, Human or CPU, and selects fighter, costume, team and CPU level. Make changes before leaving character select. Fill empty slots with CPUs adds level-9 opponents to all open slots, including unused P1–P4 panels. P5 and P6 can also be set to CPU separately.

## Shared keyboards

The Release config already contains this US layout. Windows combines keyboards, so each person uses a separate row of this table, regardless of which USB keyboard they hold. The four movement keys below are in left, right, up, down order.

| Player | Movement | A attack | B special | Z shield | R grab | C up jump | Start |
|---|---|---|---|---|---|---|---|
| P1 | A D W S | X | C | Z | E | Q | Space |
| P2 | J L I K | M | comma | N | O | U | Enter |
| P3 | F H T G | V | B | R | Y | period | slash |
| P4 | arrow keys | semicolon | apostrophe | P | left bracket | right bracket | Backspace |
| P5 | keypad 4 6 8 5 | keypad 1 | keypad 2 | keypad 3 | keypad 7 | keypad 9 | keypad 0 |
| P6 | top row 1 4 2 3 | 7 | 8 | 9 | 0 | minus | equals |

To change keys, open **Esc → Settings → Input Mappings → Controller Configuration**. In **Input Editor**, choose **Port 5** or **Port 6**. In Buttons and Left Stick, click the keyboard binding to replace it, or **+** to add one. Press the new key. Remove stale key bindings with the small **×**. Keep all 60 keys unique for merged play. The keyboard on/off toggle should be enabled. The editor may open in its own window. Go to **Settings → Control Enhancements** and scroll to Players 5 and 6 for tap jump, C-stick smash, D-pad jump and analog remapping.

## One keyboard per player

Use the DirectX 11 backend. Choose **Esc → Settings → Extra VS Players → Claim six keyboards**, then close the menu. Press one ordinary key on each physical keyboard in P1–P6 order, releasing it before the next claim. Each keyboard now uses the same P1 buttons and movement. With the included preset that means WASD, X, C, Z, E, Q and Space. Use Space on keyboards 5 and 6 to join VS.

Claims are session-only. Choose **Shared keyboard** in the same menu to cancel a partial assignment or restore the independent mappings. To change the common layout, return to shared mode, edit Port 1 and claim again. Removing a keyboard reopens assignment for the missing slot. Device IDs are not written to disk.

**Hardware verification is outstanding.** The claim window appeared and Windows accepted foreground Raw Input registration. The routing test injected six device handles and replaced P5. Six separate physical keyboards were unavailable for a live test. If keys fail to register, use the shared layout above.

## Known limits

Use this build offline. Five- and six-player results show ranks and scores without the four-player ceremony, record updates or unlock processing. Extra players use colored numbers without new voice clips.

[Report a bug](https://github.com/zainverse/BattleShip-6P/issues/new) with the release version, stage, mode, player count, keyboard mode and steps to reproduce. Keep ROMs, extracted data and private files out of public issues.

## Build from source

This repository publishes the changes as three Git patches for the port, decomp and libultraship. Python 3 and Git are required. The setup script fetches the pinned upstream revision and its submodules into a new src folder, then applies all three patches. It stops if src already exists.

```powershell
git clone https://github.com/zainverse/BattleShip-6P.git
cd BattleShip-6P
python prepare.py
cd src
```

Follow the Windows prerequisites in [BUILDING.md](https://github.com/JRickey/BattleShip/blob/92009f4cbdc02a7363accecc2c116d532652f7a7/BUILDING.md). Put your own baserom.us.z64 in src before configuring.

```powershell
cmake -S . -B build/us -A x64 -DSSB64_VERSION=us
cmake --build build/us --config Release --parallel 4
```

Launch build/us/Release/BattleShip.exe once and close it. From src run `python scripts/keyboard6.py` to install the shared preset. Run `python scripts/test_keyboard6.py` to test key routing or `python scripts/smoke6.py --seconds 30` to test six CPUs across seven stages. See docs/6player-audit.md inside src for implementation notes.
