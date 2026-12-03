"""statistics input counters module"""

from pydantic import BaseModel, NonNegativeInt


class InputsCounters(BaseModel):
    """This models represents Quake 1 inputs counters produced by my vkQuake fork."""

    jump: NonNegativeInt
    forward: NonNegativeInt
    moveleft: NonNegativeInt
    moveright: NonNegativeInt
    back: NonNegativeInt
    attack: NonNegativeInt
