# ascii-photo
This code converts a jpg into ascii via animation.

# ASCII Photo Animation

Run dabao, ek window khulegi, aur tumhari photo blank black screen se random characters ke through **apne aap ban jayegi**, bilkul "ASCII Eyes" wale video jaisi.

Ye project sirf maje ke liye hai. VS Code ya Git ki zaroorat nahi, koi bhi code editor (ya Notepad) chalega.

---

## Folder me kya hona chahiye

```
ascii photo/
├── ascii_animate.py    <- animation wali script (isko Run karna hai)
├── ascii-code.py       <- (optional) photo ko ek baar me ASCII PNG banane wali script
├── photo.jpg           <- tumhari photo
└── README.md           <- ye file
```

---

## Step 1: Python install karo

1. Browser me **python.org/downloads** kholo aur **Download Python** dabao.
2. Installer chalao. **Sabse neeche "Add python.exe to PATH" tick karna zaroori hai**, phir **Install Now** dabao.
3. Install hone ke baad VS Code (ya CMD) **band karke dobara kholo**.
4. Check karo ki Python chal raha hai. Terminal me likho:
   ```
   py --version
   ```
   `Python 3.x.x` jaisa kuch aaye to sab sahi hai.

> **Tip:** Windows me kabhi-kabhi `python` command nahi chalta aur "Python was not found" aata hai. Tab har jagah `python` ki jagah **`py`** likho. Ye hamesha chalta hai.

---

## Step 2: Libraries install karo

Terminal me ye ek baar chalao:

```
py -m pip install opencv-python pillow numpy
```

- Download hone me 1-2 minute lagte hain. Output bahut lamba aayega, wo normal hai.
- Aakhir me **"Successfully installed ..."** dikhna chahiye.
- Neeche jo yellow `WARNING: ... which is not on PATH` aata hai, use **ignore** kar do. Usse kuch nahi bigadta.
- Ye step sirf **ek baar** karna hai.

---

## Step 3: Folder set karo

1. Desktop ya kisi bhi drive me ek folder banao, jaise `ascii photo`.
2. Usme `ascii_animate.py` daalo.
3. Apni photo bhi usi folder me daalo aur naam `photo.jpg` rakh do.
4. VS Code me **File, phir Open Folder** se ye folder kholo. ("Do you trust the authors?" aaye to **Yes, I trust** dabao.)

---

## Step 4: Chalao

1. Explorer me `ascii_animate.py` pe double-click karke kholo.
2. Upar right me **Run (play) button** dabao.
3. Ek window khulegi. Pehle black screen, phir random characters, phir photo ban jayegi (lagbhag 9 second me).

Agar Run button se na chale, to terminal me ye likho (terminal ka path usi folder ka hona chahiye):

```
py ascii_animate.py
```

### Window ke keys

Pehle animation wali window pe click karo, phir:

| Key | Kaam |
|---|---|
| `R` | Animation dobara shuru |
| `C` | Color on/off |
| `Q` ya `Esc` | Band karo |

---

## Step 5: Settings badlo (file ke top ka block)

`ascii_animate.py` kholo. Upar ek block milega jisme ye settings hain. Badalke `Ctrl + S` se save karo aur dobara Run dabao.

```python
PHOTO = "photo.jpg"
CROP = (0.0, 0.05, 1.0, 0.75)
COLS = 300
DURATION = 9.0
SETTLE = 0.22
START_COLOR = False
MAX_W, MAX_H = 1500, 820
```

| Setting | Kya karta hai |
|---|---|
| `DURATION = 9.0` | Photo kitne second me banegi. Dheere ke liye `15`, tez ke liye `5`. |
| `COLS = 300` | Kitni detail. Zyada karne pe zyada detail aati hai par slow ho sakta hai. |
| `CROP = (0.0, 0.05, 1.0, 0.75)` | Photo ka kaun sa hissa dikhana hai: `(left, top, right, bottom)`, har value 0 se 1 ke beech. Poori photo ke liye `(0, 0, 1, 1)`. |
| `START_COLOR = False` | `True` karoge to animation shuru se color me chalegi. |
| `PHOTO = "photo.jpg"` | Photo ka naam. Alag naam ho to yahan badlo, ya folder me bas ek hi photo rakho. |
| `SETTLE = 0.22` | Har character kitni der random rehke phir sahi bann jata hai. Bada karoge to zyada "glitchy" dikhega. |
| `MAX_W, MAX_H` | Window ka maximum size (pixels). Screen chhoti ho to kam karo. |

### CROP kaise samjhe

Chaar numbers hain: `(left, top, right, bottom)`.
- `0.0` matlab photo ka shuru, `1.0` matlab photo ka end.
- Sirf chehre dikhane ho to top aur bottom chhote rakho, jaise `(0, 0.1, 1, 0.5)`.
- Poori photo dikhani ho to `(0, 0, 1, 1)`.
- Chehre kat rahe hon to `top` thoda kam karo ya `bottom` thoda badhao.

---

## Color me chalana

1. **Window me:** animation chalte waqt `C` dabao.
2. **Shuru se hi:** `START_COLOR = True` likh ke save karo aur Run dabao.

---

## Sirf ek ASCII image (PNG) chahiye, animation nahi

Ye `ascii-code.py` (ya jis naam se save ki ho) se hota hai. Terminal me folder ke andar:

```
py ascii-code.py photo.jpg --crop 0,0.1,1,0.5 --cols 360 --out mono
```

Color wali ke liye `--color` jodo:

```
py ascii-code.py photo.jpg --crop 0,0.1,1,0.5 --cols 360 --color --out color
```

Isse folder me `mono.png` / `color.png` aur `.txt` file ban jayegi. PNG ko zoom out karke dekho, tab chehre dikhte hain.

Live webcam wala ASCII effect bhi chahiye to:

```
py ascii-code.py --webcam
```

(`q` dabake band karo.)

---

## Dikkat aaye to

| Error | Kya karna hai |
|---|---|
| `pip is not recognized` | `pip` ki jagah `py -m pip install opencv-python pillow numpy` likho. |
| `Python was not found` / `python is not recognized` | `python` ki jagah `py` likho. Phir bhi na chale to Windows Settings, phir **Apps, Advanced app settings, App execution aliases** me jaake `python.exe` aur `python3.exe` ko **Off** karo, aur VS Code restart karo. |
| `can't open file ... No such file or directory` | Script ka naam galat hai, ya terminal galat folder me hai. Terminal ke path me apne folder ka naam dikhna chahiye. File ka naam bhi exact check karo (`ascii_animate.py` aur `ascii-code.py` me `_` aur `-` ka farak hai). |
| `Photo nahi mili` | Photo us folder me nahi hai jisme script hai, ya naam alag hai. Naam `photo.jpg` rakho. |
| Window khulti hi nahi / turant band | Pehle `py -m pip install opencv-python pillow numpy` dobara chalao. Ya terminal me `py ascii_animate.py` chalake error padho. |
| Animation atak rahi hai | `COLS` kam karo (jaise `200`). |
| Font error | Script me Windows ka Consolas font pehle se try hota hai. Phir bhi aaye to koi aur font (jaise `cour.ttf`) `load_font()` ki list me aage likh do. |
| Photo me chehre dikh nahi rahe | Window ko dhyan se thodi door se dekho, ya `COLS` badhao, ya `CROP` me sirf chehre wala hissa rakho. |

---

## Ye kaise kaam karta hai (agar jaanna ho)

1. Photo ko grayscale me badalke contrast badhaya jata hai (taaki chehre aur aankhein ubhar ke aayein).
2. Photo ko chhote grid (jaise 300 x ~95 cells) me todte hain. Har cell ki brightness ke hisaab se ek character chuna jata hai: dark jagah ke liye `.` `,` `:`, aur bright jagah ke liye `8` `@`.
3. Animation me har cell ko ek random "ban-ne ka time" milta hai. Us time se pehle cell khali rehta hai, phir kuch der random characters badalte hain, aur aakhir me sahi character pe tik jata hai.
4. Sab kuch OpenCV window me dikhta hai, isliye browser ya server ki zaroorat nahi.

Maze karo!
