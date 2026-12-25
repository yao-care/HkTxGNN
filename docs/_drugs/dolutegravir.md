---
layout: default
title: Dolutegravir
parent: 僅模型預測 (L5)
nav_order: 290
evidence_level: L5
indication_count: 3
monitor_inn: "DOLUTEGRAVIR"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-11-24
description: "Dolutegravir：預測新適應症為貓後天免疫缺陷症候群 (Feline Acquired Immunodeficiency Syndrome)（證據等級 L5）。原適應症：知識圖譜中記錄的關聯為 HIV 感染、AIDS"
---

# Dolutegravir
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Dolutegravir：從 HIV 感染到貓後天免疫缺陷症候群
{: .text-alpha }

## 一句話總結

Dolutegravir 是一種 HIV 整合酶抑制劑，知識圖譜中記錄的原適應症為 HIV 感染與 AIDS。
TxGNN 模型預測它可能對**貓後天免疫缺陷症候群 (Feline Acquired Immunodeficiency Syndrome)** 有效，
但目前**無臨床試驗**，僅有 **1 篇**動物（獸醫）研究文獻，屬於模型預測階段的證據。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜中記錄的關聯為 HIV 感染、AIDS（香港許可證資料未載明核准適應症文字） |
| 預測新適應症 | 貓後天免疫缺陷症候群 (Feline Acquired Immunodeficiency Syndrome) |
| TxGNN 預測分數 | 0.9985 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Dolutegravir 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Dolutegravir為一種HIV-1抗反轉錄病毒藥物。[…] Dolutegravir藉由與整合酶活性位點結合，阻斷反轉錄病毒DNA整合過程中的股轉移步驟（此步驟為HIV複製週期所必需），從而抑制HIV整合酶。使用純化HIV-1整合酶及預處理受質DNA進行的股轉移生化試驗所得IC 50 值為2.7 nM及12.6 nM。」英文原文："Dolutegravir is an HIV-1 antiretroviral agent. […] Dolutegravir inhibits HIV integrase by binding to the integrase active site and blocking the strand transfer step of retroviral DNA integration which is essential for the HIV replication cycle. Strand transfer biochemical assays using purified HIV-1 integrase and pre-processed substrate DNA resulted in IC 50 values of 2.7 nM and 12.6 nM."（[DailyMed: Tivicay (dolutegravir sodium) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=63df5af3-b8ac-4e76-9830-2dbb340af922)，版本日期 2026-08-25；查閱日期 2026-11-19）。根據已知的藥物類別，dolutegravir 屬於 HIV-1 整合酶鏈轉移抑制劑（INSTI），透過阻斷病毒 DNA 嵌入宿主基因體而抑制複製。

貓免疫缺陷病毒 (FIV) 與 HIV 同屬慢病毒，其整合酶在結構上相近，因此從類別層面看，抑制整合酶在生物學上有合理性。TxGNN 的高分很可能反映它與 HIV 疾病的相似性，並非獨立的臨床證據。

需注意：這是獸醫適應症，無法直接轉換為人類藥物再利用機會。此外，僅有的一篇 2023 年研究（PMID 37112803）評估的是 dolutegravir 合併 tenofovir、emtricitabine 的複方療法在 FIV 感染貓的藥動學與臨床結果，屬於合併用藥的獸醫研究，且本次資料僅取得摘要的部分內容。

預測排名第 2 的「猴免疫缺陷病毒感染 (SIV)」雖有較多猴類動物研究，但同樣是動物模型，主要是驗證 dolutegravir 既有的抗反轉錄病毒機轉；第 3 名的神經發育障礙則完全沒有機轉關聯與證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [37112803](https://pubmed.ncbi.nlm.nih.gov/37112803/) | 2023 | 獸醫/前臨床研究 | Viruses | 在 FIV 感染的家貓中評估 dolutegravir、tenofovir、emtricitabine 複方抗病毒療法的藥動學與臨床結果；設計細節尚待確認 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-63516 | TIVICAY TABLETS 50MG | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-66511 | DOVATO TABLETS | 複方 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-64012 | TRIUMEQ TABLETS | 複方 | GLAXOSMITHKLINE LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證的持有者為 GLAXOSMITHKLINE LIMITED。

<!-- review:begin hk-lic-20261201s-dolutegravir-1 -->

> **查核更正（2026-12-01）**：原文為「以上 3 張許可證皆為有效狀態，持有者為 GLAXOSMITHKLINE LIMITED。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-dolutegravir-1 -->

<!-- review:begin hk-lf-20261225-dolutegravir-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Dolutegravir 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | dolutegravir (as sodium) | 1 |
| 有效成分組合（註冊名單原文） | dolutegravir (as sodium); lamivudine | 1 |
| 有效成分組合（註冊名單原文） | abacavir (as sulfate); dolutegravir (as sodium); lamivudine | 1 |
| 註冊證持有商 | GLAXOSMITHKLINE LIMITED | 3 |
| 製劑類別 | 複方 | 2 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-dolutegravir-1 -->

## 安全性考量

- **藥物交互作用**：本報告彙整的資料共記錄 62 筆交互作用，以下為部分範例：
  - **重大 (Major)**：含鋁、鈣、鎂、鐵的製劑，例如氫氧化鋁、碳酸鈣、檸檬酸鈣、葡萄糖酸鈣、碳酸鎂、檸檬酸鎂、鐵、高嶺土 (Kaolin)、Attapulgite、Magaldrate。這類多價陽離子可能影響整合酶抑制劑的吸收，用藥時間需與仿單核對。
  - **輕微 (Minor)**：Aprepitant、Cimetidine、Clarithromycin、Clotrimazole、Dexamethasone。

其他警語與禁忌資料請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 證據僅限於一篇獸醫前臨床研究，且無任何針對該疾病的臨床試驗，依規則證據等級為 L5（前述研究為合併療法，屬間接證據）。
- 預測的適應症為貓的疾病，不屬於人類藥物再利用範疇，高 TxGNN 分數主要反映與 HIV 的相似性。

**若要推進需要：**
- 確認是否有獸醫用藥的開發需求與法規途徑（人用藥品在動物的使用不在本評估範圍）。
- 取得 dolutegravir 完整的作用機轉資料及 FIV 整合酶的直接抑制數據。
- 取得香港仿單的核准適應症、警語與禁忌資料。
- 若目標為人類適應症，建議改以其他預測適應症或與 HIV 相關的新族群重新評估。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Tivicay (dolutegravir sodium) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=63df5af3-b8ac-4e76-9830-2dbb340af922) |
| 2026-12-01 | 「以上 3 張皆有效」→ 只留持有者 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

