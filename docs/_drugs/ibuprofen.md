---
layout: default
title: Ibuprofen
parent: 僅模型預測 (L5)
nav_order: 534
evidence_level: L5
indication_count: 7
drugbank_id: DB01050
monitor_inn: "IBUPROFEN"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "brachydactyly-syndactyly syndrome", "pseudoachondroplasia", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
last_modified_at: 2026-12-23
description: "Ibuprofen：預測新適應症為肢端中段發育不良漢特-湯普森型 (acromesomelic dysplasia, Hunter-Thompson type)（證據等級 L5）。香港藥劑製品註冊：100 張（有效 96 張）"
---

# Ibuprofen
{: .fs-9 }

證據等級: **L5** | 預測適應症: **7** 個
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

## Ibuprofen: 肢端中段發育不良漢特-湯普森型 (acromesomelic dysplasia, Hunter-Thompson type)
{: .text-alpha }

## 一句話總結

Ibuprofen 是一種已在香港廣泛上市的非類固醇抗發炎藥。
TxGNN 模型預測它可能對**肢端中段發育不良漢特-湯普森型 (acromesomelic dysplasia, Hunter-Thompson type)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 肢端中段發育不良漢特-湯普森型 (acromesomelic dysplasia, Hunter-Thompson type) |
| TxGNN 預測分數 | 0.9974 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 96 張／共 100 張） |
| 許可證數 | 100 張（有效 96 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ibuprofen 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Ibuprofen 具有止痛、抗發炎及退燒特性。CALDOLOR 的作用機轉與其他 NSAIDs 相同，尚未完全明瞭，但涉及對環氧化酶（COX-1 及 COX-2）的抑制。」英文原文："Ibuprofen has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of CALDOLOR, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)."（[DailyMed: Caldolor (ibuprofen) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1eaa7790-f1a1-4f51-b10a-cbbaf033f684)，版本日期 2026-01-29；查閱日期 2026-11-19）。根據美國 FDA 核准的 Ibuprofen 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Ibuprofen為一種非類固醇消炎藥（NSAID），具有抗炎、鎮痛及解熱活性。其作用方式與其他NSAID一樣，尚未完全明瞭，但可能與抑制前列腺素合成酶有關。」英文原文："Ibuprofen is a nonsteroidal anti-inflammatory drug (NSAID) that possesses anti-inflammatory, analgesic and antipyretic activity. Its mode of action, like that of other NSAIDs, is not completely understood, but may be related to prostaglandin synthetase inhibition."（[DailyMed: ibuprofen prescribing information, NuCare Pharmaceuticals,Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=141b7964-cce6-74e4-e063-6294a90af746)，版本日期 2024-03-20；查閱日期 2026-12-22）。

這個疾病是一種罕見的骨骼發育不良，由 CDMP1/GDF5 功能喪失突變所致，影響軟骨生成。Ibuprofen 對 GDF5/BMP 訊號路徑沒有已知作用，因此在機轉上**找不到支持的連結**。

模型的高分較可能反映了在關節與肌肉骨骼相關疾病網絡中的鄰近性，而非真正的治療機轉。抗發炎或止痛作用至多只能緩解症狀（如疼痛），無法改變疾病本身的進程。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-ibuprofen-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Ibuprofen 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00346216](https://clinicaltrials.gov/study/NCT00346216) | Prospective Randomized Evaluation Of Celecoxib Integrated Safety Vs Ibuprofen Or Naproxen | Phase 4 | Completed | 24081 | Prince of Wales Hospital · Centre for Assessment and Treatment of Rheumatic Diseases, Department of Medicine and Geriatrics · Department of Medicine, Queen Mary Hospital，另有 1 間 | 2006-10-04 – 2016-04-12 |
| [NCT00528658](https://clinicaltrials.gov/study/NCT00528658) | Cost-effectiveness of Two Painkillers for Treating Pain After Limb Injuries | Phase 2 | Completed | 782 | Prince of Wales Hospital | 2005-01 – 2008-12 |
| [NCT05340582](https://clinicaltrials.gov/study/NCT05340582) | Co-administration of Acetaminophen With Ibuprofen to Improve Duct-Related Outcomes in Extremely Premature Infants | Phase 2 | Recruiting | 310 | Prince of Wales Hospital | 2022-12-12 – 2027-04 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 3 項，表中列出 3 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-ibuprofen-1 -->

## 香港上市資訊

下列為本地許可證中的主要項目（完整清單與張數由程式產生）：

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-55058 | INFACALM IBUPROFEN INFANT DROPS 40MG/ML | 單一成分 | TIANDA PHARMACEUTICALS LIMITED | 已註銷 |
| HK-43233 | BUPOGESIC 200 TAB 200MG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-67025 | WILLIPO IBUPROFEN TABLETS 200MG | 單一成分 | WELLDONE PHARMACEUTICALS LIMITED | 有效 |
| HK-51501 | NUROFEN GEL 5%W/W | 單一成分 | RECKITT BENCKISER HONG KONG LTD | 有效 |
| HK-54601 | BRUFEN TAB 400MG | 單一成分 | ABBOTT LAB LTD | 有效 |

上表列出其中 5 張（共 100 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-ibuprofen-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ibuprofen 在資料中有 100 項註冊，其中 96 項仍在現行名單，4 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ibuprofen | 89 |
| 有效成分組合（註冊名單原文） | ibuprofen (as arginine) | 3 |
| 有效成分組合（註冊名單原文） | ibuprofen; pseudoephedrine hydrochloride | 2 |
| 有效成分組合（註冊名單原文） | ibuprofen; paracetamol | 1 |
| 有效成分組合（註冊名單原文） | Ibuprofen (as sodium dihydrate); paracetamol | 1 |
| 註冊證持有商 | WELLDONE PHARMACEUTICALS LIMITED | 11 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 7 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 6 |
| 註冊證持有商 | RECKITT BENCKISER HONG KONG LTD | 5 |
| 註冊證持有商 | CNW (HK) LTD | 5 |
| 註冊證持有商 | 其餘 38 項 | 62 |
| 製劑類別 | 單一成分 | 92 |
| 製劑類別 | 複方 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 96 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ibuprofen-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆交互作用紀錄，以下為部分重點：
  - 重大 (Major)：Acetylsalicylic acid（阿斯匹靈）
  - 中度 (Moderate)：類固醇類（Betamethasone、Budesonide、Dexamethasone、Hydrocortisone）、磺醯脲類降血糖藥（Acetohexamide、Chlorpropamide、Glimepiride、Glipizide、Glyburide）、Exenatide、Kanamycin、Levofloxacin、Aprepitant、Balsalazide、Fenfluramine、Dexfenfluramine
  - 輕微 (Minor)：Famotidine、Ranitidine、Cimetidine
- **需留意的共病情境**：資料中列出的相關疾病包括高血壓、肝衰竭、腎臟疾病、消化性潰瘍、發炎性腸道疾病、血液凝固疾病、血小板低下、中風、心肌梗塞等。這些並非仿單文字，使用前仍須以原廠仿單為準。
- 另外，懷孕期間暴露於 NSAID 本身即有安全疑慮，與先天性肢體畸形類疾病的用藥考量相關。

主要警語與禁忌症的仿單資料目前缺乏，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
此預測沒有任何直接研究支持，也找不到合理的作用機轉，僅為模型分數（0.9974）。Ibuprofen 對 GDF5 相關的軟骨生成缺陷沒有已知作用，最多可能提供症狀性止痛。

**若要推進需要：**
- 補齊 ibuprofen 的作用機轉資料，並釐清其與 GDF5/BMP 訊號路徑是否有任何關聯
- 前臨床（細胞或動物模型）研究，檢驗是否有疾病修飾效果
- 補充香港仿單的警語與禁忌症，完成安全性篩選
- 若僅考慮症狀性止痛用途，需另行設計臨床問題並評估兒童族群的安全性

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「下表僅列出 5 張許可證，總數至少 20 張，清單可能不完整。」→「下表僅列出部分許可證，香港含本藥成分的許可證包括單一成分與複」 | 報告重新產生後已無此錯誤（2026-12-22：報告 2026-12-22 重產，原句已不在頁面。；原為更正（2026-11-24 修訂，前版保留於紀錄）） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Caldolor (ibuprofen) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1eaa7790-f1a1-4f51-b10a-cbbaf033f684) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 96 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 3 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

