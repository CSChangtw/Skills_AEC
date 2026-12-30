# 範例

內容均為虛構，用於測試腳本，單價不具參考性。執行：

```bash
python scripts/check_budget.py examples/detail.csv --analysis examples/analysis.csv --rules examples/rules.csv
```

預期檢出：算術 1、分析不閉合 1、碼長 1、章碼與名稱不符 1、同名異碼 1、疑似重複編列 1。

提供規則表時另檢出：名稱或單位不符 1、規則表無此編碼 5；編碼正確率 1/7、綱要編碼正確率 2/7。
