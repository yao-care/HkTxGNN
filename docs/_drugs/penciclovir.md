---
layout: default
title: Penciclovir
parent: 僅模型預測 (L5)
nav_order: 676
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Penciclovir：預測新適應症為肝片吸蟲症 (Fascioliasis)（證據等級 L5）。原適應症：唇疱疹 (herpes labialis)"
monitor_inn: "Penciclovir"
predicted_indications: ["fascioliasis"]
---

# Penciclovir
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

## Penciclovir：從唇疱疹到寄生蟲感染（肝片吸蟲症）
{: .text-alpha }

## 一句話總結

Penciclovir 是一種核苷類抗病毒藥物，原本用於治療唇疱疹（herpes labialis）。
TxGNN 模型預測它可能對**肝片吸蟲症 (Fascioliasis)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅屬於模型的計算預測，生物學上也找不到合理的作用機轉。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 唇疱疹 (herpes labialis) |
| 預測新適應症 | 肝片吸蟲症 (Fascioliasis) |
| TxGNN 預測分數 | 0.9906 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Penciclovir 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Penciclovir 是一種對 α 疱疹病毒具活性的抗病毒藥物。[…] Penciclovir 對第 1 型（HSV-1）及第 2 型（HSV-2）單純疱疹病毒具有抑制活性。於受 HSV-1 或 HSV-2 感染的細胞中，病毒的胸苷激酶會將 penciclovir 磷酸化為單磷酸形式，再由細胞激酶轉化為活性形式 penciclovir 三磷酸。」英文原文："Penciclovir is an antiviral agent active against alpha herpes viruses. […] Penciclovir has inhibitory activity against herpes simplex virus types 1 (HSV-1) and 2 (HSV-2). In cells infected with HSV-1 or HSV-2, the viral thymidine kinase phosphorylates penciclovir to a monophosphate form that, in turn, is converted by cellular kinases to the active form penciclovir triphosphate."（[DailyMed: Denavir (penciclovir) prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=61229829-55a0-4d6f-a423-4b48a2b4d8e5)，版本日期 2018-11-26；查閱日期 2026-11-19）。根據已知的藥理知識，Penciclovir 是鳥苷（guanosine）核苷類似物，需先被病毒的胸苷激酶（thymidine kinase）磷酸化，再抑制病毒 DNA 聚合酶，因此對疱疹病毒有選擇性。

肝片吸蟲是一種寄生性吸蟲，沒有類似病毒胸苷激酶的活化途徑，因此 Penciclovir 的作用機轉無法合理延伸到這個疾病。原適應症（病毒感染）與預測新適應症（寄生蟲感染）在生物學上並無明顯關聯，0.9906 的分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。

**其他預測適應症（同樣僅為計算預測，皆無臨床試驗與文獻，證據等級 L5，建議 Hold）：**

| 排名 | 預測適應症 | TxGNN 分數 | 機轉評估 |
|------|-----------|-----------|---------|

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-57161 | BF-ERASEVIR CREAM 1% | 單一成分 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL… | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-penciclovir-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Penciclovir 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | penciclovir | 1 |
| 註冊證持有商 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL LABORATORIES LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-penciclovir-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測適應症均只有模型分數，沒有臨床試驗或文獻，證據等級為 L5。
- 對於首位的肝片吸蟲症，以及其他寄生蟲與細菌感染類預測，Penciclovir 的作用機轉（依賴病毒胸苷激酶）並不適用；間皮瘤類僅有需要基因療法配合的推測性連結。

**若要推進需要：**
- 取得詳細的作用機轉資料（MOA），並重新評估機轉連結。
- 進行體外（in vitro）試驗，確認是否對目標寄生蟲或腫瘤細胞有任何活性。
- 取得香港仿單的警語、禁忌與核准適應症資料，供後續安全性評估。
- 若仍要探索，建議優先考量原適應症（疱疹病毒感染）周邊的相關用途，而非目前這些預測。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Denavir (penciclovir) prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=61229829-55a0-4d6f-a423-4b48a2b4d8e5) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

