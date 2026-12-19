# The Erdems Rise Up

A pixel-art beat 'em up for the browser, in the style of Cadillacs and Dinosaurs, Captain Commando and the TMNT arcade games. A family of five fights through six waves of street enemies and two end bosses.

## Play

Open `index.html` in a browser, or play it on GitHub Pages.

- Move: arrow keys or WASD
- Punch: J · Kick: K · Jump: Space · Special: L (when the bar under the health bar is full)
- Combo: press the same attack four times; the fourth hit is a finisher
- Food (simit, ayran, doner, steak) heals you

### Controllers and co-op

- **Controller (Xbox layout):** stick or D-pad to move · X punch · A jump · B kick · Y or RT special. PS5: Square punch, Cross jump, Circle kick, Triangle special. Press a button once so the browser sees the controller.
- **Steam Controller:** with Steam running it types keys, so it plays as the arrow-keys player: X (Page Up) punch, A (Enter) jump, LB (Ctrl) or B kick, Y (Page Down) special.
- **Keyboard:** two players can share one keyboard. WASD player: J punch, K kick, Space jump, L special. Arrow-keys player: . punch, / kick, Enter jump, Page Down special.
- **Co-op, up to 4:** on the fighter screen each player presses a button to join, picks a fighter with left / right and confirms. Press again to start. Fighters can't be changed during a game.
- **🎮 Controls:** change any key or button; saved in your browser.

## Fighters and specials

| Fighter | Special |
|---|---|
| BabaVoss | Giga Chad: takes off his glasses and flexes, area damage |
| Anne | Grounded!: wags her finger, every enemy on screen is knocked down and stays down |
| SharkBoy | Goal Shot: kicks a ball that knocks down everyone in its path |
| ProDuck | Super Hero Landing: huge jump, superhero landing, shakes the street |
| PinkLuna | I don't care!: yells and blows enemies back |

Enemies: Thug, Punk, Hoodie, Ninja, Zombie, Biker, Robot, Wrestler. Bosses: Scary Dad, then Scary Uncle.

## Layout

- `index.html`: the game (generated, do not edit by hand)
- `src/template.html`: game source; `src/chars.json`: animation table
- `src/build_index.py`: rebuilds `index.html` after you change the source
- `src/template_tr.html`: the earlier Turkish-language version
- `sprites/`, `audio/`: sprite sheets and sounds
- `pixel-art/`: Python scripts that draw every sprite sheet (needs Pillow). Each fighter has `build.py`; most have `special.py` for the special move. `enemies/gen.py` builds the enemies and Scary Uncle.

Sprites are drawn in code with pixel-art-studio (`pixel-art/lib`, MIT licence). Music and sound effects were made with ElevenLabs.
