# 📈 SMA Crossover Backtester

Ez a projekt egy egyszerű, Python-alapú SMA crossover backtester. A célja, hogy kiválassz egy szimbólumot, timeframe-et és két mozgóátlag periódust, majd ezek alapján visszatesztelje a stratégiát és megjelenítse az eredményt.

Kifejezetten egy vibe coding live demo keretében készült, oktatási célból.

---

## 🔧 Előkészületek a hallgatók számára

### 💻 1. VSCode telepítése
Töltsd le és telepítsd a [Visual Studio Code-ot](https://code.visualstudio.com/).


### 🐍 2. Python 3.x telepítése
- **Windows**:  
  [Letöltés innen](https://www.python.org/downloads/)  
  A telepítéskor pipáld be: ✅ *"Add Python to PATH"*

- **macOS**:  
  Terminalban:  
  ```bash
  brew install python
  ```

### 🧪 3. Virtuális környezet létrehozása és aktiválás

```bash
python -m venv venv
```

# Aktiválás
- **Windows**
```bash
venv\Scripts\activate
```

- **macOS / Linux**
```bash
source venv/bin/activate
```

### 📦 4. Követelmények telepítése

```bash
pip install -r requirements.txt
```

### 4. 🔑 Környezeti változók

A projekt egy GraphQL API-ból kérdezi le a historikus adatokat. Ehhez .env fájl szükséges:

Másold le a .env_sample fájlt .env néven és töltsd ki a kapott adatokall!





