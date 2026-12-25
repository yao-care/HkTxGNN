---
layout: default
title: Bromazepam
parent: 僅模型預測 (L5)
nav_order: 133
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Bromazepam：預測新適應症為偏頭痛 (Migraine Disorder)（證據等級 L5）。原適應症：資料未載明"
monitor_inn: "BROMAZEPAM"
predicted_indications: ["migraine disorder"]
---

# Bromazepam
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

## Bromazepam：從（原適應症未載明）到偏頭痛
{: .text-alpha }

## 一句話總結

Bromazepam 是一種苯二氮平類（benzodiazepine）藥物，在香港已有上市許可，但本報告所整理的資料中未載明其核准適應症。
TxGNN 模型預測它可能對**偏頭痛 (Migraine Disorder)** 有效，
目前**沒有臨床試驗或文獻**支持，僅屬模型預測階段。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未載明 |
| 預測新適應症 | 偏頭痛 (Migraine Disorder) |
| TxGNN 預測分數 | 0.9906 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Bromazepam 作用機轉（非官方翻譯）：「GABA 受體 α-2 次單元正向異位調節劑」。英文原文："GABA receptor alpha-2 subunit positive allosteric modulator"（[ChEMBL CHEMBL277062 (bromazepam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL277062)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據一般藥理知識，Bromazepam 屬苯二氮平類，作為 GABA-A 受體的正向異位調節劑，具有抗焦慮、肌肉鬆弛、鎮靜及抗痙攣作用。

與偏頭痛的可能關聯是間接的：降低神經元過度興奮、緩解肌肉緊繃，以及減輕可能誘發或加重發作的焦慮與壓力。

但需要強調，這個關聯目前只是假設，尚未被驗證。苯二氮平類並非偏頭痛的標準治療，且有依賴性、鎮靜，以及類似藥物過度使用的風險。0.9906 的 TxGNN 分數僅代表計算模型的預測結果，不能視為療效證據。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

目前無相關文獻

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-03365 | LEXOTAN TAB 1.5MG | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-03341 | LEXOTAN TAB 3MG | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-25345 | AKAMON TAB 3MG | 單一成分 | STAR MEDICAL SUPPLIES LTD | 有效 |
| HK-25346 | AKAMON TAB 1.5MG | 單一成分 | STAR MEDICAL SUPPLIES LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-bromazepam-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Bromazepam 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | bromazepam | 4 |
| 註冊證持有商 | DKSH HONG KONG LIMITED | 2 |
| 註冊證持有商 | STAR MEDICAL SUPPLIES LTD | 2 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-bromazepam-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前僅有模型預測（L5），沒有任何臨床試驗或文獻支持。
- 苯二氮平類不是偏頭痛的既有療法，且有依賴性與鎮靜等風險，機轉關聯仍屬假設。

**若要推進需要：**
- 取得香港衛生署仿單，確認核准適應症與完整的警語、禁忌症
- 補充詳細的作用機轉資料，釐清與偏頭痛的機轉關聯
- 系統性檢索 Bromazepam 或同類藥物用於偏頭痛的臨床試驗與文獻
- 評估與現有偏頭痛標準治療相比的風險效益，特別是依賴性與藥物過度使用問題

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL277062 (bromazepam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL277062) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

