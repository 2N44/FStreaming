from enum import Enum

class JobStatus(Enum):
    Created = 0
    Processing = 1
    Waiting = 2
    Downloaded = 3
    Done = 4
    Failed = 5