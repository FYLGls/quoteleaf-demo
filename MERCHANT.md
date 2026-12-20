# 商家工具试算案例 · Merchant Tools

以下是虚构数据的本地测试结果。欢迎在 Issues 提交希望支持的列名和计算场景，请勿提交客户订单、联系方式或账单。

| 工具 | 输入 | 输出 |
|---|---|---|
| 多笔回款核对 | 应收100元，到账60元、50元，退款10元 | 差额0元。重复流水会单独标记 |
| 整箱补货 | 日销5件，覆盖10天，库存12件，在途5件，40件起订，12件一箱 | 缺33件，采购48件，超采15件 |
| 纸箱选型 | 几何容量8件，限重后每箱5件，共12件 | 需3箱，余3个件位 |

三个工具均在本地处理 CSV。装箱仅比较单一朝向的网格摆放。以下为工作流参考，项目之间无从属关系。

## order-gap

https://github.com/aswinkarthik/csvdiff

```jsonl
{"id": "001", "status": "ok", "gap": "0"}
{"id": "002", "status": "gap", "gap": "-5"}
{"id": "003", "status": "missing_paid", "gap": "-22"}
{"id": "004", "status": "duplicate", "gap": null}
{"id": "005", "status": "missing_due", "gap": "8"}

```

## stock-round

https://github.com/inventree/InvenTree

```jsonl
{"sku": "A", "gap": 33, "buy": 48, "excess": 15, "no_sales": false}
{"sku": "B", "gap": 0, "buy": 0, "excess": 0, "no_sales": true}
{"sku": "C", "gap": 4, "buy": 4, "excess": 0, "no_sales": false}

```

## carton-grid

https://github.com/enzoruiz/3dbinpacking

```jsonl
{"box": "S", "orientation": [100, 50, 30], "capacity": 5, "boxes": 3, "spare": 3}
{"box": "M", "orientation": [50, 100, 30], "capacity": 1, "boxes": 12, "spare": 0}
{"box": "X", "orientation": [100, 50, 30], "capacity": 0, "boxes": null, "spare": null}

```

## 店铺贡献额为正，哪些商品仍在亏损？

三款商品合计贡献额 130 元。A 贡献 220 元，B 亏 40 元，C 亏 50 元。假设销量及其余成本不变，B 的广告保本上限为 225 元；C 即使不投广告也差 30 元。实际调整预算可能改变销量。未扣固定开支，数据为虚构示例。

![中文离线计算器](Profit-CN.png)

### SKU contribution and break-even ad spend

Sample only. Paste tab-separated totals for up to 5,000 SKUs in one currency. B exceeds its static ad ceiling by 40. C loses 30 even before ad spend. Contribution excludes unlisted costs and overhead.

![English sample](Profit-EN.png)

## Stock Planner · 整箱补货

Two products each need 33 units. One ships in packs of 12 with a 40-unit minimum, the other in packs of 10 with no minimum. Order 48 and 40 respectively. At unit costs of 8 and 6, these order constraints add 162 to the purchase budget. This is inventory value, not a realized loss.

![English preview](Stock-EN.png)

同样缺 33 件，箱规和起订量决定实际采购件数。样例中额外购入 22 件，合计占用资金 162。预测假设日销稳定，在途量仅包含交期内确认到货的数量。以下为演示数据。

![中文演示](Stock-CN.png)
