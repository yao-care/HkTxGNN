---
layout: default
title: Ciprofloxacin
parent: 僅模型預測 (L5)
nav_order: 200
evidence_level: L5
indication_count: 9
monitor_inn: "CIPROFLOXACIN"
predicted_indications: ["diffuse scleroderma", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "punctate epithelial keratoconjunctivitis", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy"]
last_modified_at: 2026-11-24
description: "Ciprofloxacin：預測新適應症為瀰漫性硬皮症 (diffuse scleroderma)（證據等級 L5）。香港藥劑製品註冊：57 張（有效 57 張）"
---

# Ciprofloxacin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
{: .fs-6 .fw-300 }

---

## 目錄
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## 藥師評估報告

</div>

## Ciprofloxacin：氟喹諾酮類抗菌藥 → 瀰漫性硬皮症 (diffuse scleroderma)
{: .text-alpha }

## 一句話總結

Ciprofloxacin 是氟喹諾酮類抗菌藥，在香港已有多張單方許可證上市。
TxGNN 模型預測它可能對**瀰漫性硬皮症 (diffuse scleroderma)** 有效，
目前**無已登記的臨床試驗**，僅有 **2 篇文獻**與此疾病相關，且均非對照性的確證研究。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 瀰漫性硬皮症 (diffuse scleroderma) |
| TxGNN 預測分數 | 0.9987 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 57 張／共 57 張） |
| 許可證數 | 57 張（有效 57 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ciprofloxacin 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Ciprofloxacin屬於氟喹諾酮類（fluoroquinolone）抗菌藥物。[…] Ciprofloxacin的殺菌作用源自其抑制拓撲異構酶II（DNA旋轉酶）及拓撲異構酶IV（兩者皆為第II型拓撲異構酶），而這些酶為細菌DNA複製、轉錄、修復及重組所必需。」英文原文："Ciprofloxacin is a member of the fluoroquinolone class of antibacterial agents. […] The bactericidal action of ciprofloxacin results from inhibition of the enzymes topoisomerase II (DNA gyrase) and topoisomerase IV (both Type II topoisomerases), which are required for bacterial DNA replication, transcription, repair, and recombination."（[DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbbbf939-3219-4515-a48e-ca264daa4d07)，版本日期 2025-11-04；查閱日期 2026-11-19）。Ciprofloxacin 屬氟喹諾酮類抗菌藥，一般認為是透過抑制細菌 DNA 複製相關酵素而發揮抗菌作用，但這不是本次資料中直接記載的機轉。

就瀰漫性硬皮症而言，資料顯示有兩條可能的關聯路徑：
1. 有研究提出 ciprofloxacin 可能對皮膚具抗纖維化作用（PMID 20507401）。
2. 系統性硬化症常併發小腸細菌過度增生，ciprofloxacin 可用於處理此併發症（PMID 7728404）。

然而，抗纖維化機轉尚未獲得證實；腸道細菌過度增生的改善屬於症狀處理，並非改變疾病本身的療法。因此高預測分數並未得到對照臨床資料的支持。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [20507401](https://pubmed.ncbi.nlm.nih.gov/20507401/) | 2010 | 探索性研究（對照、雙盲隨機試驗設計） | The Journal of Dermatology | 評估口服 ciprofloxacin 對硬皮症皮膚的抗纖維化作用；可取得的摘要內容不完整，結果須查閱全文 |
| [7728404](https://pubmed.ncbi.nlm.nih.gov/7728404/) | 1995 | 診斷／觀察性研究 | British Journal of Rheumatology | 24 位有吸收不良症狀的系統性硬化症患者，探討小腸細菌過度增生的偵測方法與治療結果 |

<!-- review:begin hk-lt-20261225-ciprofloxacin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Ciprofloxacin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02106832](https://clinicaltrials.gov/study/NCT02106832) | Ciprofloxacin Dry Powder for Inhalation (DPI) in Non-cystic Fibrosis Bronchiectasis (Non-CF BE) | Phase 3 | Completed | 521 | Hong Kong · Kowloon · New Territories，另有 1 間 | 2014-04-30 – 2016-10-19 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-ciprofloxacin-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-52577 | VIPROLOX 250 TAB 250MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-53688 | LOXIN TAB 250MG | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-51940 | ZOXAN-250 TAB 250MG | 單一成分 | STAR MEDICAL SUPPLIES LTD | 有效 |
| HK-47031 | POLI-CIFLOXIN 250 TAB 250MG | 單一成分 | NATURAL HEALTH RESOURCES COMPANY LIMITED | 有效 |
| HK-50313 | INTERFLOX 500 TAB 500MG | 單一成分 | NATURAL HEALTH RESOURCES COMPANY LIMITED | 有效 |

上表列出其中 5 張（共 57 張）。

<!-- licenses:end -->

本表僅列出部分許可證，香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。

<!-- review:begin hk-lic-20261117-ciprofloxacin-1 -->

> **查核更正（2026-11-24）**：原文為「本表僅列出部分許可證，完整清單可能不止於此（本次資料可能不完整）。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-ciprofloxacin-1 -->

<!-- review:begin hk-lf-20261225-ciprofloxacin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ciprofloxacin 在資料中有 57 項註冊，其中 57 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ciprofloxacin (as hydrochloride) | 49 |
| 有效成分組合（註冊名單原文） | ciprofloxacin (as lactate) | 5 |
| 有效成分組合（註冊名單原文） | ciprofloxacin | 2 |
| 有效成分組合（註冊名單原文） | ciprofloxacin (as hydrochloride); fluocinolone acetonide | 1 |
| 註冊證持有商 | TRENTON-BOMA LTD | 9 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 4 |
| 註冊證持有商 | STAR MEDICAL SUPPLIES LTD | 3 |
| 註冊證持有商 | NATURAL HEALTH RESOURCES COMPANY LIMITED | 3 |
| 註冊證持有商 | MEDREICH FAR EAST LIMITED | 3 |
| 註冊證持有商 | 其餘 26 項 | 35 |
| 製劑類別 | 單一成分 | 56 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 57 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ciprofloxacin-1 -->

## 安全性考量

- **藥物交互作用**：本次資料顯示共有 100 筆交互作用記錄。其中列為嚴重 (Major) 的包括 hydrocortisone、bupropion、triamcinolone、dexamethasone、betamethasone；列為中度 (Moderate) 的包括 acarbose、famotidine、metformin、pioglitazone、loperamide、aspirin 等。糖皮質素類與氟喹諾酮併用，需特別留意肌腱相關風險。

其餘警語與禁忌症資料不足，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 雖然 TxGNN 分數很高，但目前沒有任何已登記的臨床試驗，僅有的兩篇文獻並未提供對照性的療效證據。抗纖維化作用仍屬假說，腸道細菌過度增生的處理也只是症狀性獲益。

**若要推進需要：**
- 取得 PMID 20507401 的全文與完整結果，確認其對照試驗的療效與安全性數據
- 補充詳細的作用機轉資料，驗證抗纖維化假說
- 取得原廠仿單中的警語與禁忌症，並評估長期使用氟喹諾酮於慢性病族群的安全性（含肌腱、周邊神經與 QT 延長風險）
- 如要進一步研究，需設計針對瀰漫性硬皮症的前瞻性對照試驗

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「本表僅列出部分許可證，完整清單可能不止於此（本次資料可能不完整）。」→「本表僅列出部分許可證，香港含本藥成分的許可證包括單一成分與複」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ciprofloxacin In Dextrose (ciprofloxacin) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbbbf939-3219-4515-a48e-ca264daa4d07) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 57 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

