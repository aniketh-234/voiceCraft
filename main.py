import eel
from BACKEND.features import playAssistantSound

eel.init("FRONTEND")

playAssistantSound()

eel.start(
    "index.html",
    mode="chrome",
    host="localhost",
    port=8080,
    block=True
)
