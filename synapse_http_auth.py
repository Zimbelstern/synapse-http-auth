from typing import Awaitable, Callable, Optional, Tuple

import httpx
import synapse
from synapse import module_api

class HttpAuthProvider:
    def __init__(self, config: dict, api: module_api):

        self.api = api

        api.register_password_auth_provider_callbacks(
            auth_checkers = {
                ("m.login.password", ("password",)): self.http_check,
            }
        )

        self.url = config.get("http_url")


    async def http_check(
        self,
        username: str,
        login_type: str,
        login_dict: "synapse.module_api.JsonDict",
    ) -> Optional[
        Tuple[
            str,
            Optional[Callable[["synapse.module_api.LoginResponse"], Awaitable[None]]],
        ]
    ]:

        if login_type != "m.login.password":
            return None

        data = { "user": username.split(":", 1)[0][1:], "pass": login_dict.get("password") }

        try:
            with httpx.Client(timeout=10.0) as client:
                resp = client.post(self.url, data=data)
                resp.raise_for_status()
                answer = resp.text

        except (httpx.RequestError, httpx.HTTPStatusError):
            return None

        if answer == "true":
            return (self.api.get_qualified_user_id(username), None)

        return None
