---
layout: default
title: Benazepril Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 115
evidence_level: L5
indication_count: 4
drugbank_id: DB00542
monitor_inn: "Benazepril"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome"]
last_modified_at: 2026-12-22
description: "Benazepril Hydrochloride：預測新適應症為惡性高血壓腎病 (malignant hypertensive renal disease)（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Benazepril Hydrochloride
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

## Benazepril Hydrochloride: 惡性高血壓腎病 (malignant hypertensive renal disease)
{: .text-alpha }

## 一句話總結

Benazepril Hydrochloride 是一種血管張力素轉化酶（ACE）抑制劑，在香港已有單一成分的許可證。
TxGNN 模型預測它可能對**惡性高血壓腎病 (malignant hypertensive renal disease)** 有效。
目前**沒有臨床試驗，也沒有直接相關的文獻**，證據僅來自模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 惡性高血壓腎病 (malignant hypertensive renal disease) |
| TxGNN 預測分數 | 0.9965 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Benazepril Hydrochloride 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Benazepril 及 benazeprilat 在人體受試者及動物中抑制血管收縮素轉化酶（ACE）。Benazeprilat 的 ACE 抑制活性遠大於 benazepril。ACE 是一種肽基二肽酶，催化血管收縮素 I 轉化為血管收縮物質血管收縮素 II。」英文原文："Benazepril and benazeprilat inhibit angiotensin-converting enzyme (ACE) in human subjects and animals. Benazeprilat has much greater ACE inhibitory activity than does benazepril. ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II."（[DailyMed: Lotensin (benazepril hydrochloride) prescribing information, Validus Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2abb091b-a53e-46b0-9b84-e5ee8f2bdd8e)，版本日期 2025-09-30；查閱日期 2026-12-22）。不過 benazepril 屬於 ACE 抑制劑，一般認為可降低血管張力素 II 所介導的血管收縮，並降低腎絲球內壓力，因此與高血壓相關腎病在生物學上有合理的連結。

惡性高血壓是高血壓急症，腎素－血管張力素系統（RAS）活化是其病理的核心之一。ACE 抑制劑並非急性期的首選治療，但在血壓穩定後，可能對長期腎臟保護有幫助。

需要強調的是，這個推論目前只建立在模型的高預測分數上，沒有任何臨床試驗或文獻佐證，應視為待驗證的假說。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-57852 | FORTEKOR TAB 2.5MG (VET) | 單一成分 | DCH AURIGA (HONG KONG) LIMITED - UNIVERSAL DIVISION | 有效 |
| HK-59960 | FORTEKOR FLAVOUR TAB 5MG (VET) | 單一成分 | DCH AURIGA (HONG KONG) LIMITED - UNIVERSAL DIVISION | 有效 |
| HK-59961 | FORTEKOR FLAVOUR TAB 20MG (VET) | 單一成分 | DCH AURIGA (HONG KONG) LIMITED - UNIVERSAL DIVISION | 有效 |

<!-- licenses:end -->

以上三張許可證的品名均標示為獸醫用途（VET），持證商為 DCH Auriga (Hong Kong) Limited - Universal Division，狀態皆為有效。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 本預測只有模型分數支持，沒有臨床試驗或直接相關文獻，證據等級為 L5。
- 香港現有的許可證均為獸醫用途產品，無法作為人類使用的依據，且缺乏作用機轉與安全性資料。

**若要推進需要：**
- 補充 benazepril 的作用機轉資料（例如查詢 DrugBank）。
- 取得香港衛生署人用產品的仿單，完成警語與禁忌症的安全性篩選。
- 系統性搜尋 ACE 抑制劑用於惡性高血壓腎病的臨床試驗與文獻。
- 評估在血壓穩定後使用於長期腎臟保護的可行性，並確認低血壓與腎功能惡化等風險的監測計畫。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lotensin (benazepril hydrochloride) prescribing information, Validus Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2abb091b-a53e-46b0-9b84-e5ee8f2bdd8e) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lotensin (benazepril hydrochloride) prescribing information, Validus Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2abb091b-a53e-46b0-9b84-e5ee8f2bdd8e) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

