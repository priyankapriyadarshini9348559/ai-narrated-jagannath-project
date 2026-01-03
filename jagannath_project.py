import cv2
import pygame
from gtts import gTTS
import time
import os

# ===============================
# TEMPLE STORY
# ===============================
story_text = """
Long ago, in the sacred city of Puri, there stood a temple so divine
that even the winds whispered its name.
This was the Jagannath Temple, home to Lord Jagannath,
the Lord of the Universe.

Legends say a hidden chamber lies deep within the temple.
Only chosen priests may enter, and mysterious lights glow within.

During Rath Yatra, devotees believe the deities move on their own.
The temple is not stone—it is living faith.
"""

# ===============================
# DASIA BAURI STORY
# ===============================
dasia_story = [
    ("Long ago, near the holy city of Puri, lived a simple devotee named Dasia Bauri.",
     "ପୁରୀ ନିକଟରେ ଦାସିଆ ବାଉରୀ ନାମକ ଏକ ସରଳ ଭକ୍ତ ବସୁଥିଲେ।"),

    ("Dasia was poor, but his heart was rich with devotion.",
     "ଦାସିଆ ଗରିବ ଥିଲେ, କିନ୍ତୁ ତାଙ୍କ ହୃଦୟ ଭକ୍ତିରେ ପୂର୍ଣ୍ଣ ଥିଲା।"),

    ("Every day he chanted one name — Jai Jagannath.",
     "ସେ ପ୍ରତିଦିନ ‘ଜୟ ଜଗନ୍ନାଥ’ ଜପ କରୁଥିଲେ।"),

    ("One day he wished to see Lord Jagannath in the temple.",
     "ଗୋଟିଏ ଦିନ ସେ ମହାପ୍ରଭୁଙ୍କୁ ଦେଖିବାକୁ ଚାହିଲେ।"),

    ("But the temple doors were closed.",
     "କିନ୍ତୁ ମନ୍ଦିର ଦ୍ୱାର ବନ୍ଦ ଥିଲା।"),

    ("The Lord said, I see the heart, not caste or wealth.",
     "ପ୍ରଭୁ କହିଲେ — ମୁଁ ଜାତି ବା ଧନ ନୁହେଁ, ହୃଦୟ ଦେଖେ।"),

    ("Lord Jagannath belongs to everyone.",
     "ଜଗନ୍ନାଥ ସମସ୍ତଙ୍କର।")
]

# ===============================
# GENERATE AUDIO FILES
# ===============================
if not os.path.exists("story.mp3"):
    gTTS(story_text, lang="en").save("story.mp3")

if not os.path.exists("dasia_en.mp3"):
    gTTS(" ".join(e for e, o in dasia_story), lang="en").save("dasia_en.mp3")

# ===============================
# INITIALIZE AUDIO
# ===============================
pygame.mixer.init()
story_audio = pygame.mixer.Sound("story.mp3")
dasia_audio = pygame.mixer.Sound("dasia_en.mp3")

# ===============================
# LOAD IMAGES
# ===============================
temple_img = cv2.imread("images.jpg")
if temple_img is None:
    raise FileNotFoundError("images.jpg not found")
temple_img = cv2.resize(temple_img, (900, 600))

# ===============================
# VIDEO WRITER
# ===============================
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
video = cv2.VideoWriter("Jagannath_Divine_Story.mp4", fourcc, 25, (900, 600))

# ===============================
# SHOW TEMPLE STORY WITH AUDIO
# ===============================
story_audio.play()
start_time = time.time()
lines = [l.strip() for l in story_text.split("\n") if l.strip()]
line_index = 0

while pygame.mixer.get_busy():
    frame = temple_img.copy()
    if line_index < len(lines):
        cv2.putText(frame, lines[line_index], (40, 550),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.75, (255, 255, 255), 2)
        # advance line every 3 seconds
        if int(time.time() - start_time) % 3 == 0:
            line_index += 1
    video.write(frame)
    cv2.imshow("Jagannath Divine Story", frame)
    if cv2.waitKey(40) & 0xFF == 27:
        break

# ===============================
# SHOW 3 MURTIS (SILENT)
# ===============================
def show_god(image_path, title, description, duration=4):
    img = cv2.imread(image_path)
    if img is None:
        print(f"{image_path} not found!")
        return
    img = cv2.resize(img, (900, 600))
    start = time.time()
    while time.time() - start < duration:
        frame = img.copy()
        cv2.putText(frame, title, (40, 80), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 3)
        cv2.putText(frame, description, (40, 140), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (230, 230, 230), 2)
        video.write(frame)
        cv2.imshow("Jagannath Divine Story", frame)
        if cv2.waitKey(40) & 0xFF == 27:
            break

show_god("lord_jagnnath.jpg", "Lord Jagannath", "The Lord of the Universe")
show_god("balabhdra.jpg", "Lord Balabhadra", "Symbol of strength and protection")
show_god("subhadra.jpg", "Goddess Subhadra", "Symbol of love and harmony")

# ===============================
# DASIA BAURI STORY
# ===============================
img = cv2.imread("images.jpg")
img = cv2.resize(img, (900, 600))
dasia_audio.play()

for eng, odi in dasia_story:
    start = time.time()
    while time.time() - start < 3:
        frame = img.copy()
        cv2.putText(frame, eng, (40, 470), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, odi, (40, 520), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (200, 255, 200), 2)
        video.write(frame)
        cv2.imshow("Jagannath Divine Story", frame)
        if cv2.waitKey(40) & 0xFF == 27:
            break

# WAIT until Dasia story audio finishes
while pygame.mixer.get_busy():
    time.sleep(0.1)

# ===============================
# CLEANUP
# ===============================
video.release()
cv2.destroyAllWindows()
pygame.mixer.stop()

print("✅ VIDEO CREATED: Jagannath_Divine_Story.mp4")
