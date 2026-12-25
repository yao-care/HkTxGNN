---
layout: default
title: Cocaine
parent: 僅模型預測 (L5)
nav_order: 224
drugbank_id: DB00907
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Cocaine：預測新適應症為馬尾症候群 (Cauda Equina Syndrome)（證據等級 L5）。原適應症：香港許可證未載明核准適應症"
monitor_inn: "Cocaine"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "papillary conjunctivitis", "rhinitis", "irritable bowel syndrome", "anaphylaxis", "neurocirculatory asthenia", "atopic conjunctivitis", "food-dependent exercise-induced anaphylaxis", "pharyngitis"]
---

# Cocaine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **10** 個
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

## Cocaine：從局部麻醉（適應症未載明）到脊髓馬尾症候群
{: .text-alpha }

## 一句話總結

Cocaine（古柯鹼）在香港以眼鼻滴劑形式登記，臨床上曾作為鼻、口、喉手術的局部麻醉劑。
TxGNN 模型預測它可能對**馬尾症候群 (Cauda Equina Syndrome)** 有效，但目前**沒有臨床試驗**，僅有 **1 篇**與藥物無直接關聯的病例報告，實質證據不足；此預測分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未載明核准適應症（藥理資料顯示臨床用於鼻、口、喉手術的局部麻醉） |
| 預測新適應症 | 馬尾症候群 (Cauda Equina Syndrome) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Cocaine 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Cocaine hydrochloride 是一種酯類局部麻醉劑。Cocaine hydrochloride 經由可逆性阻斷鈉離子通道，並阻止產生動作電位所需的鈉離子傳導度短暫上升，而阻止神經纖維的傳導。」英文原文："Cocaine hydrochloride is a local anesthetic of the ester type. Cocaine hydrochloride prevents conduction in nerve fibers by reversibly blocking sodium channels and preventing the transient rise in sodium conductance necessary for generation of an action potential."（[DailyMed: Goprelto (cocaine hydrochloride) prescribing information, LXO US Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f897764-fe30-090a-e063-6294a90af106)，版本日期 2024-11-06；查閱日期 2026-11-19）。根據已知資訊，Cocaine 是局部麻醉劑兼單胺類再攝取抑制劑，藥理資料顯示它作用於血清素 5-HT3 受體與多巴胺轉運體（DAT）。

馬尾症候群是需要手術減壓的壓迫性神經急症，與 Cocaine 的藥理作用沒有可信的機轉連結。唯一檢索到的文獻是腰薦椎椎間盤病變的病例報告，並未使用 Cocaine 治療。因此，高預測分數來自 TxGNN 模型（深度學習），較可能反映模型學到的相關疾病之間的相似性，而非生物學證據，不宜視為有效訊號。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [31528422](https://pubmed.ncbi.nlm.nih.gov/31528422/) | 2019 | 病例報告／文獻回顧 | Surgical Neurology International | 遠端馬尾症候群與腰薦椎椎間盤病變的病例報告，未涉及 Cocaine 治療 |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-50765 | COCAINE HCL EYE/NOSE DROPS 5% | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-cocaine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Cocaine 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | cocaine hydrochloride | 1 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-cocaine-1 -->

## 安全性考量

- **知識圖譜標示之禁忌疾病**（來自藥物－疾病關聯資料，非仿單文字）：癲癇、心臟驟停、心臟傳導疾病、甲狀腺毒症、甲狀腺機能亢進、Graves 病。
- **藥理交互作用**：資料顯示 Cocaine 與 5-HT3A/5-HT3AB 受體及多巴胺轉運體（DAT）有藥理作用，但未提供臨床嚴重度分級。

其他警語與禁忌症資料缺乏，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型（L5），無臨床試驗，唯一文獻與 Cocaine 治療無關，機轉上也無可信連結。
- Cocaine 具心血管與神經方面風險，且知識圖譜顯示多項相關禁忌，風險效益不利。

**若要推進需要：**
- 取得香港衛生署許可證的完整仿單（警語、禁忌、核准適應症）。
- 補齊作用機轉資料，並重新評估與馬尾症候群的任何生物學關聯。
- 補充其他排名較高預測（如鼻炎、咽炎、過敏性休克）的檢討：現有文獻多顯示 Cocaine 造成黏膜損傷而非治療效果，亦不建議推進。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Goprelto (cocaine hydrochloride) prescribing information, LXO US Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f897764-fe30-090a-e063-6294a90af106) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

