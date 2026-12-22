---
layout: default
title: Econazole Nitrate
parent: 僅模型預測 (L5)
nav_order: 367
evidence_level: L5
indication_count: 2
drugbank_id: DB01127
monitor_inn: "Econazole"
predicted_indications: ["ectothrix infectious disease", "endothrix infectious disease"]
last_modified_at: 2026-12-23
description: "Econazole Nitrate：預測新適應症為毛髮外生型感染 (ectothrix infectious disease)（證據等級 L5）。香港藥劑製品註冊：16 張（有效 16 張）"
---

# Econazole Nitrate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Econazole Nitrate: 毛髮外生型感染 (ectothrix infectious disease)
{: .text-alpha }

## 一句話總結

Econazole Nitrate 是咪唑類（imidazole）抗黴菌藥，在香港已有多種製劑上市。
TxGNN 模型預測它可能對**毛髮外生型感染 (ectothrix infectious disease)** 有效。
目前**沒有臨床試驗和文獻**支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 毛髮外生型感染 (ectothrix infectious disease) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 16 張／共 16 張） |
| 許可證數 | 16 張（有效 16 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Econazole Nitrate 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Ecoza 局部用泡沫劑是一種唑類抗真菌藥。[…] Econazole nitrate 是一種唑類抗真菌劑，可抑制真菌細胞色素 P-450 介導的 14α-羊毛固醇去甲基酶。此酶的功能是將羊毛固醇轉化為麥角固醇。14α-甲基固醇的累積與其後真菌細胞壁中麥角固醇的流失相關，且可能是 econazole 抑制真菌活性的原因。」英文原文："Ecoza topical foam is an azole antifungal. […] Econazole nitrate, an azole antifungal agent, inhibits fungal cytochrome P-450-mediated 14 alpha-lanosterol demethylase enzyme. This enzyme functions to convert lanosterol to ergosterol. The accumulation of 14 alpha-methyl sterols correlates with the subsequent loss of ergosterol in the fungal cell wall and may be responsible for the fungistatic activity of econazole."（[DailyMed: Ecoza (econazole nitrate) prescribing information, Resilia Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0bb5fa27-32ed-ed13-e063-6394a90a1577)，版本日期 2023-12-04；查閱日期 2026-12-22）。以下說明依據一般藥理知識，而非本次彙整的資料。Econazole 屬咪唑類抗黴菌藥，可抑制羊毛固醇 14-α-去甲基酶（CYP51），干擾黴菌細胞膜麥角固醇的合成。它對毛癬菌屬（Trichophyton）、小孢子菌屬（Microsporum）等皮癬菌有活性。

毛髮外生型感染是皮癬菌侵犯毛髮的一種型態，孢子（arthroconidia）形成於毛幹外側。因此從抗黴菌活性來看，這個預測在機轉上有其合理性。

不過，藥物遞送是主要限制。外用 econazole 預期難以充分穿透毛囊以清除感染，而頭癬（tinea capitis）一般需要系統性治療，例如 griseofulvin 或 terbinafine。外用劑型頂多作為輔助，用於減少脫屑與傳播。

另一項同樣列於預測清單的疾病是毛髮內生型感染 (endothrix infectious disease)，分數為 0.9997。其孢子位於毛幹內部，外用藥更難達到有效濃度，外用單一療法預期不足。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-34621 | ECONAZOLE SUPP 150MG "YUNG SHIN" | 單一成分 | YUNG SHIN CO LTD | 有效 |
| HK-36295 | ECOMI VAGINAL PESSARIES 150MG | 單一成分 | CNW (HK) LTD | 有效 |
| HK-57772 | ZYME SOLUTION 10MG/ML | 單一成分 | HITPHARM PHARMACEUTICAL CO LTD | 有效 |
| HK-58828 | EKONA VAGINAL SUPP 150MG | 單一成分 | WINGS PHARMACEUTICAL LTD | 有效 |
| HK-18547 | ECONSONE CREAM | 複方 | WILCOME PHARMACEUTICAL CO LTD | 有效 |

上表列出其中 5 張（共 16 張）。

<!-- licenses:end -->

香港目前有此成分的有效許可證，市場狀態為已上市。有效許可證包含單方製劑與複方製劑。本次彙整的資料未記錄各許可證的核准適應症文字與劑型。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前僅有模型預測，沒有任何直接研究此疾病的臨床試驗或文獻，證據等級為 L5。
- 外用劑型難以穿透毛囊與毛幹，而這類感染的標準治療是系統性抗黴菌藥，臨床價值有限。

**若要推進需要：**
- 補充詳細的作用機轉資料，並確認對相關皮癬菌的活性
- 搜尋並評估外用咪唑類藥物用於頭癬（毛髮外生型感染）的臨床或體外研究
- 評估外用 econazole 作為系統性療法輔助用藥（如減少脫屑與傳播）的可行性
- 取得香港許可證的仿單，完成警語、禁忌症與藥物交互作用的安全性審查

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ecoza (econazole nitrate) prescribing information, Resilia Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0bb5fa27-32ed-ed13-e063-6394a90a1577) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ecoza (econazole nitrate) prescribing information, Resilia Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0bb5fa27-32ed-ed13-e063-6394a90a1577) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

