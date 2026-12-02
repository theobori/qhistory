"""statistics input counters module"""

from pydantic import BaseModel, PositiveInt


class InputsCounters(BaseModel):
    """This models represents Quake 1 inputs counters produced by my vkQuake fork."""

    jump: PositiveInt
    forward: PositiveInt
    moveleft: PositiveInt
    moveright: PositiveInt
    back: PositiveInt
    attack: PositiveInt
