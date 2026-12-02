"""qhistory common base64 module"""

import base64


def base64_write(destination_path: str, encoded_bytes: bytes, mode: str = "wb") -> None:
    """_summary_

    Args:
        destination_path (str): _description_
        encoded_bytes (bytes): _description_
        mode (str, optional): _description_. Defaults to "wb".
    """

    b = base64.decodebytes(encoded_bytes)

    with open(destination_path, "wb") as f:
        f.write(b)
