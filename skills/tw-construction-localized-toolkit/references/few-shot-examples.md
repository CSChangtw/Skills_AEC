# 少量範例提示（台灣版）

以 2～3 個範例固定輸出格式。範例之細目碼留白，避免模型仿造；完整編碼須查細目碼編訂規則表。

## 1. PCCES 章碼分類

```json
[
 {"input": "280 kgf/cm2 預拌混凝土澆置，基礎", "output": {"chapter": "03310", "title": "結構用混凝土", "unit": "M3", "detail_code": "待查規則表", "confidence": 0.95}},
 {"input": "普通模板，牆", "output": {"chapter": "03100", "title": "混凝土模板及附屬品", "unit": "M2", "detail_code": "待查規則表", "confidence": 0.85}},
 {"input": "室內牆面貼磁磚", "output": {"chapter": "09310", "title": "鋪貼壁磚", "unit": "M2", "detail_code": "待查規則表", "confidence": 0.9}},
 {"input": "雜項五金", "output": {"chapter": null, "title": null, "unit": null, "detail_code": null, "confidence": 0.2, "reason": "名稱不足以判定，需規格"}}
]
```

## 2. 工程疑義分類

```json
[
 {"input": "結構圖 S-05 梁尺寸與建築圖天花高度衝突", "output": {"type": "圖說不一致", "to": "設計單位", "urgency": "高", "reason": "影響後續模板施工"}},
 {"input": "規範未載明防水層試水時間", "output": {"type": "規範缺漏", "to": "監造單位", "urgency": "中", "reason": "影響檢驗標準"}},
 {"input": "廠商建議改用同等品磁磚", "output": {"type": "同等品申請", "to": "監造單位", "urgency": "中", "reason": "須依契約程序審查，非疑義澄清"}}
]
```

## 3. 複價驗算

```json
[
 {"input": {"item": "混凝土", "qty": 120, "unit_price": 3000, "amount": 360000}, "output": {"check": "相符", "difference": 0}},
 {"input": {"item": "模板", "qty": 500, "unit_price": 700, "amount": 305000}, "output": {"check": "不符", "difference": -45000, "note": "應為 350000"}}
]
```

單價為示範數字，非行情。

## 4. 樓層與構件正規化

```json
[
 {"input": "地下一樓柱C3 80x80", "output": {"level": "B1F", "element": "柱", "mark": "C3", "section_cm": [80, 80]}},
 {"input": "屋突一層樓板 t=15", "output": {"level": "P1F", "element": "版", "mark": null, "thickness_cm": 15}}
]
```

## 規則

- 至少放入一個「無法判定」範例，避免強行作答。
- 範例須涵蓋公司常見錯誤，每季檢討。
- 驗算以程式執行，不以模型心算。

---
來源：DDC Skills `4_DDC_Curated/Prompt-Engineering/few-shot-examples`（MIT，© 2026 DataDrivenConstruction）；內容已依台灣情境改寫。
