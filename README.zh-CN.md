# Dify 小红书搜索、抖音热榜与公众号文章工作流

[视频号时间轴 · 星图报价 · 蒲公英成本 / Three importable Dify workflows](workflows/README.md) · [Download YML](https://github.com/onefeedapi/dify-plugin-onefeedapi/releases/tag/research-workflows-v1)

[Dify Marketplace](https://marketplace.dify.ai/plugin/onefeedapi/onefeedapi) · [WeChat](workflows/wechat-reading-list.yml) · [RedNote FAQ](workflows/rednote-faq.yml) · [MCP setup](https://onefeedapi.com/integrations/dify/?utm_source=github&utm_medium=referral&utm_campaign=dify-plugin-onefeedapi)

[English](README.en.md) · [OneFeedAPI](README.md)

选题流程先取一页笔记，把标题和链接交给人工筛选。热榜用于发现话题，公众号目录用于追溯文章来源。分支分别保留原始编号，防止不同平台恰好同名的内容被合并。

## 示例与结果核对

在插件中先用 describe_api，下面是三个查询场景的模拟参数和返回节选。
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

## 相关接口与参数

- [小红书笔记搜索](https://onefeedapi.com/zh/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=dify-plugin-onefeedapi&utm_content=reference_zh)
- [抖音热榜](https://onefeedapi.com/zh/apis/douyin/trends/list/?utm_source=github&utm_medium=referral&utm_campaign=dify-plugin-onefeedapi&utm_content=reference_zh)
- [微信公众号文章列表](https://onefeedapi.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=dify-plugin-onefeedapi&utm_content=reference_zh)

仅使用已授权的公开数据。样例中的记录是虚构的。实时请求可能计费，翻页前请查看单次费用并设置预算。

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=dify-plugin-onefeedapi&utm_content=guide_zh&capability=douyin.trends.list) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=dify-plugin-onefeedapi&utm_content=guide_zh)
