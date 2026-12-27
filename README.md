# simple-calculator
A simple (standard) calculator with no bloat.

## How to Use
Download and run the executable file for your platform. (For Mac, compile the app yourself)

## Prerequisites
To compile this project yourself (very easy), you will need:
- Python 3.11 or later (recommended)
- ast, tkinter and operator (these libraries are present in standard Python installs.)
- AppImageTool (if you are on Linux and you want to compile the code into an AppImage, which is optional)

**How to compile on Windows, macOS and Linux (assuming you already have pyinstaller installed):**

Windows (.exe):
``` pyinstaller --onefile --windowed calc.py ```

Mac (.app):
``` pyinstaller --windowed notepad.py ```

Linux (.x86_64):
```
cd "$HOME/path/to/your/folder"
source ~/Downloads/pyinstaller-env/bin/activate
python -m PyInstaller --onefile --windowed calc.py
```

**(optional) compile the code into a Linux .AppImage file (you need to have AppImageTool installed):**
```
cd /path/to/your/folder && source ~/Downloads/pyinstaller-env/bin/activate && python -m PyInstaller --onefile --windowed calc.py && mkdir -p simple-calculator.AppDir/usr/bin && cp dist/calc simple-calculator.AppDir/usr/bin/calc && printf '#!/bin/bash\nHERE="$(dirname "$(readlink -f "$0")")"\nexec "$HERE/usr/bin/calc" "$@"\n' > simple-calculator.AppDir/AppRun && chmod +x simple-calculator.AppDir/AppRun && printf '[Desktop Entry]\nName=Simple Calculator\nComment=A simple calculator made with Python and Tkinter\nExec=calc\nType=Application\nCategories=Utility;Calculator;\nTerminal=false\n' > simple-calculator.AppDir/simple-calculator.desktop && ARCH=x86_64 appimagetool simple-calculator.AppDir simple-calculator-x86_64.AppImage
```

## Licensing
This program is licensed under the GNU General Public License, which allows you to copy, inspect, change and redistribute my code, but you will need to credit me, but you will need to redistribute it with the same license, and you aren't allowed to add extra restrictions (like NDAs). I am also not legally responsible for anyone that gets infected by a third-party's modified version of my code. You also need to keep the license text and copyright notices present.
