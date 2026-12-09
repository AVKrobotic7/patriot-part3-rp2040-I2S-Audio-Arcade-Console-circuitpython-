# 🎖️🔊 PATRIOT (Part 4) — RP2040-One Bitmap Sprite Arcade & Stereo I2S Audio Console (`OLED 128×64` + `UDA1334A` + `PAM8403`)

**Author:**  (**AVKROBOTICS**)  
**Location:** Kyiv, Ukraine  
**Platform:** Waveshare **RP2040-One** (USB-A Flash-Drive Form Factor, Dual-Core Arm Cortex-M0+ @ 133 MHz, 264 KB SRAM, 4 MB Flash) + **OLED 128×64** (SSD1306 I2C) + **UDA1334A** Stereo I2S DAC + **PAM8403** 2×3 W Stereo Class-D Amplifier

---

## 📸 Hardware Prototype, Stereo DAC Schematic & Gameplay Screens

| Assembled Console (`RP2040-One` + `OLED 128×64` + Stereo Audio) | Stereo I2S Audio Schematic (`UDA1334A` + `PAM8403`) |
| :---: | :---: |
| ![Assembled Hardware Prototype](docs/console_demo1.png) | ![UDA1334A and PAM8403 Stereo Schematic](docs/uda1334_pam8403_schematic.png) |

| Scene 1: Village Defense & Artillery Shot | Scene 2: Tank Hit & Retreat | Scene 3: Helicopter Paratrooper & Guard Dog |Scene 4: Schematic |
| :---: | :---: | :---: |:---: |
| ![Gameplay Screen 1](docs/console_demo2.png) | ![Gameplay Screen 2](docs/console_demo3.png) | ![Gameplay Screen 3](docs/console_demo4.png) | ![Gameplay Screen 4](docs/OLED128X64_RP2040.png) |

---

## 📖 Project Overview

**PATRIOT (Part 4)** transitions the **RP2040** arcade platform from vector polygons (`128×32`) to **multi-sprite raster `.bmp` animation on a `128×64` monochrome OLED display** paired with **full stereo I2S audio playback**. Built on the **Waveshare RP2040-One (4 MB)** board, the extra Flash capacity stores multiple `.bmp` sprite sheets and `.wav` sound effects directly on the `CIRCUITPY` filesystem.

### 🎬 Animated Gameplay Storyboard (`main.py rename the filename of the first game city_tank5.py`)
1. **Village Defense Setup:** Displays a central village house (`city1.bmp`), a defensive artillery cannon on the left (`gun1.bmp`), and an approaching enemy tank on the right (`tank1.bmp`).
2. **Artillery Strike:** The cannon fires (`mixkit-8-bit-bomb-explosion-2811.wav`), launching a `2×2` projectile (`dot_sprite`) along a multi-segment ballistic arc over the village to hit the tank.
3. **Tank Destruction & Retreat:** `tank1.bmp` is swapped for the damaged `tank3.bmp` sprite and pulled back off-screen.
4. **Helicopter & Paratrooper Ambush:** A helicopter (`copter.bmp`) flies in and hovers over the village, dropping a paratrooper (`desant.bmp`).
5. **Guard Dog Counterattack:** A village guard dog (`dog.bmp`) rushes out barking (`mixkit-dog-barking-twice-1.wav`) and chases the paratrooper away.
6. **Anti-Air Fire & Retreat:** The cannon fires a second shot at the helicopter; the helicopter banks and retreats (`copter1.bmp`) before the loop resets.

---

## 🛠️ Hardware Specifications & Pinout (`RP2040-One` 4 MB)

The hardware combines an **I2C0** `128×64` OLED display, three tactile buttons, an **NXP UDA1334A** I2S stereo DAC, a **PAM8403** 2×3 W Class-D stereo amplifier, and independent left/right analog volume potentiometers:

| Peripheral / Module | Signal / Pin | RP2040-One Pin | Technical & Wiring Notes |
| :--- | :--- | :--- | :--- |
| **OLED 128×64 (SSD1306)** | **SDA / SCL** | **`GP8`** (`SDA`), **`GP9`** (`SCL`) | Hardware `I2C0` bus (`device_address=0x3C`) |
| **OLED 128×64 (SSD1306)** | **RST / VCC / GND** | **`GP10`**, **`5V`/`3V3`**, **`GND`** | Hardware reset pin `board.GP10` |
| **UDA1334A I2S Stereo DAC** | **BCLK** | **`GP5`** (`D5/TX`) | I2S Bit Clock (`bit_clock=board.GP5`) |
| **UDA1334A I2S Stereo DAC** | **WSEL (LRCLK)** | **`GP6`** (`D6/RX`) | I2S Word Select / Left-Right Clock (`word_select=board.GP6`) |
| **UDA1334A I2S Stereo DAC** | **DIN** | **`GP7`** (`D7`) | I2S Serial Audio Data (`data=board.GP7`) |
| **UDA1334A Power** | **VIN / GND** | **`5V` / `3V3`**, **`GND`** | Regulated via `MIC5225-3.3` LDO on breakout |
| **PAM8403 Stereo Amp** | **L/R In & Out** | Driven by `UDA1334A` | Dual volume potentiometers (`R3`, `R4`) feeding 2×3 W stereo speakers |

---

## 📊 System Architecture & Gameplay Flow Diagrams

### 1. Hardware & Dual-Bus Architecture (`I2C0` Display + `I2S` Stereo Audio)

```mermaid
flowchart LR
    FLASH["RP2040-One 4 MB Flash<br/>lib/*.bmp (9 Sprites) & lib/*.wav (2 Audio Clips)"]
    MCU["Waveshare RP2040-One<br/>CircuitPython (displayio + audiobusio)"]
    OLED["OLED 128x64 (SSD1306)<br/>I2C0: GP8 (SDA), GP9 (SCL), GP10 (RST)"]
    DAC["UDA1334A I2S Stereo DAC<br/>I2S: GP5 (BCLK), GP6 (WSEL), GP7 (DIN)"]
    AMP["PAM8403 2x3W Stereo Amp<br/>+ L/R Volume Potentiometers"]
    SPK["Stereo Speakers (Left & Right)"]

    FLASH -- "OnDiskBitmap / WaveFile" --> MCU
    MCU -- "I2C0 Frame Updates" --> OLED
    MCU -- "I2S Digital Audio" --> DAC
    DAC -- "Analog Stereo L/R" --> AMP
    AMP --> SPK
```

### 2. Animated Gameplay State Machine (`main.py`)

```mermaid
flowchart TD
    INIT([Boot main.py: Init I2S GP5-7 & I2C0 GP8-9]) --> SCENE0[Load tank1, city1 & gun1 BMPs<br/>Display Initial Village Scene]
    SCENE0 --> TANK_ADV[Enemy Tank Advances 5 Steps Left]
    TANK_ADV --> FIRE1[Play Explosion WAV & Animate<br/>3-Stage Ballistic Arc to Tank]
    FIRE1 --> TANK_HIT[Swap tank1.bmp -> tank3.bmp<br/>Retreat Damaged Tank Off-Screen]
    TANK_HIT --> COPTER[Spawn copter.bmp & Hover Over Village]
    COPTER --> DESANT[Drop Paratrooper desant.bmp]
    DESANT --> DOG[Spawn dog.bmp, Play Barking WAV &<br/>Chase Paratrooper Off-Screen]
    DOG --> FIRE2[Fire Cannon at Helicopter & Play Explosion WAV]
    FIRE2 --> RETREAT[Swap copter.bmp -> coptert.bmp & Fly Away]
    RETREAT --> SCENE0
```

---

## 🔍 Software Architecture & Code Analysis (`main.py`)

### 1. Creating Monochrome-Compatible `.bmp` Sprites in MS Paint
* CircuitPython's `displayio.OnDiskBitmap()` does **not** load 1-bit monochrome `.bmp` files directly.
* **Solution:** Create a `128×64` canvas in MS Paint (with *Maintain aspect ratio* unchecked), draw the scene elements, crop individual sprites (`~1–3 KB` each), and save them as **256-color (8-bit indexed) `.bmp`** files inside `/lib/`.
* Each sprite is paired with a 1-color `displayio.Palette(1)` (`0xFFFFFF`) inside a `displayio.TileGrid`, enabling crisp monochrome rendering on the `128×64` SSD1306 OLED.

### 2. Asset Inventory (`/lib/` on `CIRCUITPY`)

| Asset File | Type | Role in `main.py` |
| :--- | :--- | :--- |
| `lib/city1.bmp` | 256-color BMP | Central village house backdrop (`x=26, y=26`) |
| `lib/gun1.bmp` | 256-color BMP | Player artillery cannon on the left (`x=1, y=38`) |
| `lib/tank1.bmp` / `lib/tank3.bmp` | 256-color BMP | Intact enemy tank vs. damaged retreating tank |
| `lib/copter.bmp` / `lib/copter1.bmp` | 256-color BMP | Approaching helicopter vs. retreating helicopter |
| `lib/desant.bmp` | 256-color BMP | Paratrooper descending from the hovering helicopter |
| `lib/dog.bmp` | 256-color BMP | Village guard dog chasing the paratrooper |
| `lib/mixkit-8-bit-bomb-explosion-2811.wav` | 8-bit PCM WAV | Cannon fire and explosion sound effect (`play_left_channel()`) |
| `lib/mixkit-dog-barking-twice-1.wav` | 8-bit PCM WAV | Guard dog barking sound effect (`play_dog()`) |

### 3. Engineering Observations & Optimization Notes
* **Precomputed Piecewise Trajectory vs. Real-Time Square Roots:** Computing a true parabolic arc on the Cortex-M0+ (where screen `(0,0)` is top-left) requires floating-point square roots that slow down I2C OLED updates; approximating the arc with three linear segments (`+3/-2`, `+1/0`, `+2/+3`) achieves smooth projectile flight with minimal CPU overhead.
* **Blocking Audio Playback Trade-Off:** `play_left_channel()` and `play_dog()` use `while audio.playing: time.sleep(0.1)` to let the `.wav` sample finish cleanly before advancing frames. Removing the blocking `while` loop allows the cannon sound and projectile flight to run concurrently.
* **Sprite Sheet Consolidation:** Instead of opening 9 separate `.bmp` files from Flash (`open("lib/...")`), combining all sprites into a single `TileGrid` sprite sheet reduces Flash I/O latency and RAM fragmentation.

---

## 🔗 References & Learning Resources

* [Adafruit DisplayIO Library Overview](https://adafruit.com "Adafruit DisplayIO Overview")
* [Adafruit UDA1334A I2S Stereo Decoder Guide](https://adafruit.com "Adafruit UDA1334A Guide") & [GitHub Examples](https://github.com "Adafruit UDA1334A GitHub")
* [Old-School Retro Game Design Principles](https://tutsplus.com "Retro Game Design")

---

## 📜 License & Credits

Developed by **Oleksii Volodymyrovych Kravchenko (AVKROBOTICS)** — Kyiv, Ukraine.
