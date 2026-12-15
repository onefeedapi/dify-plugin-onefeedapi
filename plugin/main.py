from dify_plugin import Plugin, DifyPluginEnv

if __name__ == '__main__':
    Plugin(DifyPluginEnv(MAX_REQUEST_TIMEOUT=160)).run()
