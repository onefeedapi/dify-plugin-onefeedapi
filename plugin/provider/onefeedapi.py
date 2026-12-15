from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError
from onefeed_client import send


class OneFeedProvider(ToolProvider):
    def _validate_credentials(self, credentials):
        try:
            send('account', {}, credentials['api_key'])
        except Exception:
            raise ToolProviderCredentialValidationError('Unable to verify OneFeedAPI key') from None
