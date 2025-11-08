```markdown
# Auto Clicker Download and Setup Instructions
**Compatible with Windows and macOS**

> **IMPORTANT SECURITY NOTES**
> - This Auto Clicker is distributed as source code + compiled binary via Discord.
> - **Windows**: The `.exe` is unsigned – Windows SmartScreen/Antivirus may flag it.
> - **macOS**: The app is not notarized – you must allow it in System Settings.

---

## 1. Download the ZIP File
1. Open the **SkyneticClicker** Discord server.
2. Go to the channel where the Auto Clicker is shared (usually pinned).
3. Download the latest `SkyneticClicker.zip` (or similarly named file).

---

## 2. Extract the ZIP File

### Windows
1. Locate the downloaded `SkyneticClicker.zip` (usually in **Downloads**).
2. **Right-click** → **Extract All…**
3. Choose destination (e.g., `Desktop\SkyneticClicker`) → **Extract**
4. You’ll see folders: `dist`, `build`, etc., and files like `auto_clicker.py`.

### macOS
1. Double-click `SkyneticClicker.zip` in **Finder** → it auto-extracts to the same folder.
2. Or: **Right-click** → **Open With** → **Archive Utility**.
3. Result: A folder named `SkyneticClicker` (or similar).

---

## 3. Locate the Executable

| Platform | Path to Executable |
|--------|---------------------|
| **Windows** | `SkyneticClicker\dist\auto_clicker.exe` |
| **macOS** | `SkyneticClicker\dist\auto_clicker.app` (folder, appears as app) |

> **Tip**: The `dist` folder contains the ready-to-run version. Do **not** run files from `build`.

---

## 4. (Recommended) Create a Desktop Shortcut / Alias

### Windows
1. Navigate to `dist\auto_clicker.exe`
2. **Right-click** → **Create shortcut**
3. Windows says it can’t create here → click **Yes** to place on Desktop
4. Rename shortcut to **"Enhanced Multi-Clicker"** (optional)
5. (Optional) Right-click shortcut → **Properties** → **Compatibility** → check **Run this program as an administrator**

### macOS
1. Navigate to `dist\auto_clicker.app`
2. **Drag the `.app` to your Dock** or
3. **Right-click** → **Make Alias** → drag alias to Desktop
4. Rename alias if desired

---

## 5. First-Time Launch & Permissions

### Windows
1. **Right-click** `auto_clicker.exe` (or shortcut) → **Run as administrator**
2. **UAC prompt**: Click **Yes**
3. **SmartScreen warning** (if appears):
   → Click **More info** → **Run anyway**
4. The **Enhanced Multi-Clicker** window opens.

### macOS
1. **Double-click** `auto_clicker.app`
2. **First time**: macOS blocks it →
   → Open **System Settings** → **Privacy & Security**
   → Find message: _“auto_clicker.app was blocked”_ → click **Open Anyway**
3. **Accessibility Permission** (required for clicking):
   → System Settings → **Privacy & Security** → **Accessibility**
   → Click the lock 🔓 to unlock → **+** → navigate to `auto_clicker.app` → **Open**
   → Ensure it’s checked
4. **Input Monitoring** (may be required):
   → Same section → **Input Monitoring** → add `auto_clicker.app`
5. Re-launch the app → it should now open.

---

## 6. Using the Enhanced Multi-Clicker

| Feature | How to Use |
|-------|------------|
| **Set Number of Clickers** | Top field: enter `1–10` → click **Set Clickers** |
| **Set Click Position** | Click **Set Pos** → move mouse → **left-click** where you want |
| **Interval** | Enter seconds (e.g., `0.05` = 20 clicks/sec) |
| **Click Type** | Dropdown: `Left`, `Right`, `Middle` |
| **Random Offset** | Check box → adds ±5px jitter |
| **Start/Stop Individual** | **Start** / **Stop** per clicker |
| **Start All / Stop All** | Bottom buttons |
| **Hotkeys** | `Z` = toggle all clickers<br>`ESC` = emergency stop all |

---

## 7. Running with Admin / Elevated Privileges

### Windows
- Use the **shortcut with "Run as administrator"** enabled, **or**
- Double-click `run_as_admin.bat` (in root folder) → auto-launches with admin rights.

### macOS
- No admin needed, but **Accessibility** permission is mandatory (see step 5).

---

## 8. Optional: Run from Source (Advanced)

If you prefer not to use `.exe` / `.app`:

### Requirements
```bash
Python 3.9+
pip install pyautogui pynput tkinter
```

### Run
```bash
cd SkyneticClicker
python auto_clicker.py
```

> **Note**: On macOS, you may need to allow Python in Accessibility too.

---

## File Reference

| File | Purpose |
|------|---------|
| `dist/auto_clicker.exe` | Windows standalone |
| `dist/auto_clicker.app` | macOS standalone |
| `auto_clicker.py` | Source code |
| `README.md` | Original instructions |
| `run_as_admin.bat` | Windows: launch with admin |
| `install.bat` | (Dev) Rebuild executable |

---

## Troubleshooting

| Issue | Fix |
|------|-----|
| **Windows: "App can't be opened"** | Right-click → Run as admin + disable SmartScreen temporarily |
| **macOS: App damaged** | Run in Terminal: <br>`xattr -cr /path/to/auto_clicker.app` |
| **Clicking not working** | Re-check **Accessibility** permission |
| **Hotkeys not working** | Ensure app is focused or re-assign in System Settings |
| **Antivirus deletes .exe** | Add exception for the `dist` folder |

---

## Enjoy Responsibly!

> Use only in games/apps that **allow automation**.
> Abusing auto-clickers may violate ToS and result in bans.
> Don't sue me bro.. Not liable for any of your actions with this.. for all laws in every country on earth.

---

**Savagely,**
**Sky**
*SkyneticClicker Discord*
*Last Updated: November 08, 2025*
```
