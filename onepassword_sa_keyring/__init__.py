import sys
import os
import asyncio
from keyring import backend
from jaraco.classes import properties
from keyring.errors import PasswordDeleteError
from onepassword.client import Client

PRIORITY = 11

async def get_1pw_token(service):
    creds = one_pw_configured()
    if not creds:
        print("1Password service account token or OTP secret reference not configured.")
        return None

    client = await Client.authenticate(
        auth=creds.token,
        integration_name="My 1Password Integration",
        integration_version="v1.0.0",
    )
    value = await client.secrets.resolve(service)
    return value

class OnePasswordSaBackend(backend.KeyringBackend):

    @properties.classproperty
    @classmethod
    def priority(cls):
        return PRIORITY

    async def get_password(self, service, username):
        token = os.getenv("OP_SERVICE_ACCOUNT_TOKEN")

        # # Retrieves a secret from 1Password. Takes a secret reference as input and returns the secret to which it points.
        value = await get_1pw_token(service)
        print(value)
        return "value"

    def set_password(self, service, username, password):
        pass
        # _auth()
        # if _item_exists(service, username):
        #     pass
        # else:
        #     pass
        # if stderr:
        #     raise RuntimeError("Failed to set password: " + stderr)

    def delete_password(self, service, username):
        pass
        # if _item_exists(service, username):
        #     pass
        # else:
        #     e = sys.exc_info()[0]
        #     raise PasswordDeleteError(e)

    def get_otp(self, service, username):
        stderr = True
        if stderr:
            raise RuntimeError("Failed to get otp: " + stderr)
        else:
            return "stdout.strip()"

    def get_item(self, service):
        stderr = True
        if stderr:
            raise RuntimeError("Failed to get item: " + stderr)
        return "stdout.strip()"

    def get_credential(self, service, username=None):
        """
        Return a credential object stored in the active keyring. Unlike the calling keyring.get_credential, this method ignores the username argument.
        """
        stderr = True
        if stderr:
            raise RuntimeError("Failed to get item: " + stderr)
        return stdout.strip()