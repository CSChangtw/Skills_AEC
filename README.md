# Skills_AEC

台灣營建工程用 AI 技能集，採 SKILL.md 格式。內容改編自 DDC Skills，並依台灣法規與工程慣例改寫。

## 技能

| 技能 | 用途 | 狀態 |
|---|---|---|
| [tw-construction-safety-inspection](skills/tw-construction-safety-inspection/SKILL.md) | 營造工地職安巡檢、缺失判定、職災通報判斷 | 初稿 |
| [tw-public-works-quality-control](skills/tw-public-works-quality-control/SKILL.md) | 公共工程三級品管、自主檢查、混凝土合格判定 | 初稿 |
| [tw-construction-estimating-pcces](skills/tw-construction-estimating-pcces/SKILL.md) | 預算書審查、PCCES 編碼檢核、單價分析，附檢核腳本 | 初稿，已用一份實際預算書測試檢核流程 |
| [tw-construction-localized-toolkit](skills/tw-construction-localized-toolkit/SKILL.md) | 75 份已改寫台灣規範與數值之參考檔：成本、採購、出工、天候、碳排、編碼 | 初稿 |
| [tw-construction-general-toolkit](skills/tw-construction-general-toolkit/SKILL.md) | 46 份通用程式範本：資料處理、BIM 檢核、進度、預測 | 直接引用，英文原文 |

## 安裝

- **Claude**：將 `skills/` 下單一技能資料夾壓縮為 .zip 後，於技能設定上傳。是否可上傳依帳號方案與組織設定而定。
- **Claude Code**：將技能資料夾複製到專案的 `.claude/skills/`。

各技能可獨立安裝。涉及法規、單價或編碼時，優先使用 localized-toolkit。

## 使用限制

- 法規查證日為 2026-12-30，多數數值取自網頁摘要，正式使用前須核對原文。
- 除 estimating-pcces 之檢核流程外，其餘技能均未經實案測試。
- estimating-pcces 未內附細目碼規則表；AI 建議章碼之正確率尚未測量。
- 標示「必填」之單價、工率、係數，須由使用者提供。
- 碳排係數僅混凝土 280 kgf/cm² 採國內單一廠商碳標籤值，其餘為國外值。
- 《公共工程施工品質管理作業要點》112.05.11 版全文未取得，品質計畫章節暫採 108 年版。
- 輸出不得取代執業技師、專任工程人員、品管人員或職安人員之判斷與簽證。

## 授權

MIT License，見 [LICENSE](LICENSE)。出處與修改說明見 [NOTICE.md](NOTICE.md)。
