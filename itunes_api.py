import requests


class AppleRecommender:

    def __init__(self):
        self.base_url = "https://itunes.apple.com/search"

    def _fetch_songs(self, term, limit=10):
        try:
            params = {
                "term": term,
                "media": "music",
                "entity": "song",
                "limit": limit
            }

            response = requests.get(self.base_url, params=params)
            data = response.json()

            songs = []

            for item in data.get("results", []):
                artwork = item.get("artworkUrl100", "")

                if artwork:
                    artwork = artwork.replace("100x100", "300x300")

                songs.append({
                    "name": item.get("trackName", "Unknown"),
                    "artist": item.get("artistName", "Unknown"),
                    "album": item.get("collectionName", "Unknown"),
                    "url": item.get("trackViewUrl", "#"),
                    "preview": item.get("previewUrl", ""),
                    "artwork": artwork,
                    "genre": item.get("primaryGenreName", "Music")
                })

            return songs

        except Exception as e:
            print("Error:", e)
            return []

    def search_any_song(self, query):
        return self._fetch_songs(query)

    def get_songs_by_artist(self, artist_name):
        return self._fetch_songs(artist_name)

    def get_top_charts(self):
        return self._fetch_songs("top hits")