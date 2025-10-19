import asyncio
from yt_dlp import YoutubeDL

class YtDlpLogger():

    def debug(self, msg):
        pass

    def warning(self, msg):
        pass

    def error(self, msg):
        print(msg)

class Extractor():

    def __init__(self):
        self.ydl_opts = {
            "format": "bestaudio",
            "logger": YtDlpLogger()
        }
        self.ydl = YoutubeDL(self.ydl_opts)

    async def extract_info_from_url(self, uri: str) -> list:
        # TODO : add spotify support
        response = await asyncio.to_thread(
            self.ydl.extract_info,
            uri,
            download=False
        )
        if not "entries" in response:
            return [response]

        results = []
        for entry in response["entries"]:
            results.append(entry)

        return results
    