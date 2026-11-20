import re
import difflib
from itunes_api import AppleRecommender


class SongRecommenderBot:

    def __init__(self):
        self.apple = AppleRecommender()

        # Common spelling corrections
        self.correct_words = {
            "rbindra songit": "rabindra sangeet",
            "rabindra sangit": "rabindra sangeet",
            "robindra sangeet": "rabindra sangeet",

            "arjit": "arijit singh",
            "arijeet": "arijit singh",

            "shreya ghosal": "shreya ghoshal",
            "sreya": "shreya ghoshal",

            "bolywood": "bollywood",
            "bollywood song": "bollywood songs"
        }

        # Exact searches used for fuzzy spelling correction
        self.common_searches = [
            "rabindra sangeet",
            "arijit singh",
            "shreya ghoshal",
            "atif aslam",
            "jubin nautiyal",
            "bollywood songs",
            "bengali songs",
            "happy songs",
            "sad songs",
            "romantic songs",
            "party songs",
            "workout songs",
            "soft songs",
            "fun songs",
            "relaxing songs",
            "chill songs",
            "fresh songs",
            "study songs",
            "focus songs",
            "motivational songs",
            "top hits"
        ]

        # Mood / keyword detection
        self.mood_keywords = {

            # Workout / Energy
            "workout": "workout songs",
            "gym": "workout songs",
            "exercise": "workout songs",
            "running": "workout songs",
            "run": "workout songs",
            "energetic": "energetic songs",
            "energy": "energetic songs",
            "power": "energetic songs",

            # Happy / Fun
            "happy": "happy songs",
            "happiness": "happy songs",
            "fun": "fun songs",
            "enjoy": "fun songs",
            "enjoyment": "fun songs",
            "joy": "happy songs",
            "cheerful": "happy songs",
            "excited": "happy songs",

            # Sad
            "sad": "sad songs",
            "sadness": "sad songs",
            "emotional": "emotional songs",
            "emotion": "emotional songs",
            "heartbreak": "heartbreak songs",
            "broken": "sad songs",
            "cry": "sad songs",

            # Romantic
            "romantic": "romantic songs",
            "romance": "romantic songs",
            "love": "romantic songs",
            "lovely": "romantic songs",
            "couple": "romantic songs",

            # Party / Dance
            "party": "party songs",
            "dance": "party songs",
            "dancing": "party songs",
            "dj": "party songs",
            "celebration": "party songs",

            # Soft / Calm
            "soft": "soft songs",
            "calm": "soft songs",
            "gentle": "soft songs",
            "slow": "soft songs",
            "soothing": "soft songs",
            "peaceful": "peaceful songs",

            # Relaxing / Chill
            "relax": "relaxing songs",
            "relaxing": "relaxing songs",
            "relaxed": "relaxing songs",
            "peace": "relaxing songs",
            "peaceful": "relaxing songs",
            "chill": "chill songs",
            "chilling": "chill songs",
            "lofi": "lofi songs",
            "lo-fi": "lofi songs",

            # Fresh / New
            "fresh": "fresh songs",
            "new": "new songs",
            "latest": "latest songs",
            "newest": "new songs",
            "recent": "new songs",

            # Study / Focus
            "study": "study songs",
            "studying": "study songs",
            "reading": "study songs",
            "focus": "focus songs",
            "concentration": "focus songs",
            "concentrate": "focus songs",

            # Motivation
            "motivation": "motivational songs",
            "motivational": "motivational songs",
            "inspiration": "motivational songs",
            "inspiring": "motivational songs",
            "inspire": "motivational songs",

            # Travel
            "travel": "travel songs",
            "travelling": "travel songs",
            "roadtrip": "road trip songs",
            "journey": "travel songs",

            # Morning
            "morning": "morning songs",
            "morningvibes": "morning songs",

            # Night
            "night": "night songs",
            "midnight": "night songs",

            # Bollywood / Bengali
            "bollywood": "bollywood songs",
            "bengali": "bengali songs",
            "bangla": "bengali songs"
        }

    # ---------------------------------------------------------
    # SPELLING CORRECTION
    # ---------------------------------------------------------

    def correct_spelling(self, text):

        text = text.strip().lower()

        # Exact correction
        if text in self.correct_words:
            return self.correct_words[text]

        # Fuzzy correction
        match = difflib.get_close_matches(
            text,
            self.common_searches,
            n=1,
            cutoff=0.75
        )

        if match:
            return match[0]

        return text

    # ---------------------------------------------------------
    # MOOD DETECTION
    # ---------------------------------------------------------

    def detect_mood(self, text):

        text = text.lower().strip()

        # Check complete phrases first
        for keyword, search_term in self.mood_keywords.items():

            if keyword in text:
                return search_term

        return None

    # ---------------------------------------------------------
    # ARTIST DETECTION
    # ---------------------------------------------------------

    def extract_artist(self, text):

        patterns = [
            r"songs by (.+)",
            r"songs of (.+)",
            r"music by (.+)",
            r"song by (.+)",
            r"artist (.+)"
        ]

        for pattern in patterns:

            match = re.search(pattern, text)

            if match:
                artist = match.group(1).strip()

                # Remove extra words
                artist = re.sub(
                    r"\b(song|songs|music)\b",
                    "",
                    artist
                ).strip()

                if artist:
                    return artist.title()

        return None

    # ---------------------------------------------------------
    # MAIN CHATBOT RESPONSE
    # ---------------------------------------------------------

    def get_response(self, message):

        text = message.strip().lower()

        # Empty message
        if text == "":
            return {
                "text": "Please type a song, artist, mood, or genre.",
                "songs": None
            }

        # Greeting
        if text in ["hello", "hi", "hey", "hii", "hiii"]:

            return {
                "text": "Hello! 🎵 Type any song, artist, mood, or genre.",
                "songs": None
            }

        # Goodbye
        if text in ["bye", "exit", "quit"]:

            return {
                "text": "Goodbye! 🎵 Enjoy your music.",
                "songs": None
            }

        # -----------------------------------------------------
        # IMPORTANT:
        # Detect mood BEFORE fuzzy spelling correction.
        #
        # This prevents:
        # workout song -> romantic songs
        # -----------------------------------------------------

        mood = self.detect_mood(text)

        if mood:

            # Top/trending handled separately
            if mood == "top hits":

                songs = self.apple.get_top_charts()

                return {
                    "text": "Here are top trending songs:",
                    "songs": songs
                }

            songs = self.apple.search_any_song(mood)

            if songs:

                return {
                    "text": f"Results for '{mood}':",
                    "songs": songs
                }

        # -----------------------------------------------------
        # SPELLING CORRECTION
        # -----------------------------------------------------

        corrected_text = self.correct_spelling(text)

        # -----------------------------------------------------
        # ARTIST SEARCH
        # -----------------------------------------------------

        artist = self.extract_artist(corrected_text)

        if artist:

            songs = self.apple.get_songs_by_artist(artist)

            return {
                "text": f"Top songs by {artist}:",
                "songs": songs
            }

        # -----------------------------------------------------
        # TOP / TRENDING
        # -----------------------------------------------------

        if (
            "top" in corrected_text
            or "trending" in corrected_text
            or "hits" in corrected_text
        ):

            songs = self.apple.get_top_charts()

            return {
                "text": "Here are top trending songs:",
                "songs": songs
            }

        # -----------------------------------------------------
        # NORMAL SONG / ARTIST / GENRE SEARCH
        # -----------------------------------------------------

        songs = self.apple.search_any_song(corrected_text)

        if songs:

            return {
                "text": f"Results for '{corrected_text}':",
                "songs": songs
            }

        # -----------------------------------------------------
        # NOTHING FOUND
        # -----------------------------------------------------

        return {
            "text": "No songs found. Try another song, artist, mood, or genre.",
            "songs": None
        }