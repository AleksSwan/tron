import starlette.status as st
from tronpy import AsyncTron

from app.utils.errors import raise_http_error

TRON_CLIENT = AsyncTron(network="nile")


async def fetch_tron_info(address: str) -> dict[str, float]:
    """
    Return a dictionary containing `bandwidth` and `energy` (both float)
    and `balance` (float) for the supplied address.
    If anything goes wrong we convert it to an HTTP 400 error.
    """
    try:
        balance: int = await TRON_CLIENT.get_account_balance(address)
        resources: dict[str, int] = await TRON_CLIENT.get_account_resource(address)
        return {
            "bandwidth": float(resources.get("freeNetLimit", 0)),
            "energy": float(resources.get("TotalEnergyLimit", 0)),
            "balance": float(balance),
        }
    except Exception as exc:  # tronpy throws generic Exception
        raise_http_error(
            st.HTTP_400_BAD_REQUEST,
            f"Failed to fetch data for {address!r}: {exc}",
        )
