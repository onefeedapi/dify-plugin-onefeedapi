# Search RedNote, read Douyin trends and list WeChat articles in Dify

[视频号时间轴 · 星图报价 · 蒲公英成本 / Three importable Dify workflows](workflows/README.md) · [Download YML](https://github.com/onefeedapi/dify-plugin-onefeedapi/releases/tag/research-workflows-v1)

[Dify Marketplace](https://marketplace.dify.ai/plugin/onefeedapi/onefeedapi) · [WeChat](workflows/wechat-reading-list.yml) · [RedNote FAQ](workflows/rednote-faq.yml) · [MCP setup](https://onefeedapi.com/integrations/dify/?utm_source=github&utm_medium=referral&utm_campaign=dify-plugin-onefeedapi)

[简体中文](README.zh-CN.md) · [OneFeedAPI](README.md)

Send a page of note titles and links to a reviewer. Use the trends branch to discover topics and the article list to trace sources. Keep platform and ID together when merging branches, since unrelated posts can share a title.

## Try the example and check the result

Use describe_api first. These three tasks show fictional inputs and response excerpts.
```json
[
  {
    "params": {
      "query": "咖啡"
    },
    "items": [
      {
        "id": "n1",
        "title": "手冲入门"
      }
    ]
  },
  {
    "params": {
      "board": "hot_search"
    },
    "items": [
      {
        "title": "城市骑行"
      }
    ]
  },
  {
    "params": {
      "id": "account-1",
      "tab": "articles"
    },
    "items": [
      {
        "id": "a1",
        "title": "周报"
      }
    ]
  }
]
```

## Endpoint reference

- [Xiaohongshu note search](https://onefeedapi.com/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=dify-plugin-onefeedapi&utm_content=reference_en)
- [Douyin hot search board](https://onefeedapi.com/apis/douyin/trends/list/?utm_source=github&utm_medium=referral&utm_campaign=dify-plugin-onefeedapi&utm_content=reference_en)
- [WeChat Official Account articles](https://onefeedapi.com/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=dify-plugin-onefeedapi&utm_content=reference_en)

Use only public data you are authorized to process. Sample records are fictional. Live calls may incur charges. Review the price and set a budget before requesting another page.

[Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=dify-plugin-onefeedapi&utm_content=guide_en&capability=douyin.trends.list) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=dify-plugin-onefeedapi&utm_content=guide_en)
