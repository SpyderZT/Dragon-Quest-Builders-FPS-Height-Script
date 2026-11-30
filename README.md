# Dragon-Quest-Builders-FPS-Height-Script
A Python Script to change the DQB Height to actually match the model and the environment. No more ducking through doorways and staring out from above your head. As excited as I was to get a First-Person view At All for the PC Release, the ridiculously high viewpoint always bothered me. Well this script fixes that right up.

DISCLAIMER: I had Google's "Ask Anything" LLM help me find the right variables (Learned a bit about Hex Editing and how fun it is in the Process...) and write the Python Script & README. Which is why I'm posting it up here so you can review it if you'd like since I don't actually know what I was doing one step out from any directions I got. In ANY event, here's the script and / or exe if you're even less technically inclined than I am. ;P


# Dragon Quest Builders (Steam) — First-Person Camera Height Patcher

A lightweight, permanent binary patcher for the Steam version of **Dragon Quest Builders** that lowers the default First-Person camera height from **2.0 blocks** (floating high above the Builder's head) to true eye-level (recommended: **1.15 blocks**).

* **Permanent file edit:** No background scripts, Cheat Engine tables, or overlays required while playing.
* **Fully customizable:** Set any height between `0.01` and `10.0` blocks.
* **Safe & reversible:** Automatically creates a `GameAssembly.dll.vanilla.bak` backup before modifying anything, and includes a one-word `restore` command.

---

## Option A: Standalone `.exe` (Easiest — No Python Required)
1. Download **`DQB_Camera_Height.exe`** from the [Releases](../../releases) page.
2. Open your *Dragon Quest Builders* installation folder in Steam:
   * Right-click **Dragon Quest Builders** in Steam → **Manage** → **Browse local files**.
3. Place **`DQB_Camera_Height.exe`** inside that folder (right next to `GameAssembly.dll`).
4. Close the game if it is running, then double-click **`DQB_Camera_Height.exe`**.
5. Enter your desired height ( **`1.15`** is recommended for eye-level) and press **Enter**.

## Option B: Run from Source (`.py` + `.bat`)
If you already have Python installed and prefer running the uncompiled source code:
1. Download **`DQB_Camera_Height.py`** and **`Run_Camera_Patcher.bat`** into your *Dragon Quest Builders* folder.
2. Double-click **`Run_Camera_Patcher.bat`** (or run `python DQB_Camera_Height.py`).
3. Enter **`1.15`** (or your preferred height) and press **Enter**.

---

## Reverting to Vanilla
Run the patcher again and type **`restore`** when prompted. It will immediately restore your original `GameAssembly.dll` from the automatic backup.

## How It Works
The Steam port of *Dragon Quest Builders* runs on Unity (IL2CPP) and hardcodes the First-Person camera vertical offset (`heightDefault = 2.0f`) inside `BOX.FpsCameraBase`. This tool locates the `getEyePosition` and `activate` byte signatures inside `GameAssembly.dll`, bypasses the minimum vertical floor clamp (`maxss`), and writes your chosen IEEE 754 floating-point height directly into the camera offset slot.
