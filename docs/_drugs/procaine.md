---
layout: default
title: Procaine
parent: 中證據等級 (L3-L4)
nav_order: 733
drugbank_id: DB00721
evidence_level: L4
indication_count: 10
last_modified_at: 2026-11-24
description: "Procaine：預測新適應症為高鐵血紅素血症 (methemoglobinemia)（證據等級 L4）。原適應症：許可證未載明（局部麻醉藥）"
monitor_inn: "Procaine"
predicted_indications: ["methemoglobinemia", "methemoglobinemia, alpha type", "Tourette syndrome", "anaphylaxis", "methemoglobin reductase deficiency", "hyperthyroidism", "fibromyalgia", "tendinitis", "myositis fibrosa", "idiopathic granulomatous myositis"]
---

# Procaine
{: .fs-9 }

證據等級: **L4** | 預測適應症: **10** 個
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

## Procaine：從（原適應症未載明）到 methemoglobinemia（高分預測，但屬安全性警訊）
{: .text-alpha }

## 一句話總結

Procaine（普魯卡因）是一種局部麻醉藥，香港有 1 張許可證，但許可證上未載明核准適應症。
TxGNN 模型預測分數最高的新適應症是**高鐵血紅素血症 (methemoglobinemia)**，但目前沒有任何臨床試驗，相關文獻主要顯示 procaine 是**引起**此病的原因，而非治療方法。
整體證據屬模型預測加上少量舊文獻，**不支持**以此方向進行再利用。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 許可證未載明（局部麻醉藥） |
| 預測新適應症 | 高鐵血紅素血症 (methemoglobinemia) |
| TxGNN 預測分數 | 0.9950 |
| 證據等級 | L4（僅有案例報告與小型觀察性研究，且指向不良反應） |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Procaine 作用機轉（非官方翻譯）：「鈉離子通道 α 次單元阻斷劑」。英文原文："Sodium channel alpha subunit blocker"（[ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841)，CC BY-SA 3.0；查閱日期 2026-12-01）。Procaine 屬酯類局部麻醉藥，一般認為透過阻斷鈉離子通道產生麻醉效果。藥理資料庫另列出其與 RyR1、RyR2（鈣離子釋放通道）有關聯，但該資料也指出尚無公開的生物活性數據可證實這些標靶。

就高鐵血紅素血症而言，文獻（1970 年靜脈注射 procaine 引起高鐵血紅素血症、1965 年 lignocaine 後的高鐵血紅素血症）顯示局部麻醉藥是**致病因子**，其芳香胺代謝物可氧化血紅素。這個分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。因此這個預測在機轉上不合理，應視為不良反應訊號。

其他預測適應症中，只有**肌肉骨骼疼痛類**較具機轉合理性：
- **肌腱炎 (tendinitis)**：局部麻醉藥浸潤用於肌腱病變的診斷與症狀緩解，有 2022 年 procaine 神經療法用於棘上肌肌腱病變的研究，證據屬 L3。
- **纖維肌痛 (fibromyalgia)**：僅有 1951–1963 年的舊病例系列，品質低，但鈉離子通道阻斷對止痛有合理性。

## 臨床試驗證據

目前無相關臨床試驗登記（各預測適應症皆無）。

## 文獻證據

以下為排名第一的預測適應症（methemoglobinemia）相關文獻：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [3691245](https://pubmed.ncbi.nlm.nih.gov/3691245/) | 1987 | 臨床觀察研究 | Zhonghua Wai Ke Za Zhi | 探討靜脈注射 procaine 麻醉對高鐵血紅素濃度的影響 |
| [6705717](https://pubmed.ncbi.nlm.nih.gov/6705717/) | 1984 | Review | Drugs | 局部麻醉藥的合理使用，涵蓋各類神經阻斷方式 |
| [5529388](https://pubmed.ncbi.nlm.nih.gov/5529388/) | 1970 | Case report | Acta Physiol Latino Am | 靜脈注射 procaine 引起高鐵血紅素血症 |
| [14246695](https://pubmed.ncbi.nlm.nih.gov/14246695/) | 1965 | Case report | Lancet | lignocaine 後發生高鐵血紅素血症 |
| [5644303](https://pubmed.ncbi.nlm.nih.gov/5644303/) | 1968 | 藥物動力學研究 | Am J Obstet Gynecol | procaine 與對胺基苯甲酸通過人類胎盤 |

**其他預測適應症的重點文獻：**

| PMID | 年份 | 類型 | 適應症 | 主要發現 |
|------|-----|------|--------|---------|
| [35480510](https://pubmed.ncbi.nlm.nih.gov/35480510/) | 2022 | 臨床研究 | 肌腱炎 | 1% procaine 神經療法用於棘上肌肌腱病變的肩痛與功能障礙 |
| [23494116](https://pubmed.ncbi.nlm.nih.gov/23494116/) | 2013 | RCT | 肌腱炎 | 比較皮質類固醇與局部麻醉藥注射治療外上髁炎 |
| [18034981](https://pubmed.ncbi.nlm.nih.gov/18034981/) | 2007 | Case report | 過敏性休克 | 對多種「caine」類麻醉藥的嚴重過敏反應 |
| [15777526](https://pubmed.ncbi.nlm.nih.gov/15777526/) | 2005 | Review | 過敏性休克 | Hoigné 症候群為 procaine 青黴素後的假性過敏反應 |

過敏性休克相關文獻多為 procaine 引發過敏或假性過敏反應的報告，屬安全性訊號。甲狀腺機能亢進相關文獻多為 1945–1964 年的舊報告，品質低，無現代對照證據。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66905 | STERILE CONCENTRATE FOR CARDIOPLEGIA INFUSION | 複方 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 有效 |

<!-- licenses:end -->

此為心臟停搏液（心臟手術用）相關產品，與預測的新適應症並無直接關聯。

<!-- review:begin hk-lf-20261225-procaine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Procaine 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | magnesium chloride hexahydrate; potassium chloride; procaine hydrochloride | 1 |
| 註冊證持有商 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-procaine-1 -->

## 安全性考量

- **藥物交互作用**：共查得 17 筆交互作用紀錄，主要包括：
  - **嚴重 (Major)**：Nitrous acid
  - **中度 (Moderate)**：Sulfasalazine，以及多種其他局部麻醉藥（lidocaine、benzocaine、cocaine、tetracaine、oxybuprocaine、cinchocaine）
  - **輕微 (Minor)**：Laronidase、Hyaluronidase、Doxorubicin（含微脂體劑型）
- **知識圖譜標示的潛在禁忌疾病**（來自模型知識圖譜，非仿單內容）：長 QT 症候群、尖端扭轉型心室頻脈、房室傳導阻滯、心血管疾病、腎臟與肝臟疾病、血小板低下、嗜中性白血球低下與顆粒球缺乏症、全身性紅斑狼瘡、重症肌無力、低血壓、缺鉀、丁醯膽鹼酯酶缺乏等。
- 另外，文獻顯示 procaine 可能引起高鐵血紅素血症與過敏／假性過敏反應（含 Hoigné 症候群）。

仿單的警語與禁忌資料目前缺乏，詳細安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 排名最高的預測（高鐵血紅素血症）在文獻中是 procaine 的**不良反應**，不是治療標的，機轉上不合理，且可能造成傷害。排名第 2、5 的相關預測（alpha 型高鐵血紅素血症、高鐵血紅素還原酶缺乏症）同樣不合理，且此類患者對氧化性藥物特別敏感。
- 無任何臨床試驗登記，也缺少仿單與作用機轉資料。
- 較有研究價值的方向是**肌腱炎／肩痛**（L3，有 2022 年臨床研究與 2013 年 RCT）和**纖維肌痛**（L4，僅有舊病例系列），兩者可列為研究問題（Research Question），但 procaine 特異性資料有限。

**若要推進需要：**
- 取得香港衛生署仿單，確認警語、禁忌與核准適應症
- 補齊 procaine 的作用機轉資料
- 針對肌腱炎／肌筋膜疼痛進行系統性文獻回顧，並與 lidocaine 等替代局部麻醉藥比較療效與安全性
- 評估高鐵血紅素血症、過敏反應與心臟傳導異常的風險管理方案
- 確認注射劑型與給藥途徑是否適用於新適應症

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

