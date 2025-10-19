from pydantic import BaseModel
from typing import List
import datetime

class Metadata(BaseModel):
    job_id: int
    title: str
    album: str
    artist: List[str]
    album_artist: List[str]
    track: int
    total_track: int
    art_uri: str
    bpm: int
    publisher: List[str]
    lyrics: str
    genre: List[str]
    length: int
    language: str
    composer: List[str]
    mix_artist: List[str]
    disc: int
    total_disc: int
    date: datetime.datetime