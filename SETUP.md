# 3D Maze Setup & Installation Guide

Panduan lengkap untuk menjalankan 3D Maze Game di Windows dan macOS.

---

## 📋 Requirements (Persyaratan)

- **Python 3.6+** (Python 3.8 atau lebih baru direkomendasikan)
- **tkinter** (Graphical User Interface library untuk Python)
- **Sistem Operasi**: Windows 10/11 atau macOS 10.12+

---

## 🖥️ Installation untuk macOS

### Langkah 1: Install atau Update Python 3

#### Menggunakan Homebrew (Recommended)

```bash
# Install Homebrew (jika belum ada)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python 3
brew install python@3.14
```

#### Atau dari python.org

- Download dari [python.org](https://www.python.org/downloads/)
- Pilih **Python 3.x** untuk macOS
- Install dengan default settings

### Langkah 2: Install Tkinter untuk Python 3

```bash
# Jika menggunakan Homebrew Python
brew install python-tk@3.14

# Atau jika menggunakan Python dari python.org
# Tkinter sudah included, tidak perlu install terpisah
```

### Langkah 3: Verify Installation

```bash
python3 --version
python3 -c "import tkinter; print('Tkinter is installed')"
```

Jika output menunjukkan versi Python dan "Tkinter is installed", instalasi berhasil!

### Langkah 4: Run Project

```bash
cd /path/to/3D-maze
python3 maze.py
```

---

## 🪟 Installation untuk Windows

### Langkah 1: Install Python 3

1. Download Python dari [python.org](https://www.python.org/downloads/)
2. **PENTING**: Centang ☑️ **"Add Python to PATH"** saat installation
3. Pilih opsi "Install Now"
4. Tunggu hingga installation selesai

### Langkah 2: Verify Python Installation

Buka Command Prompt (cmd) atau PowerShell dan jalankan:

```bash
python --version
# atau
python3 --version
```

Output harus menunjukkan versi Python 3.x

### Langkah 3: Verify Tkinter

```bash
python -m tkinter
```

Seharusnya muncul jendela kecil "Tk" dialog. Jika tidak ada error, tkinter sudah terinstall.

**Jika error "No module named 'tkinter'":**

- Buka **Add or Remove Programs**
- Cari **Python**
- Klik **Modify**
- Centang ☑️ **tcl/tk and IDLE**
- Klik **Install** atau **Repair**

### Langkah 4: Run Project

```bash
cd C:\path\to\3D-maze
python maze.py
```

---

## ▶️ Cara Menjalankan Game

### Di Terminal/Command Prompt:

**macOS & Linux:**

```bash
cd /path/to/3D-maze
python3 maze.py
```

**Windows:**

```bash
cd C:\path\to\3D-maze
python maze.py
```

### Jendela Game akan terbuka dengan:

- Randomly generated 3D maze
- First-person perspective
- Interactive controls

---

## 🎮 Game Controls

| Key             | Action        |
| --------------- | ------------- |
| **W**           | Move Forward  |
| **A**           | Strafe Left   |
| **S**           | Move Backward |
| **D**           | Strafe Right  |
| **Arrow Up**    | Look Up       |
| **Arrow Down**  | Look Down     |
| **Arrow Left**  | Look Left     |
| **Arrow Right** | Look Right    |
| **Q**           | Exit Game     |

---

## 🔧 Troubleshooting

### Problem: "python: command not found" (macOS/Linux)

**Solution:** Gunakan `python3` bukan `python`

```bash
python3 maze.py
```

### Problem: "ModuleNotFoundError: No module named 'tkinter'"

**macOS:**

```bash
brew install python-tk@3.14
```

**Windows:**

- Repair Python installation
- Centang opsi "tcl/tk and IDLE"
- Restart computer setelah install

### Problem: "No module named '\_tkinter'"

**macOS:**

```bash
brew reinstall python-tk@3.14
```

### Problem: Window tidak muncul / Game crash

- Pastikan Python 3.6+ terinstall dengan benar
- Coba update Python ke versi terbaru
- Pada macOS, gunakan Python dari Homebrew atau python.org, jangan gunakan system Python

---

## 📝 Project Structure

```
3D-maze/
├── maze.py           # Main game file
├── SETUP.md          # File ini (installation guide)
├── LICENSE           # License information
└── README.md         # Project description
```

---

## 🚀 Quick Start (TL;DR)

### macOS:

```bash
brew install python@3.14 python-tk@3.14
cd /path/to/3D-maze
python3 maze.py
```

### Windows:

```bash
# Install Python 3 dari python.org (dengan Python in PATH)
# Install tcl/tk melalui Python Installer
cd C:\path\to\3D-maze
python maze.py
```

---

## 📦 Dependencies

Project ini hanya menggunakan **built-in Python libraries**:

- `tkinter` - GUI framework
- `math` - Mathematical operations
- `random` - Random number generation
- `copy` - Object copying
- `time` - Time operations

**Tidak perlu install library tambahan dengan pip!**

---

## ✅ Verification Checklist

Pastikan semua sudah benar:

- [ ] Python 3.6+ terinstall
- [ ] `python3 --version` menunjukkan versi 3.x
- [ ] `python3 -c "import tkinter; print('OK')"` berhasil tanpa error
- [ ] File `maze.py` ada di folder project
- [ ] Bisa navigate ke folder project via terminal

Jika semua ✅, siap bermain! 🎮

---

## 📞 Additional Help

Jika mengalami masalah:

1. Pastikan menggunakan **Python 3.x**, bukan Python 2
2. Gunakan `python3` di macOS/Linux dan `python` di Windows
3. Tkinter harus installed (bukan opsional)
4. Tidak perlu virtual environment untuk project ini

---

**Last Updated:** April 21, 2026
