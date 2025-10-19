from enum import Enum

class WorkflowStatus(Enum):
    Created = 0
    Processing = 1
    Done = 2
    Failed = 3