"""quake skill module"""


def skill_to_str(skill: int, titlelize: bool = False) -> str:
    """Returns a Quake 1 skill numeric value as string name.

    Args:
        skill (int): The skill value.
        titlelize (bool, optional): If true, the return value will be titlelized. Defaults to False.

    Raises:
        ValueError: Occurs if the skill value is negative.

    Returns:
        str: The skill value as a string name.
    """

    ans: str

    match skill:
        case 0:
            ans = "easy"
        case 1:
            ans = "normal"
        case 2:
            ans = "hard"
        case 3:
            ans = "nightmare"
        case _:
            if skill < 0:
                raise ValueError(f"The Quake skill {skill} should not be negative.")

            # I tolerate this
            if skill > 3:
                ans = "nightmare"

    if titlelize:
        ans = ans.title()

    return ans
