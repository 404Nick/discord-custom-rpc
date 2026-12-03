import sys
import time
from pypresence import Presence

CLIENT_ID = "PPLICATION_ID"

config = {
    "details": "Lost in the night",
    "state": "Same city, new shadows",
    "large_image": None,  # Прямая ссылка на картинку/GIF, имя ассета или None для иконки по умолчанию
    "large_text": "No sleep",
    "small_image": None,
    "small_text": "Online",
    "btn1_label": "Steam",
    "btn1_url": "https://steamcommunity.com",
    "btn2_label": "Twitch",
    "btn2_url": "https://twitch.tv",
    "start_time": time.time(),
}



def main():
  rpc = Presence(CLIENT_ID)
  rpc.connect()

  buttons = [
      {"label": config["btn1_label"], "url": config["btn1_url"]},
      {"label": config["btn2_label"], "url": config["btn2_url"]},
  ]

  rpc.update(
      details=config["details"],
      state=config["state"],
      large_image=config["large_image"],
      large_text=config["large_text"],
      small_image=config["small_image"],
      small_text=config["small_text"],
      start=config["start_time"],
      buttons=buttons,
  )
  print("✅ Статус с картинками по URL запущен! Нажмите Ctrl+C для выхода.")

  try:
    while True:
      time.sleep(15)
  except KeyboardInterrupt:
    rpc.close()


if __name__ == "__main__":
  main()
