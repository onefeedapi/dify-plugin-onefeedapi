from dify_plugin import Tool
from onefeed_client import execute


class OneFeedTool(Tool):
    def _invoke(self, tool_parameters):
        data = execute('fetch_page', tool_parameters, self.runtime.credentials.get('api_key'))
        yield self.create_json_message(data)
