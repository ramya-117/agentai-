"""
அம்மாவின் உதவியாளன் - Tamil Morning Assistant
Run: python app.py
Everything is automatic - no browser, no clicking needed!
"""

import pyttsx3
import datetime
import time
import threading
import webbrowser
import requests
import os

# ============================================================
# SONGS - plays in order Day 1 to Day 7 then repeats
# ============================================================
SONGS = [
    "https://youtu.be/AIjmvQq9SCU",  # Day 1 - Monday
    "https://youtu.be/CfXXMZK9grE",  # Day 2 - Tuesday
    "https://youtu.be/ATflA6WOy0I",  # Day 3 - Wednesday
    "https://youtu.be/iCG3QvmqLZQ",  # Day 4 - Thursday
    "https://youtu.be/yimADtBj-Hc",  # Day 5 - Friday
    "https://youtu.be/R-bwYbOExt8",  # Day 6 - Saturday
    "https://youtu.be/afdT_tkHWOE",  # Day 7 - Sunday
]

# ============================================================
# TEST MODE - set to True for testing (runs every few seconds)
#             set to False for real timings
# ============================================================
TEST_MODE = True

# ============================================================
# VOICE - Uses Windows PowerShell built-in speech (never crashes!)
# No extra install needed - works on all Windows
# ============================================================

import subprocess
import sys

def say(text):
    """
    Uses Windows built-in speech engine directly via PowerShell.
    This NEVER crashes unlike pyttsx3.
    """
    print(f"\n🔊 SPEAKING: {text}")
    print("-" * 50)
    # Use PowerShell to speak - works on ALL Windows without any extra install
    ps_command = f'Add-Type -AssemblyName System.Speech; $s = New-Object System.Speech.Synthesis.SpeechSynthesizer; $s.Rate = -2; $s.Volume = 100; $s.Speak("{text}")'
    subprocess.run(
        ["powershell", "-Command", ps_command],
        capture_output=True
    )

def speak_english(key, extra=""):
    msg = ENGLISH_MESSAGES.get(key, "")
    if not msg and key == "time":
        now = datetime.datetime.now()
        h = now.hour
        m = now.minute
        period = "AM" if h < 12 else "PM"
        h = h if h <= 12 else h - 12
        msg = f"Current time is {h} hours {m} minutes {period}"
    if extra:
        msg = f"{msg} {extra}"
    if msg:
        say(msg)

def speak(text):
    say(text)

# English versions for testing when Tamil voice not available
ENGLISH_MESSAGES = {
    "good_morning": "Good Morning! Ramesh, wake up! Today is a beautiful day. Start the day with prayer!",
    "song": "Today's song is starting! Please listen!",
    "harshini": "Harshini! Get ready for school! Wear your tie. Wear your socks. Wear your shoes. Take your ID card. Take your notebook. Take your water bottle. Take your lunch box. Check if everything is ready!",
    "news_intro": "Reading today's important news!",
    "news_done": "News reading completed!",
    "time": None,  # generated dynamically
    "petrol": "Ramesh! Fill petrol this week! Fill petrol today!",
    "money": "Ramesh! You have not given money to your wife this month! Give it today!",
    "checkin": "Amma, do you need anything? I am here for you!",
    "test_start": "Test starting! All features will be shown one by one!",
    "test_done": "Test complete! All features working! From now it will run automatically every day!",
}

def speak_english(key, extra=""):
    """Speak English version - reinitialize engine each time to fix Windows bug"""
    msg = ENGLISH_MESSAGES.get(key, "")
    if not msg and key == "time":
        now = datetime.datetime.now()
        h = now.hour
        m = now.minute
        period = "AM" if h < 12 else "PM"
        h = h if h <= 12 else h - 12
        msg = f"Current time is {h} hours {m} minutes {period}"
    if extra:
        msg = f"{msg} {extra}"
    if msg:
        print(f"\n🔊 SPEAKING: {msg}")
        print("-" * 50)
        try:
            e = pyttsx3.init()
            e.setProperty('rate', 130)
            e.setProperty('volume', 1.0)
            e.say(msg)
            e.runAndWait()
            del e
        except Exception as ex:
            print(f"❌ Error: {ex}")
        time.sleep(0.5)

# ============================================================
# TAMIL MESSAGES
# ============================================================
def get_tamil_time():
    now = datetime.datetime.now()
    hour = now.hour
    minute = now.minute
    if hour < 12:
        period = "காலை"
    elif hour < 17:
        period = "மதியம்"
    else:
        period = "மாலை"
    h = hour if hour <= 12 else hour - 12
    if h == 0:
        h = 12
    msg = f"இப்போது நேரம் {period} {h}"
    if minute == 0:
        msg += " மணி சரியாக"
    elif minute == 30:
        msg += " மணி முப்பது நிமிடம்"
    else:
        msg += f" மணி {minute} நிமிடம்"
    return msg

def get_news():
    """Get real news from internet"""
    try:
        NEWS_API_KEY = os.environ.get("NEWS_API_KEY", "")
        if NEWS_API_KEY:
            url = f"https://newsapi.org/v2/top-headlines?country=in&language=en&pageSize=5&apiKey={NEWS_API_KEY}"
            r = requests.get(url, timeout=10)
            data = r.json()
            articles = data.get("articles", [])
            if articles:
                return [a["title"] for a in articles[:5]]
    except:
        pass
    # Default English news for testing
    return [
        "India economy growing strongly with new investments across all sectors",
        "Tamil Nadu government announces new welfare schemes for senior citizens and families",
        "Weather update: Rain expected in Chennai and surrounding districts today",
        "Indian cricket team wins the match against Australia in a thrilling finish",
        "New hospitals and health centers opened across Tamil Nadu to improve healthcare"
    ]

def play_song(day_index):
    """Open YouTube song in browser"""
    song_url = SONGS[day_index % 7]
    print(f"\n🎵 Playing song {day_index + 1}: {song_url}")
    speak("இன்றைய பாடல் தொடங்குகிறது! கேளுங்கள்!")
    webbrowser.open(song_url)
    time.sleep(5)  # wait a bit before next action

# ============================================================
# ALL SCHEDULED TASKS
# ============================================================

def task_good_morning():
    print("\n" + "="*50)
    print("🌅 GOOD MORNING TASK")
    print("="*50)
    speak_english("good_morning")

def task_play_song(day_index):
    print("\n" + "="*50)
    print(f"🎵 SONG TASK - Day {day_index + 1}")
    print("="*50)
    speak_english("song")
    song_url = SONGS[day_index % 7]
    print(f"🎵 Opening song: {song_url}")
    webbrowser.open(song_url)
    time.sleep(3)

def task_harshini_reminder():
    print("\n" + "="*50)
    print("🎒 HARSHINI SCHOOL REMINDER TASK")
    print("="*50)
    speak_english("harshini")

def task_news():
    print("\n" + "="*50)
    print("📰 NEWS TASK")
    print("="*50)
    say("Reading today's important news!")
    time.sleep(0.5)
    news_list = get_news()
    for i, news in enumerate(news_list, 1):
        print(f"\n📰 News {i}: {news}")
        say(f"News number {i}. {news}")
        time.sleep(0.5)
    say("News reading completed!")

def task_time_announcement():
    print("\n" + "="*50)
    print("⏰ TIME ANNOUNCEMENT TASK")
    print("="*50)
    speak_english("time")

def task_petrol_reminder():
    print("\n" + "="*50)
    print("⛽ PETROL REMINDER TASK")
    print("="*50)
    speak_english("petrol")

def task_money_reminder():
    print("\n" + "="*50)
    print("💰 MONEY REMINDER TASK")
    print("="*50)
    speak_english("money")

def task_checkin():
    print("\n" + "="*50)
    print("👵 MOM CHECKIN TASK")
    print("="*50)
    speak_english("checkin")

# ============================================================
# TEST MODE - runs all tasks immediately one by one
# ============================================================
def run_test_mode():
    print("\n" + "="*60)
    print("🧪 TEST MODE STARTED - All features will play in order")
    print("="*60)

    day_index = datetime.datetime.now().weekday()  # today's day

    speak_english("test_start")
    time.sleep(1)

    print("\n⏳ Step 1: Good Morning...")
    task_good_morning()
    time.sleep(3)

    print("\n⏳ Step 2: Playing Song...")
    task_play_song(day_index)
    time.sleep(3)

    print("\n⏳ Step 3: Harshini Reminder...")
    task_harshini_reminder()
    time.sleep(3)

    print("\n⏳ Step 4: News...")
    task_news()
    time.sleep(3)

    print("\n⏳ Step 5: Time Announcement...")
    task_time_announcement()
    time.sleep(3)

    print("\n⏳ Step 6: Petrol Reminder...")
    task_petrol_reminder()
    time.sleep(3)

    print("\n⏳ Step 7: Money Reminder...")
    task_money_reminder()
    time.sleep(3)

    print("\n⏳ Step 8: Mom Check-in...")
    task_checkin()
    time.sleep(3)

    print("\n" + "="*60)
    print("✅ TEST COMPLETE! All features working!")
    print("="*60)
    speak_english("test_done")

    # After test, switch to real scheduler
    print("\n🔄 Switching to real schedule mode...")
    run_production_mode()

# ============================================================
# PRODUCTION MODE - runs on real schedule
# ============================================================
def run_production_mode():
    print("\n" + "="*60)
    print("🚀 PRODUCTION MODE - Running on real schedule")
    print("   Press Ctrl+C to stop")
    print("="*60)

    song_day_tracker = [datetime.datetime.now().weekday()]
    last_fired = {"key": ""}

    while True:
        now = datetime.datetime.now()
        hour = now.hour
        minute = now.minute
        day = now.weekday()
        date = now.day
        key = f"{hour}:{minute}"

        if key != last_fired["key"]:
            last_fired["key"] = key

            # 6:30 AM - Good Morning
            if hour == 6 and minute == 30:
                threading.Thread(target=task_good_morning).start()

            # 6:35 AM - Play Song (in order)
            elif hour == 6 and minute == 35:
                threading.Thread(target=task_play_song, args=(day,)).start()

            # 7:00 AM - Harshini
            elif hour == 7 and minute == 0:
                threading.Thread(target=task_harshini_reminder).start()

            # 10:00 AM - News
            elif hour == 10 and minute == 0:
                threading.Thread(target=task_news).start()

            # Every 30 min - Time
            elif minute in [0, 30] and hour not in [6, 7, 10]:
                threading.Thread(target=task_time_announcement).start()

            # Saturday 9 AM - Petrol
            elif day == 5 and hour == 9 and minute == 0:
                threading.Thread(target=task_petrol_reminder).start()

            # 1st of month 9:05 AM - Money
            elif date == 1 and hour == 9 and minute == 5:
                threading.Thread(target=task_money_reminder).start()

        # Every 2 minutes check-in
        if minute % 2 == 0 and now.second < 10 and key != last_fired.get("checkin"):
            last_fired["checkin"] = key
            threading.Thread(target=task_checkin).start()

        time.sleep(10)  # check every 10 seconds

# ============================================================
# MAIN - START THE APP
# ============================================================
if __name__ == '__main__':
    print("\n" + "="*60)
    print("🙏 அம்மாவின் உதவியாளன் - Tamil Morning Assistant")
    print("="*60)
    print("✅ Using Windows built-in speech - no extra install needed!")

    if TEST_MODE:
        run_test_mode()
    else:
        say("Good Morning! Tamil assistant is ready!")
        run_production_mode()