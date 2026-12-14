from gtts import gTTS

text = "Hello"


voice= gTTS(text=text,lang="en")

voice.save("voice.mp3")


print("audio saved successfully")
