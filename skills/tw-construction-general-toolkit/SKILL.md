---
name: tw-construction-general-toolkit
description: 營建資料處理、BIM 檢核、進度與資源分析、預測模型等通用程式範本索引。當使用者要處理工程 CSV、Excel、JSON、XML、IFC 資料，做碰撞分析、要徑、資源撫平、資料品質檢查或建立預測模型，且不涉及法規數值或單價時使用。
---

# 營建通用技能集（直接引用）

共 46 份參考檔。每次只讀取與任務相關的 1～2 份，不要全部載入。

## 工作流程

1. 依使用者任務，從下方索引選一份參考檔。同時符合多份時，列出最多 3 份供選擇。
2. 確認輸入資料之欄位、單位與來源。缺欄位時先詢問。
3. 有程式執行環境時，複製所需類別到新檔後執行；沒有時，改以人工步驟或試算表公式說明，並告知未實際執行。
4. 🔴 CHECKPOINT：寫入檔案、覆寫資料或對外寄送前，先讓使用者確認。
5. 輸出結果，附資料來源、假設與未完成事項。

## 使用規則

- 本集內容不含法規門檻。涉及台灣法規、單價、編碼時，改用 `tw-construction-localized-toolkit`（若已安裝），否則告知使用者須另行查證。
- 參考檔為英文原文，回覆一律使用繁體中文及台灣工程用語。

## 失敗處理

| 情況 | 處理 |
|---|---|
| 缺少套件 | 列出套件名稱，徵得同意後安裝；無法安裝時改用替代作法 |
| 欄位名稱不符 | 先做欄位對照表，由使用者確認 |
| 程式範例報錯 | 說明錯誤並修正；不得捏造輸出結果 |
| 索引無對應項目 | 告知本集未收錄，不勉強套用 |

## 禁止事項

- 不得把範例數字當作行情、工率或統計結果。
- 不得把模型預測當作契約工期或決標依據。
- 不得以輸出取代執業技師、專任工程人員、品管人員或職安人員之簽證與判斷。
- 不得載入來源不明之 pickle 模型檔。

## 索引

### 資料整理與品質

| 參考檔 | 用途 |
|---|---|
| `references/csv-handler.md` | CSV 讀寫、編碼與分隔符偵測 |
| `references/json-parser.md` | JSON 解析與扁平化 |
| `references/xml-reader.md` | XML 讀取（含 PCCES 匯出檔之前處理） |
| `references/data-type-classifier.md` | 資料型態與儲存方式分類 |
| `references/data-model-designer.md` | 資料庫欄位與關聯設計 |
| `references/data-anomaly-detector.md` | 成本、工期異常值偵測 |
| `references/data-lineage-tracker.md` | 資料來源與轉換追溯 |
| `references/etl-pipeline.md` | 擷取、轉換、載入流程 |
| `references/sql-query-builder.md` | SQL 查詢產生 |

### 資料治理與系統整合

| 參考檔 | 用途 |
|---|---|
| `references/data-evolution-analysis.md` | 公司資料化程度分析 |
| `references/data-silo-detection.md` | 資料孤島盤點 |
| `references/data-source-audit.md` | 資料來源稽核 |
| `references/erp-integration-analysis.md` | ERP 介接需求分析 |
| `references/erp-data-extractor.md` | ERP 資料擷取 |
| `references/interoperability-analyzer.md` | 軟體間資料交換損失分析 |
| `references/digital-maturity-assessment.md` | 數位成熟度評估 |
| `references/workflow-automation.md` | 作業流程自動化設計 |

### 文件與提示詞

| 參考檔 | 用途 |
|---|---|
| `references/pdf-to-structured.md` | PDF 表格與文字擷取 |
| `references/image-to-data.md` | 影像資料擷取 |
| `references/cad-to-data.md` | CAD 圖元轉資料 |
| `references/llm-document-extraction.md` | 以語言模型擷取文件欄位 |
| `references/llm-data-automation.md` | 以語言模型產生資料處理程式 |

### BIM 與數量

| 參考檔 | 用途 |
|---|---|
| `references/ifc-data-extraction.md` | IFC 資料擷取 |
| `references/ifc-qto-extraction.md` | IFC 數量計算 |
| `references/bim-clash-detection.md` | 碰撞檢查 |
| `references/clash-detection-analysis.md` | 碰撞分析 |
| `references/clash-resolution-analyzer.md` | 碰撞處理成效分析 |
| `references/bim-validation-report.md` | BIM 檢核報告 |
| `references/ids-checker.md` | 資訊交付需求（IDS）檢查 |

### 進度與資源

| 參考檔 | 用途 |
|---|---|
| `references/gantt-chart.md` | 甘特圖 |
| `references/critical-path-analyzer.md` | 要徑分析 |
| `references/critical-path-analyzer-2.md` | 要徑分析（含浮時表） |
| `references/look-ahead-scheduler.md` | 短期前瞻排程 |
| `references/4d-simulation.md` | 4D 進度模擬 |
| `references/bim-to-schedule-4d.md` | BIM 構件連結進度（連結管理） |
| `references/bim-to-schedule-4d-2.md` | BIM 構件連結進度（模擬） |
| `references/daily-progress-report.md` | 每日進度彙整 |
| `references/resource-leveler.md` | 資源撫平 |
| `references/labor-productivity-analyzer.md` | 工率分析 |
| `references/labor-productivity-analytics.md` | 工率趨勢分析 |
| `references/equipment-fleet-manager.md` | 機具管理 |
| `references/site-logistics-optimization.md` | 工地動線與堆置 |

### 成本與採購

| 參考檔 | 用途 |
|---|---|
| `references/material-tracker.md` | 材料庫存追蹤 |
| `references/material-delivery-tracker.md` | 材料到貨追蹤 |

### 預測與決策

| 參考檔 | 用途 |
|---|---|
| `references/ml-model-retrainer.md` | 模型再訓練 |
| `references/predictive-analytics-construction.md` | 超支、延誤預測 |

## 出處

改編自 DataDrivenConstruction〈DDC Skills for AI Agents in Construction〉，MIT License，授權全文見 `references/license.md`。
