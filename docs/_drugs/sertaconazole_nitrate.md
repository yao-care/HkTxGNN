---
layout: default
title: Sertaconazole Nitrate
parent: 僅模型預測 (L5)
nav_order: 959
evidence_level: L5
indication_count: 2
drugbank_id: DB01153
monitor_inn: "Sertaconazole"
predicted_indications: ["ectothrix infectious disease", "endothrix infectious disease"]
last_modified_at: 2026-12-23
description: "Sertaconazole Nitrate：預測新適應症為毛髮外生型感染 (ectothrix infectious disease)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Sertaconazole Nitrate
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

## Sertaconazole Nitrate: 毛髮外生型感染 (ectothrix infectious disease)
{: .text-alpha }

## 一句話總結

Sertaconazole Nitrate 是一種咪唑類（imidazole）抗真菌藥，在香港以乳膏與陰道栓劑上市。
TxGNN 模型預測它可能對**毛髮外生型感染 (ectothrix infectious disease)** 有效。
目前**沒有任何臨床試驗或文獻**直接支持這個方向，證據僅來自模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 毛髮外生型感染 (ectothrix infectious disease) |
| TxGNN 預測分數 | 0.9959 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Sertaconazole Nitrate 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Sertaconazole nitrate 是一種唑類抗真菌藥。[…] Sertaconazole 為唑類抗真菌藥，可抑制真菌細胞色素 P-450 介導的 14 alpha-羊毛固醇去甲基酶。此酶的功能是將羊毛固醇轉化為麥角固醇。麥角固醇是真菌細胞膜的關鍵成分，缺乏此成分會使細胞質中的關鍵成分自細胞滲漏，從而導致真菌細胞損傷。」英文原文："Sertaconazole nitrate is an azole antifungal. […] Sertaconazole, an azole antifungal agent, inhibits fungal cytochrome P-450-mediated 14 alpha-lanosterol demethylase enzyme. This enzyme functions to convert lanosterol to ergosterol. Ergosterol is a key component of fungal cell membranes and lack of this component leads to fungal cell injury by leakage of key constituents in the cytoplasm from the cell."（[DailyMed: Ertaczo (sertaconazole nitrate) prescribing information, Coral Way Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6fa8dc4-2620-474e-a9b4-6657d9cbfa96)，版本日期 2026-11-17；查閱日期 2026-12-22）。以下是依一般藥理知識所做的說明，並非來自本次彙整的資料。

Sertaconazole 是咪唑類抗真菌藥，抑制羊毛固醇 14-α 去甲基酶（lanosterol 14-alpha-demethylase），阻斷麥角固醇（ergosterol）合成，進而破壞真菌細胞膜。它對皮癬菌（dermatophytes）有活性。毛髮外生型感染是皮癬菌侵犯毛髮的一種型態，孢子位於毛幹外側，常見致病菌如犬小孢子菌（*Microsporum canis*）。因此從作用標的來看，這個預測在機轉上說得通。

不過有一個重要限制：藥物遞送。外用唑類藥物通常難以在感染的毛囊中達到足夠濃度，毛髮感染的標準治療多為全身性抗真菌藥。目前香港上市的劑型是乳膏與陰道栓劑，與毛髮感染所需的給藥途徑並不吻合。

模型另一項預測是毛髮內生型感染 (endothrix infectious disease)，分數為 0.9956，同樣沒有任何直接證據。在這類感染中，孢子位於毛幹內部，外用藥更難到達。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-50619 | ZALAIN CREAM 2% | 單一成分 | LEON MEDICAL SUPPLIES LIMITED | 有效 |
| HK-51145 | ZALAIN VAGINAL SUPP 300MG | 單一成分 | LEON MEDICAL SUPPLIES LIMITED | 有效 |

<!-- licenses:end -->

Sertaconazole Nitrate 在香港為單一成分製劑，市場狀態為已上市，目前持有的許可證皆為有效。上市劑型為乳膏與陰道栓劑，兩者皆為局部給藥。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前只有模型預測分數，沒有針對此疾病的臨床試驗或文獻，證據等級為 L5。
- 雖然抗真菌機轉合理，但外用劑型難以到達毛髮內部的感染部位，與標準的全身性治療也有落差。

**若要推進需要：**
- 補齊 Sertaconazole 的作用機轉資料，以及香港仿單的警語與禁忌資料。
- 搜尋並評估外用唑類藥物治療頭癬（毛髮皮癬菌感染）的體外或臨床研究。
- 評估藥物在毛囊的穿透性與遞送方式，例如是否適合作為全身性治療的輔助用藥。
- 若有意推進，先設計小規模探索性研究，確認療效訊號後再考慮更大型試驗。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ertaczo (sertaconazole nitrate) prescribing information, Coral Way Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6fa8dc4-2620-474e-a9b4-6657d9cbfa96) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ertaczo (sertaconazole nitrate) prescribing information, Coral Way Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6fa8dc4-2620-474e-a9b4-6657d9cbfa96) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

