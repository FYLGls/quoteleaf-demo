# QuoteLeaf · 报价叶

输入订单总成本和目标毛利率，算出达到目标的最低税前售价。使用 Python 3 标准库，本地运行，无需上传订单。

**[免费下载报价脚本](quote.py) · [查看三组商家案例](MERCHANT.md) · [到门成本案例 / Landed cost](LANDED-COST.md) · [反馈需求](https://github.com/FYLGls/quoteleaf-demo/issues)**

| 你想知道什么 | 示例结果 | 可用状态 |
|---|---|---|
| 成本 75 元，毛利率要达到 25%，最低报多少？ | 100 元 | 免费脚本，Python 3 |
| 一张订单分两笔收款又退了 10 元，到账齐了吗？ | 60 + 50 − 10 = 100 元 | 对账案例预览 |
| 缺 33 件，40 件起订，12 件一箱，怎么买？ | 买 48 件，多 15 件 | 补货案例预览 |
| 每箱能装 8 件，但限重只允许 5 件，12 件要几箱？ | 3 箱 | 装箱案例预览 |

**English** · Download the free Python 3 pricing script above. For a cost of 75 and a target gross margin of 25%, run `python quote.py 75 25`. The [merchant examples](MERCHANT.md) show sample output only. No payment or signup required.

## 试算

下载本仓库中的 [quote.py](quote.py)，在文件所在目录运行

```bash
python quote.py 75 25
```

结果为 **100.00 元**。印 500 张传单，每张 0.12 元，加 15 元运费，总成本 75 元。客户如果只愿付 90 元，毛利是 15 元，毛利率约 16.67%。

| 场景 | 总成本 | 目标毛利率 | 最低税前报价 |
| --- | ---: | ---: | ---: |
| 传单印刷 | 75 | 25% | 100.00 |
| 两人上门保洁 | 150 | 25% | 200.00 |

售价按总成本除以（1 − 毛利率）向上取整到分。请自行计入人工和其他成本。演示版不含收款、税务计算或订单存储。

## 反馈

可在 Issues 提交脱敏示例和期望结果。请勿上传真实客户资料。
