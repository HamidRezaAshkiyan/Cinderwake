# Cinderwake • Ashes of the Sun

An offline pixel-art arena RPG. Survive endless waves, beat a king every fourth wave and chase the golden hen if you dare. Every twelve waves the three arenas repeat with tougher enemies.

**[Play in your browser](https://hamidrezaashkiyan.github.io/Cinderwake/)** · **[Download the latest game](https://github.com/HamidRezaAshkiyan/Cinderwake/releases/latest)**

## Play on a Mac

Download **Cinderwake-Mac.zip** from Releases, unzip it, then open **Cinderwake.html** in current Chrome. The HTML file contains the whole game and source. No installation or server is needed. Pair your controller in macOS Bluetooth settings or use USB. Click the title for sound, then press a face button to wake the controller. Use the same browser and file location to keep your best score, rank and wins. Storage depends on local browser permissions.

| Action | Xbox / PlayStation | Keyboard |
|---|---|---|
| Resume at title | X / Square | R |
| Move | Left stick or D-pad | WASD or arrows |
| Attack nearest | Hold RT / R2 or X / Square | Hold J or Space |
| Aim and fire | Right stick | Automatic targeting |
| Dash through enemies | A / Cross, B / Circle or LT / L2 | K or left Shift |
| Swap weapons | Y / Triangle or RB / R1 | Q |
| Nova | LB / L1 | L |
| Pause | Menu / Options | Esc |
| Toggle sound | View / Create | M |
| Choose and confirm | D-pad then A / Cross | Arrows then Enter |
| Change difficulty at title | Y / Triangle | Q |

Standard browser gamepad mapping. If you see keyboard hints, focus the window and press a controller button. Disconnecting or switching away pauses a fight. Swap while paused to return to the title.

## Saving a run

The game saves your build, health, Nova meter and kills at the **start of each wave**. Press X on Xbox, Square on PlayStation or R on the keyboard at the title to replay that wave. Enemies spawn afresh. Reloading during the reward screen replays the wave you just cleared. Death clears the checkpoint. Choosing a weapon for a new run overwrites it.

Keep the HTML file at the same path and use the same browser profile. Private browsing and some local file settings can prevent persistent storage.

## Combat tips

* Start with Sun Katana and swap to the bow for distant enemies. Every third sword swing hits all around you.
* Dashing cuts enemies and briefly protects you. A red line warns of a charge. Leave the red circles before they erupt.
* Chain kills within 2.6 seconds for up to 30% more damage. A full Nova clears enemy bullets and damages the entire arena.
* Between waves, take a stacking perk or trade the active weapon. You recover 10 HP each wave.
* On waves 3, 7, 11 and every fourth wave after that, catch the golden hen within six seconds for 30 HP and an instant Nova refill.
* Every 15 kills in your personal best grants 3 extra starting HP, up to 30. Try Nightmare for tougher, faster enemies.

## Development

Edit Cinderwake.html directly. The simulation runs at 60 ticks per second. Sprites, scenery, lettering and synthesizer sounds are generated locally. No libraries or network calls.

Run `python regression.py` with Playwright and Chromium installed to check controller input, reload recovery, rendering and progression. The long simulation uses invulnerability to test wave transitions independently of difficulty.
