---
layout: default
title: Naproxen
parent: 僅模型預測 (L5)
nav_order: 608
drugbank_id: DB00788
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "NAPROXEN"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome"]
description: "Naproxen：預測新適應症為短指併指症候群 (brachydactyly-syndactyly syndrome)（證據等級 L5）。香港藥劑製品註冊：21 張（有效 20 張）"
---

# Naproxen
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Naproxen: 短指併指症候群 (brachydactyly-syndactyly syndrome)
{: .text-alpha }

## 一句話總結

Naproxen 是一種非類固醇消炎止痛藥（NSAID），原本用於關節炎、痛風、肌腱炎、偏頭痛等疼痛與發炎性疾病。
TxGNN 模型預測它可能對**短指併指症候群 (Brachydactyly-Syndactyly Syndrome)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅為模型的計算預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 短指併指症候群 (brachydactyly-syndactyly syndrome) |
| TxGNN 預測分數 | 0.9935 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 20 張／共 21 張） |
| 許可證數 | 21 張（有效 20 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Naproxen 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Naproxen 具有止痛、抗發炎及退燒特性。NAPRELAN 的作用機轉與其他 NSAIDs 相同，尚未完全明瞭，但涉及對環氧化酶（COX-1 及 COX-2）的抑制。」英文原文："Naproxen has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of NAPRELAN, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)."（[DailyMed: Naprelan (naproxen sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b8a51c9a-488e-4377-a041-436f6a2f8893)，版本日期 2026-01-08；查閱日期 2026-11-19）。依一般藥理知識，Naproxen 是非選擇性 COX-1/COX-2 抑制劑，透過減少前列腺素合成來緩解發炎與疼痛。

短指併指症候群是先天性骨骼畸形，成因屬發育期的遺傳異常（常涉及 HOXD13 或 BMP/GDF5 等訊息路徑）。抗發炎作用並不能矯正結構性的發育缺陷，因此機轉上**難以支持**這項預測。

這個高分來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性（Naproxen 的原適應症包含關節病變與骨關節炎），而非生物學證據。

其他排名靠前的預測（先天性骨骼或眼部畸形症候群、肢中部發育不良、短脊椎－牙釉質發育不全症候群）也有相同問題：都是遺傳性發育異常，且同樣沒有證據支持。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

<!-- review:begin hk-lt-20261225-naproxen-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Naproxen 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00346216](https://clinicaltrials.gov/study/NCT00346216) | Prospective Randomized Evaluation Of Celecoxib Integrated Safety Vs Ibuprofen Or Naproxen | Phase 4 | Completed | 24081 | Prince of Wales Hospital · Centre for Assessment and Treatment of Rheumatic Diseases, Department of Medicine and Geriatrics · Department of Medicine, Queen Mary Hospital，另有 1 間 | 2006-10-04 – 2016-04-12 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-naproxen-1 -->

## 香港上市資訊

香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出 5 張主要許可證（資料中未提供劑型與核准適應症文字）：

<!-- review:begin hk-lic-20261117-naproxen-1 -->

> **查核更正（2026-11-24）**：原文為「Naproxen 在香港有 20 張有效的單方許可證，」。已更正：HK-48288 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-naproxen-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-43951 | SOREN TAB 275MG | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |
| HK-65797 | NAPROXEN TABLETS 250MG | 單一成分 | PRUDENTLINK LIMITED | 有效 |
| HK-56618 | SYN-NAPROXEN TAB 250MG | 單一成分 | SYNCO (H.K.) LIMITED | 有效 |
| HK-68279 | SELADIN TABLETS 250MG | 單一成分 | YUNG SHIN CO LTD | 有效 |
| HK-44905 | NAPXEN TAB 250MG | 單一成分 | APT PHARMA LIMITED | 有效 |

上表列出其中 5 張（共 21 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-naproxen-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Naproxen 在資料中有 21 項註冊，其中 20 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | naproxen | 15 |
| 有效成分組合（註冊名單原文） | naproxen sodium | 5 |
| 註冊證持有商 | HIND WING CO LTD | 3 |
| 註冊證持有商 | HEALTHCARE PHARMASCIENCE LIMITED | 2 |
| 註冊證持有商 | PRUDENTLINK LIMITED | 2 |
| 註冊證持有商 | TRENTON-BOMA LTD | 2 |
| 註冊證持有商 | VIATRIS HEALTHCARE HONG KONG LIMITED | 2 |
| 註冊證持有商 | 其餘 8 項 | 9 |
| 製劑類別 | 單一成分 | 20 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 20 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-naproxen-1 -->

## 安全性考量

- **知識圖譜標示的禁忌相關疾病**（來自知識圖譜的藥物－疾病關聯，非仿單內容）：高血壓、心臟衰竭、冠狀動脈疾病、心肌梗塞、中風與腦血管疾病、肝臟疾病與肝衰竭、腎臟疾病、血液凝固異常、貧血、糖尿病、癲癇、骨質疏鬆、肥胖、物質濫用／依賴等。
- **藥物交互作用**：共查得 100 筆，以下為資料中列出的中度交互作用（部分）：
  - 制酸／胃藥類：Famotidine、Ranitidine、Cimetidine、Rabeprazole、Dexlansoprazole
  - 類固醇類：Hydrocortisone、Dexamethasone、Betamethasone、Budesonide、Triamcinolone
  - 其他 NSAID／水楊酸類：Acetylsalicylic acid、Mesalazine、Balsalazide
  - 降血糖藥：Metformin、Chlorpropamide
  - 其他：Aprepitant、Potassium citrate、Potassium bicarbonate、Picosulfuric acid、Polyethylene glycol (3350 with electrolytes)

仿單的警語與禁忌症資料尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅來自模型計算，沒有任何臨床試驗或文獻（證據等級 L5）。
- 短指併指症候群是發育性的遺傳畸形，Naproxen 的 COX 抑制與抗發炎作用在機轉上無法解釋其療效。

**若要推進需要：**
- 補齊 Naproxen 的作用機轉資料與香港仿單的警語、禁忌症資料。
- 以文獻與前臨床研究，確認 Naproxen 與 GDF5/BMP 或 HOXD13 相關路徑之間是否真有關聯。
- 如果仍要探索，需先確認這個疾病有哪些可治療的目標（例如繼發性疼痛的症狀處置），再另行評估。這類用途屬於症狀緩解，不是疾病修飾。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「Naproxen 在香港有 20 張有效的單方許可證，」→「香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Naprelan (naproxen sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b8a51c9a-488e-4377-a041-436f6a2f8893) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 20 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

