<div align="center">

# Discord Custom RPC

*Simple and clean Python script for customizing your Discord Rich Presence status.*

![Python](https://shields.io)
![Discord](https://shields.io)
![Status](https://shields.io)

</div>

---

## Features
- **Custom Activity Title** — Display any custom application name in your profile.
- **Custom Text & Tooltips** — Set two lines of status text (`details`, `state`) and hover tooltips for images.
- **External Media Support** — Load custom GIFs or images via direct URLs, Discord Developer Portal assets, or use the default App Icon.
- **Interactive Buttons** — Up to 2 clickable buttons linking to your Steam, Twitch, or any other URL.
- **Live Elapsed Timer** — Tracks your session time automatically.

---

## Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com
cd YOUR_REPO
```

### 2. Install dependencies
```bash
pip install pypresence
```

### 3. Get your Discord `CLIENT_ID`
1. Go to the [Discord Developer Portal](https://discord.com).
2. Click **New Application** and set your desired status title.
3. Copy your **Application ID** from the **General Information** tab.
4. *(Optional)* Upload an **App Icon** or add images under **Rich Presence → Art Assets**.

---

## Configuration

Open `super_activity.py` and edit the `CLIENT_ID` and `config` block:

```python
CLIENT_ID = "YOUR_APPLICATION_ID"

config = {
    "details": "Lost in the night",
    "state": "Same city, new shadows",
    "large_image": None,  # Direct image/GIF URL, asset name, or None for default App Icon
    "large_text": "No sleep",
    "small_image": None,
    "small_text": "Online",
    "btn1_label": "Steam",
    "btn1_url": "https://steamcommunity.com",
    "btn2_label": "Twitch",
    "btn2_url": "https://twitch.tv",
    "start_time": time.time(),
}
```

---

## Usage

Make sure your desktop **Discord client is running**, then launch the script:

```bash
python super_activity.py
```

> **Note:** Discord hides custom RPC buttons from your own view. To verify how they look, check your profile from another account or ask a friend.
