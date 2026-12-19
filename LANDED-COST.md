# 供应商单价便宜，为什么到门反而更贵？
## Landed-cost comparison: a worked example for 100 custom tote bags

供应商报价别只看单价。先让两份报价对应同一款、同一数量、同一目的地，再比较到门总成本和到货日。下面全是虚构数字，不是现价或供应商报价。

| 同一批 100 件、同一目的地 | 报价 A | 报价 B |
|---|---:|---:|
| 商品 | £110 | £150 |
| 制版和印刷另收 | £20 | £0，已含 |
| 到门运输 | £52 | £25 |
| 其他不可收回费用（示例） | £8 | £5 |
| **到门总成本** | **£190** | **£180** |
| 到门单件成本 | £1.90 | £1.80 |
| 确认稿件后到门（示例） | 18 个工作日 | 9 个工作日 |

如果这批货的税前销售额是 **£240**，目标毛利率是 **25%**，可接受的到门成本上限就是 **£180**。A 的毛利率约 20.8%，B 是 25%。如果另有包装、送给客户的运费或订单直接成本，也要从这个 £180 预算里扣掉。报价未写明的费用留作待确认，不填 0。

**发询价前锁定这几项：** 克重（g/m²）、尺寸及底宽、印刷面数与色数、每个图案的起订量、完整目的地和到货截止日。请对方注明哪些费用已含、谁负责清关，以及交期是出厂还是到门。能否收回的税额要按实际情况单列，不从这份示例推断。

**English.** Quote A starts £40 below B on goods, but costs £10 more by delivery. At £240 in net sales and a 25% gross-margin target, the cap is £180 before any additional order costs. To compare quotes, match the fabric weight, dimensions, artwork, quantity, delivery destination, and latest arrival date. Separate unknown charges and confirm who handles customs. All inputs above are fictional.

用 [QuoteLeaf 本地脚本](quote.py) 也可以反过来试算：`python quote.py 190 25` 给出达到 25% 毛利的最低税前售价 £253.34。脚本不自动计算运费、税费或清关费用。

有不同的费用项或组合发货场景？欢迎在 [项目 Issues](https://github.com/FYLGls/quoteleaf-demo/issues) 留下虚构或脱敏例子。不要提交真实报价单、客户信息或收货地址。
