---
layout: default
title: Sodium Sulfate
parent: 僅模型預測 (L5)
nav_order: 822
drugbank_id: DB09472
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-01
description: "Sodium Sulfate：預測新適應症為消化不良 (Dyspepsia)（證據等級 L5）。原適應症：許可證資料未記載"
monitor_inn: "SODIUM SULFATE"
predicted_indications: ["dyspepsia"]
---

# Sodium Sulfate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Sodium Sulfate：從（原適應症未記載）到消化不良
{: .text-alpha }

## 一句話總結

Sodium Sulfate（硫酸鈉）是一種滲透性鹽類瀉劑，在香港以腸道準備用口服溶液粉劑的形式上市，但目前許可證資料中未記載明確的核准適應症。
TxGNN 模型預測它可能對**消化不良 (Dyspepsia)** 有效，但目前**沒有臨床試驗**，檢索到的 **3 篇文獻**皆為動物或前臨床研究，且與本藥的治療用途無直接關聯，因此證據僅停留在模型預測層級。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 許可證資料未記載 |
| 預測新適應症 | 消化不良 (Dyspepsia) |
| TxGNN 預測分數 | 0.9909 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 polyethylene glycol 3350, sodium sulfate, sodium chloride, potassium chloride, ascorbic acid, sodium ascorbate（含 Sodium Sulfate 的複方） 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「主要作用方式為 polyethylene glycol 3350、sodium sulfate、sodium chloride、potassium chloride、sodium ascorbate 及 ascorbic acid 的滲透作用，可誘發緩瀉效果。」英文原文："The primary mode of action is osmotic action of polyethylene glycol 3350, sodium sulfate, sodium chloride, potassium chloride, sodium ascorbate, and ascorbic acid, which induce a laxative effect."（[DailyMed: Moviprep (polyethylene glycol 3350, sodium sulfate, sodium chloride, potassium chloride, ascorbic acid, sodium ascorbate) prescribing information, Salix Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8ff46193-2a3b-4de0-9572-775dda8cd8b2)，版本日期 2025-10-31；查閱日期 2026-12-01）。根據已知資訊，硫酸鈉是滲透性鹽類瀉劑，常見於腸道準備用的複方口服溶液（例如含聚乙二醇與電解質的產品）。其作用方式是增加腸腔內滲透壓，促進水分滯留與腸道排空。

若要連結到消化不良，只能推測為間接作用，例如影響腸道動力或腸腔滲透壓。這個推論並無實證支持。TxGNN 模型（深度學習）給出的高分（0.9909）可能反映模型從相關疾病之間學到的相似性，並非生物學證據，也不代表已有機轉或臨床上的確認。

需要特別注意：檢索到的 3 篇文獻談的是**葡聚糖硫酸鈉 (Dextran Sodium Sulfate, DSS)**，這是用來在動物身上誘發大腸炎的化學物質，與硫酸鈉是不同的化合物，也不是治療藥物。這些文獻不能視為支持本預測的證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [36614242](https://pubmed.ncbi.nlm.nih.gov/36614242/) | 2023 | 前臨床（動物大腸炎模型） | Int J Mol Sci | Atractylodin 透過 PPARα 活化改善大腸炎；與硫酸鈉的治療用途無直接關聯 |
| [33918638](https://pubmed.ncbi.nlm.nih.gov/33918638/) | 2021 | 前臨床（DSS 誘發腸道損傷、藥動學） | Molecules | 探討 DSS 誘發的腸道損傷對 donepezil 藥動學與胃肌電活動的影響；DSS 並非硫酸鈉 |
| [40391232](https://pubmed.ncbi.nlm.nih.gov/40391232/) | 2025 | 前臨床（動物大腸炎模型、腸道菌群） | J Inflamm Res | 四逆湯透過調節腸道菌群與抑制 AKT1 改善潰瘍性大腸炎；與消化不良治療無直接關聯 |

---

<!-- review:begin hk-lt-20261225-sodium_sulfate-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Sodium Sulfate 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03995004](https://clinicaltrials.gov/study/NCT03995004) | The Effect of Melatonin on Postoperative Pain Reduction After Orthognathic Surgery | Phase 1 | Suspended | 87 | Prince Philip Dental Hospital | 2022-10 – 2024-09 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-sodium_sulfate-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-35934 | KLEAN-PREP | 複方 | TREASURE MOUNTAIN DEVELOPMENT CO LTD | 有效 |
| HK-41626 | FORTRANS POWDER FOR ORAL SOL | 複方 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 有效 |
| HK-64391 | GI KLEAN POWDER FOR ORAL SOLUTION | 複方 | ELIXIRPLUS PHARMA COMPANY LIMITED | 有效 |
| HK-38577 | PEG-LYTE POWDER FOR ORAL SOLUTION | 複方 | TRENTON-BOMA LTD | 有效 |
| HK-68345 | ISOCOLAN POWDER FOR ORAL SOLUTION | 複方 | TREASURE MOUNTAIN DEVELOPMENT CO LTD | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-sodium_sulfate-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Sodium Sulfate 在資料中有 5 項註冊，其中 5 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | macrogol 3350; potassium chloride; sodium bicarbonate; sodium chloride; sodium sulfate | 2 |
| 有效成分組合（註冊名單原文） | macrogol 4000; potassium chloride; sodium bicarbonate; sodium chloride; sodium sulfate | 2 |
| 有效成分組合（註冊名單原文） | macrogol; potassium chloride; sodium bicarbonate; sodium chloride; sodium sulfate anhydrous | 1 |
| 註冊證持有商 | TREASURE MOUNTAIN DEVELOPMENT CO LTD | 2 |
| 註冊證持有商 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 1 |
| 註冊證持有商 | ELIXIRPLUS PHARMA COMPANY LIMITED | 1 |
| 註冊證持有商 | TRENTON-BOMA LTD | 1 |
| 製劑類別 | 複方 | 5 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 5 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-sodium_sulfate-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自藥物－疾病關聯資料，並非仿單文字）：包含腸阻塞／腸梗阻、麻痺性腸阻塞、毒性巨結腸、闌尾炎、胃輕癱、慢性腹瀉疾病、腎臟疾病、無尿、低血鉀、高血鈣、房室傳導阻滯、癲癇、鐮刀型貧血、艱難梭菌結腸炎等。
- **藥物交互作用**：共查得 100 筆，以下為部分範例：
  - 重度：Amiodarone
  - 中度：Abarelix、Abiraterone、Acetazolamide、Salbutamol、Amiloride、Amitriptyline、Aripiprazole 等

仿單的警語與禁忌資料目前未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自網路模型（L5），無任何臨床試驗，且檢索到的文獻皆涉及 DSS 而非硫酸鈉，不構成有效證據。
- 缺乏作用機轉與原適應症資料，且藥物本身是腸道準備用瀉劑，用於消化不良的合理性與安全性（例如電解質紊亂、腸阻塞風險）都尚未釐清。

**若要推進需要：**
- 補充香港許可證的核准適應症與仿單警語、禁忌資料
- 取得 DrugBank 的作用機轉資料
- 重新檢索針對硫酸鈉（非 DSS）與消化不良的文獻與臨床試驗
- 釐清瀉劑劑量與消化不良治療情境是否相容，並評估電解質與腸道安全性風險

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Moviprep (polyethylene glycol 3350, sodium sulfate, sodium chloride, potassium chloride, ascorbic acid, sodium ascorbate) prescribing information, Salix Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8ff46193-2a3b-4de0-9572-775dda8cd8b2) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 5 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

