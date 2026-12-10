"""An account lookup cache that does not keep accounts alive."""

import weakref

from dashboard.base_account import BaseAccount


class AccountCache:
    """Maps account ids to accounts through weak references."""

    def __init__(self) -> None:
        self._cache: weakref.WeakValueDictionary[str, BaseAccount] = (
            weakref.WeakValueDictionary()
        )

    def get(self, account_id: str) -> BaseAccount | None:
        return self._cache.get(account_id)

    def put(self, account: BaseAccount) -> None:
        self._cache[account.id] = account
