from fastapi import HTTPException


def raise_http_error(code: int, detail: str) -> None:
    """
    Raise an ``HTTPException`` with the given status code and message.
    """
    raise HTTPException(status_code=code, detail=detail)
