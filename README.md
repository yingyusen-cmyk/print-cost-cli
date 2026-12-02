# Print Cost CLI

Estimate the cost of an FDM 3D print from the mass and time shown in your slicer. The report separates filament, electricity, machine time, and other job expenses. Runs locally with Python 3.9+ and the standard library.

## Quick start

```sh
python print_cost.py --grams 58 --hours 2.75 --spool-price 89 --waste-percent 8 --watts 120 --kwh-price 0.65 --machine-hourly 1.20 --extra 0.50
```

```text
Material          5.57 CNY
Electricity       0.21 CNY
Machine           3.30 CNY
Extra             0.50 CNY
Total             9.59 CNY
```

The total is calculated from the exact estimates before rounding each displayed amount to two decimal places.

| Input | What to enter |
| --- | --- |
| `--grams` | Slicer estimate for the entire job. Include supports, brim, and purge usage if your slicer reports them separately. |
| `--hours` | Slicer time in decimal hours. Enter `2.75` for 2 hours and 45 minutes. |
| `--spool-price` | Price of one spool in your chosen currency. |
| `--spool-grams` | Net filament mass of a full spool, without its packaging or reel. Defaults to 1000 g. |
| `--waste-percent` | Allowance for material the slicer estimate does not already include. |
| `--watts` and `--kwh-price` | Average power draw while printing and your electricity price per kWh. |
| `--machine-hourly` | Equipment cost per hour, such as an allowance for wear and maintenance. |
| `--extra` | Additional cost for this job, such as hardware or packaging. |

Use `--currency USD` to label all amounts in dollars, or supply another three-letter code. The tool performs no currency conversion. Add `--json` for automation. JSON money values are decimal strings. Run `python print_cost.py --help` for the complete option list.

## 中文快速使用

把切片软件显示的总耗材克数和打印时长填到 `--grams`、`--hours`，再用 `--spool-price` 填一卷耗材的价格。默认一卷净重 1000 克，其他重量用 `--spool-grams` 指定。可选参数用于加入损耗、电费、设备时耗和其他费用。

## License

MIT.
