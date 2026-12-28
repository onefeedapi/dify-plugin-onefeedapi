# OneFeedAPI · Dify workflows for saved data

Download one YML file from the release assets. In Dify Studio choose **Import DSL**, upload the file and run once with the input blank. Look for `demo=true` in the report. Replace the sample with a small redacted JSON export. These workflows contain no model or HTTP nodes. Dify processes your input on the instance you use. Never paste keys, job tokens or personal data.

在 Dify 工作室导入单个 YML 文件，留空试跑。输入脱敏 JSON 后，确认报告中 `demo` 为 false。三个工作流只处理已有数据，不会请求实时转写或查询达人。使用托管版时，输入会传到所用的 Dify 实例。

### channels-transcript.yml · WeChat Channels / 视频号

A clip crossing the minute boundary from 59.80 to 61.25 seconds lasts 1,450 ms. Use seconds in the input. Processing jobs only return a wait hint. Keep the original job in your own client.

输入单位为秒。只有正文时保留原文，不推算时间戳。处理中请回原客户端查看任务，勿重复提交。
```json
{"segments":[{"start":59.8,"end":61.25,"text":"下一段"}]}
```
[Transcript skill](https://github.com/onefeedapi/skills/tree/main/wechat-channels-transcript)

### xingtu-budget.yml · Douyin Xingtu / 星图

Add budget, currency and an exact deliverable name to your saved rate card. A cheaper photo quote cannot cover a video brief. The video below exceeds budget by CNY 400.

在顶层补充预算、币种和合作形式。未报价需要询价，关闭合作的项目即使便宜也不能直接采用。
```json
{"budget":5000,"currency":"CNY","deliverable":"视频","data":{"item":{"currency":"CNY","rates":[{"name":"图文","amount":3200},{"name":"视频","amount":5400,"open":true}]}}}
```
[Rate card skill](https://github.com/onefeedapi/skills/tree/main/xingtu-rate-card)

### pgy-cost-history.yml · RedNote Pugongying / 蒲公英

Keep one creator, time window and campaign type per input. CPM moving from 80 to 100 is a 25% increase. A zero baseline leaves the percentage undefined.

只对比同一达人的同一投放口径。日期可以乱序，同一天出现两个不同值需先核对。历史成本不能直接当成当前合同报价。
```json
{"metric":"cpm","currency":"CNY","points":[{"date":"2026-06-02","cpm":100},{"date":"2026-06-01","cpm":80}]}
```
[Cost history skill](https://github.com/onefeedapi/skills/tree/main/pgy-cost-trend)
