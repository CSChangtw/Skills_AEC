---
name: tw-construction-localized-toolkit
description: 已改寫為台灣情境的營建技能索引，涵蓋 PCCES 編碼、新臺幣與公制單位、勞基法加班費、營造業承攬限額、運輸限制、噪音管制、天候分級、碳排係數、工程信函與提示詞。當使用者要做台灣工程的成本、採購、出工、天候、碳排、規範擷取或編碼檢查時使用。
---

# 營建台灣化技能集（已改寫規範與數值）

共 75 份參考檔。每次只讀取與任務相關的 1～2 份，不要全部載入。

## 工作流程

1. 依使用者任務，從下方索引選一份參考檔。同時符合多份時，列出最多 3 份供選擇。
2. 確認輸入資料之欄位、單位與來源。缺欄位時先詢問。
3. 有程式執行環境時，複製所需類別到新檔後執行；沒有時，改以人工步驟或試算表公式說明，並告知未實際執行。
4. 🔴 CHECKPOINT：寫入檔案、覆寫資料或對外寄送前，先讓使用者確認。
5. 輸出結果，附資料來源、假設與未完成事項。

## 使用規則

- 開始前先讀 `references/taiwan-parameters.md`，再讀單一對應參考檔。
- 參考檔標示「必填」之資料，須向使用者索取；不得以國外值、換算值或自身知識補值。
- 法規數值以參數檔所列版本為準；能連網時先核對修正日期，不能連網時註明「未即時核對」。
- 契約、設計圖說與主管機關規定優先於本集任何預設值。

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
| `references/df-merger.md` | 多來源資料表合併 |
| `references/data-profiler.md` | 資料欄位剖析與樣式識別 |
| `references/data-quality-check.md` | 完整性、正確性、一致性檢查 |
| `references/validation-rules-builder.md` | 自訂驗證規則 |
| `references/input-validation.md` | 估價、進度輸入值檢查 |
| `references/schema-validation.md` | 資料結構驗證 |
| `references/parquet-converter.md` | Parquet 轉檔 |
| `references/big-data-analysis.md` | 多專案彙整比較 |
| `references/pandas-construction-analysis.md` | 以 Pandas 分析工程數量 |
| `references/historical-data-manager.md` | 舊資料單位、日期正規化 |
| `references/continuous-learning.md` | 作業經驗累積與回用 |

### 資料治理與系統整合

| 參考檔 | 用途 |
|---|---|
| `references/open-data-integrator.md` | 開放資料整合架構 |
| `references/security-review-construction.md` | 系統資安與個資檢查 |
| `references/verification-loop-construction.md` | 產出前驗證清單 |
| `references/ai-agent-orchestration.md` | 多代理協作設計 |
| `references/ai-act-compliance.md` | AI 系統法遵與風險檢核 |

### 文件與提示詞

| 參考檔 | 用途 |
|---|---|
| `references/drawing-analyzer.md` | 圖說標題欄、尺寸、比例擷取 |
| `references/specification-extractor.md` | 施工規範條文擷取 |
| `references/document-classification-nlp.md` | 工程文件分類 |
| `references/rag-construction.md` | 規範問答知識庫 |
| `references/vector-search.md` | 語意搜尋 |
| `references/meeting-minutes-generator.md` | 會議紀錄 |
| `references/rfi-management.md` | 工程疑義管理 |
| `references/pdf-report-generator.md` | PDF 報告產生 |
| `references/email-construction.md` | 工程往來信函範本 |
| `references/prompt-templates.md` | 營建提示詞範本 |
| `references/few-shot-examples.md` | 少量範例提示 |

### BIM 與數量

| 參考檔 | 用途 |
|---|---|
| `references/bim-qto.md` | BIM 數量彙整 |
| `references/qto-report.md` | 數量計算報表 |
| `references/bim-classification-ai.md` | 構件對應 PCCES 章碼 |
| `references/ontology-mapper.md` | IFC、COBie、PCCES 對照 |
| `references/bim-validation-pipeline.md` | BIM 自動檢核流程 |
| `references/bim-consistency-checker.md` | 命名、樓層一致性檢查 |
| `references/standards-compliance-checker.md` | ISO 19650、COBie、PCCES 格式檢查 |

### 進度與資源

| 參考檔 | 用途 |
|---|---|
| `references/schedule-compression.md` | 趕工方案 |
| `references/schedule-forecaster.md` | 完工日預測 |
| `references/schedule-cost-link.md` | 進度與成本連結 |
| `references/resource-allocation-optimizer.md` | 資源配置 |
| `references/resource-pool-optimizer.md` | 跨案資源調度 |
| `references/capacity-planning.md` | 人力需求規劃 |
| `references/labor-allocation.md` | 出工、加班費計算 |
| `references/productivity-analyzer.md` | 工率基準比較 |
| `references/prefab-optimization.md` | 預鑄模組與運輸限制 |
| `references/weather-api.md` | 氣象資料讀取 |
| `references/weather-impact-analysis.md` | 天候影響分析 |
| `references/weather-impact-scheduler.md` | 天候影響排程 |

### 成本與採購

| 參考檔 | 用途 |
|---|---|
| `references/budget-variance-analyzer.md` | 預算差異分析（工項） |
| `references/budget-variance-analyzer-2.md` | 預算差異分析（實獲值） |
| `references/cash-flow-forecaster.md` | 現金流預測（付款條件） |
| `references/cashflow-forecaster.md` | 現金流預測（S 曲線） |
| `references/historical-cost-analyzer.md` | 歷史造價分析 |
| `references/price-api.md` | 材料價格管理 |
| `references/bid-analysis-comparator.md` | 標單比較 |
| `references/subcontractor-prequalification.md` | 分包商資格審查 |
| `references/contractor-matching-ai.md` | 廠商媒合與等級限額檢核 |
| `references/material-procurement-tracker.md` | 材料採購追蹤 |

### 預測與決策

| 參考檔 | 用途 |
|---|---|
| `references/cost-prediction.md` | 造價預測 |
| `references/duration-prediction.md` | 工期預測 |
| `references/ml-model-builder.md` | 機器學習模型建立 |
| `references/risk-assessment-ml.md` | 風險評分 |
| `references/enterprise-risk-aggregator.md` | 跨案風險彙整 |
| `references/scenario-planner.md` | 情境試算 |
| `references/decision-support.md` | 多準則決策 |
| `references/kpi-dashboard.md` | KPI 儀表板 |
| `references/project-kpi-dashboard.md` | 專案 KPI |
| `references/portfolio-dashboard.md` | 多專案儀表板 |
| `references/data-visualization.md` | 圖表製作 |

### 環境與碳排

| 參考檔 | 用途 |
|---|---|
| `references/carbon-calculator.md` | 材料碳排計算 |
| `references/co2-carbon-footprint.md` | BIM 碳足跡 |
| `references/co2-carbon-footprint-2.md` | 專案碳排追蹤 |
| `references/co2-estimation.md` | 材料、運輸、施工碳排 |
| `references/lifecycle-carbon-calculator.md` | 生命週期碳排 |
| `references/embodied-carbon-esg.md` | 蘊含碳與永續揭露 |
| `references/material-passports-circular.md` | 材料護照與循環利用 |
| `references/environmental-monitoring.md` | 工地環境監測 |

## 出處

改編自 DataDrivenConstruction〈DDC Skills for AI Agents in Construction〉，MIT License，授權全文見 `references/license.md`。
