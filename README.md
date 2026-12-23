# QuoteLeaf · 报价叶

## 在 WorkBuddy 里试算一笔订单

点击下表技能名进入 WorkBuddy，或在技能市场搜索完整名称。先用免费比价工具核对供应商总价，再根据实际需求选择付费技能。以下价格以购买页为准，示例均为虚构数据。

| 业务问题 | 搜索名称 | 价格 | 可以直接输入的例子 |
|---|---|---:|---|
| 单价低的供应商一定便宜吗？ | [供应商比价与起订量核算](https://www.workbuddy.cn/share/asset?shareCode=llN87HQ9PFddXYKR9O4igL&sig=x3mMtxmFpIZdVTW0) | 免费 | 需230件，甲每件2元，50件整箱加30元运费，乙每件1.9元、300件起包邮，哪家省？ |
| 报价有多少让价空间？ | [报价叶 · 商家报价助手](https://www.workbuddy.cn/share/asset?shareCode=0PnxbLWmruarC1rMJfNGLO&sig=TpUcP7Kl11g053CY) | ¥19 | 印500张，每张0.12元，运费15元，客户只出90元，毛利率能到25%吗？ |
| 哪些商品停投后仍亏损？ | [商品亏损定位与广告保本测算](https://www.workbuddy.cn/share/asset?shareCode=hprPtLuMo23iGem8jsgsCU&sig=pybe1XawXG4pEp9v) | ¥29 | 销售850，退款100，货品360，物流120，手续费45，广告265。保本广告费是多少？ |
| 货款有多少花在超采上？ | [整箱补货与积压提醒](https://www.workbuddy.cn/share/asset?shareCode=H3Kp1LGRoz7J2JphzXEPdm&sig=YYiSPIV6Rp8PzT4q) | ¥19 | 日销5件，交期7天，安全3天，库存12件，在途5件，整箱12件，40件起订，买多少？ |

**核对答案**　甲省40元。印刷单毛利率约16.67%。保本广告费225元。补货48件，其中15件超过缺口。批量库存脚本需 Python 3，客户信息请先脱敏。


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
