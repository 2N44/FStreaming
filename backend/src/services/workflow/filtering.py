import re

class Filter():

    def _clean_title(self, title: str) -> str:
        """
            Delete certain word patern to obtain better genius result
        """

        #delete what is in parenthesis/bracket

        title = re.sub(r"\(.*\)|\[.*\]", "", title)

        #delete featuring

        if " ft." in title.lower():

            featuring_position = title.find(" ft.")
            title = title[0:featuring_position]

        if " feat" in title.lower():

            featuring_position = title.find(" feat")
            title = title[0:featuring_position]

        return title

    def filter_response(self, response: dict) -> dict:
        """
            Filter response so that only needed data is kept
        """

        filtered_response = dict((key, response[key]) for key in ("title", "artist", "uploader") if key in response)
        cleaned_title = self._clean_title(response["title"])

        if "soundcloud" in response["webpage_url"]:
            filtered_response["search_term"] = f"{response["title"]} - {response["uploader"]}"

        elif (not " - " in cleaned_title) and "artist" in response:
            artist = response["artist"].split(",")[0]
            filtered_response["search_term"] = f"{cleaned_title} - {artist}"

        else:
            filtered_response["search_term"] = cleaned_title

        audio_formats = [f for f in response["formats"] if f.get("acodec") != "none"]
        filtered_response["format"] = max(audio_formats, key=lambda f: f.get("abr") or 0)

        return filtered_response

    def filter_responses(self, responses: list) -> list:
        return [self.filter_response(resp) for resp in responses]
        