---
layout: default
title: Benazepril
parent: 僅模型預測 (L5)
nav_order: 101
drugbank_id: DB00542
evidence_level: L5
indication_count: 4
monitor_inn: "Benazepril"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome"]
last_modified_at: 2026-11-24
description: "Benazepril：預測新適應症為惡性高血壓腎病變 (malignant hypertensive renal disease)（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Benazepril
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

## Benazepril：血管收縮素轉換酶（ACE）抑制劑 → 惡性高血壓腎病變 (malignant hypertensive renal disease)
{: .text-alpha }

## 一句話總結

Benazepril 是一種 ACE 抑制劑，主要用於血壓相關疾病的治療。
TxGNN 模型預測它可能對**惡性高血壓腎病變 (malignant hypertensive renal disease)** 有效，
但目前**沒有任何臨床試驗與文獻**直接支持這個方向，證據僅來自模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 惡性高血壓腎病變 (malignant hypertensive renal disease) |
| TxGNN 預測分數 | 0.9965 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Benazepril 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Benazepril 及 benazeprilat 在人體受試者及動物中抑制血管收縮素轉化酶（ACE）。Benazeprilat 的 ACE 抑制活性遠大於 benazepril。ACE 是一種肽基二肽酶，催化血管收縮素 I 轉化為血管收縮物質血管收縮素 II。」英文原文："Benazepril and benazeprilat inhibit angiotensin-converting enzyme (ACE) in human subjects and animals. Benazeprilat has much greater ACE inhibitory activity than does benazepril. ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II."（[DailyMed: Lotensin (benazepril hydrochloride) prescribing information, Validus Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2abb091b-a53e-46b0-9b84-e5ee8f2bdd8e)，版本日期 2025-09-30；查閱日期 2026-11-19）。根據藥物分類，Benazepril 屬於 ACE 抑制劑，理論上可抑制腎素—血管收縮素系統（RAS），降低腎絲球內壓力與蛋白尿。

惡性高血壓合併腎臟受損的病程與 RAS 活化有關，而 ACE 抑制劑在慢性腎臟病中的角色已相對確立，因此在生物學上具有合理性。不過，這在本質上是既有降血壓用途的延伸，且本報告所整理的資料中沒有針對此疾病的試驗或文獻，仍屬假說階段。

若要進一步評估，須特別留意高血鉀與急性腎損傷的風險。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-59960 | FORTEKOR FLAVOUR TAB 5MG (VET) | 單一成分 | DCH AURIGA (HONG KONG) LIMITED - UNIVERSAL DIVISION | 有效 |
| HK-59961 | FORTEKOR FLAVOUR TAB 20MG (VET) | 單一成分 | DCH AURIGA (HONG KONG) LIMITED - UNIVERSAL DIVISION | 有效 |
| HK-57852 | FORTEKOR TAB 2.5MG (VET) | 單一成分 | DCH AURIGA (HONG KONG) LIMITED - UNIVERSAL DIVISION | 有效 |

<!-- licenses:end -->

以上 3 張許可證品名皆標示為獸醫用（VET）產品，目前整理的資料中沒有人用製劑的許可證。

<!-- review:begin hk-lf-20261225-benazepril-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Benazepril 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | benazepril hydrochloride | 3 |
| 註冊證持有商 | DCH AURIGA (HONG KONG) LIMITED - UNIVERSAL DIVISION | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-benazepril-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆交互作用紀錄，列出的多為中度等級，主要涉及降血糖藥物，包括胰島素類（如 Insulin human、Insulin glargine、Insulin lispro）、磺醯脲類（Glimepiride、Glipizide、Glyburide、Chlorpropamide、Acetohexamide）、Dapagliflozin、Alogliptin、Exenatide，另有 Hydrocortisone 與 Glycerin。合併使用時應留意血糖變化。

其他警語與禁忌症資料請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高（0.9965），但目前沒有任何直接研究此疾病的臨床試驗或文獻，證據等級為 L5，僅屬研究問題階段。
- 此預測與既有降血壓用途高度重疊，新增價值有限，且需注意高血鉀與腎功能惡化風險。

**若要推進需要：**
- 搜尋並評估 ACE 抑制劑（含 Benazepril）用於惡性高血壓腎病變的臨床與觀察性研究
- 取得詳細的作用機轉資料
- 取得人用製劑的仿單，確認警語與禁忌症
- 制定腎功能與血鉀的監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lotensin (benazepril hydrochloride) prescribing information, Validus Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2abb091b-a53e-46b0-9b84-e5ee8f2bdd8e) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

