---
layout: default
title: Adalimumab
parent: 僅模型預測 (L5)
nav_order: 24
evidence_level: L5
indication_count: 3
monitor_inn: "ADALIMUMAB"
predicted_indications: ["hypermobility of coccyx", "Kummell disease", "vertebral disease"]
last_modified_at: 2026-11-24
description: "Adalimumab：預測新適應症為尾骨過度活動 (hypermobility of coccyx)（證據等級 L5）。香港藥劑製品註冊：12 張（有效 10 張）"
---

# Adalimumab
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

## Adalimumab：TNF-α 抑制劑（單株抗體） → 尾骨過度活動 (hypermobility of coccyx)
{: .text-alpha }

## 一句話總結

Adalimumab 是一種抗 TNF-α 的生物製劑，已在香港有多張有效許可證。
TxGNN 模型預測它可能對**尾骨過度活動 (hypermobility of coccyx)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅屬於模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 尾骨過度活動 (hypermobility of coccyx) |
| TxGNN 預測分數 | 0.9977 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 10 張／共 12 張） |
| 許可證數 | 12 張（有效 10 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Adalimumab 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Adalimumab 產品可專一性地與 TNF-alpha 結合，並阻斷其與 p55 及 p75 細胞表面 TNF 受體的交互作用。在補體存在下，adalimumab 產品於體外亦可溶解表面表現 TNF 的細胞。」英文原文："Adalimumab products bind specifically to TNF-alpha and block its interaction with the p55 and p75 cell surface TNF receptors. Adalimumab products also lyse surface TNF expressing cells in vitro in the presence of complement."（[DailyMed: Simlandi (adalimumab-ryvk) prescribing information, Teva Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12f609c9-2088-bb05-e063-6394a90a9ecc)，版本日期 2026-11-11；查閱日期 2026-11-19）。Adalimumab 屬於抗 TNF-α 的生物製劑，這類藥物的作用是阻斷發炎訊號，用於免疫相關的發炎性疾病。

尾骨過度活動屬於力學或結構性的問題，並非以 TNF 驅動的發炎為主要成因。因此就目前資料來看，抗 TNF 的機轉與這個疾病之間，並沒有明確的關聯。

高預測分數僅代表模型的計算結果，不等於有臨床依據。在缺乏任何研究佐證的情況下，這個預測應視為待驗證的假說。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66711 | AMGEVITA SOLUTION FOR INJECTION IN PRE-FILLED PEN 40MG/0.8ML | 單一成分 | AMGEN HONG KONG LIMITED | 有效 |
| HK-67359 | HULIO SOLUTION FOR INJECTION IN PRE-FILLED PEN 40MG/0.8ML | 單一成分 | PRIMEDICA LIMITED | 有效 |
| HK-66712 | AMGEVITA SOLUTION FOR INJECTION IN PRE-FILLED SYRINGE 40MG/0.8ML | 單一成分 | AMGEN HONG KONG LIMITED | 有效 |
| HK-65215 | HUMIRA SOLUTION FOR INJECTION IN PRE-FILLED PEN 40MG/0.4ML | 單一成分 | ABBVIE LIMITED | 有效 |
| HK-65214 | HUMIRA SOLUTION FOR INJECTION IN PRE-FILLED SYRINGE 40MG/0.4ML | 單一成分 | ABBVIE LIMITED | 有效 |

上表列出其中 5 張（共 12 張）。

<!-- licenses:end -->

## 安全性考量

- **藥物交互作用**：共查得 100 筆交互作用紀錄，以下為部分主要項目：
  - 重大 (Major)：Betamethasone、Budesonide、Dexamethasone、Hydrocortisone、Prednisolone、Prednisone、Triamcinolone 等皮質類固醇，以及 Deferiprone、Ibritumomab tiuxetan 等
  - 中度 (Moderate)：Metronidazole、Tinidazole、Rosuvastatin、Simvastatin
  - 輕微 (Minor)：各種鋅製劑（Zinc acetate、Zinc gluconate、Zinc sulfate）

其他警語與禁忌症資料，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 這個預測只來自模型計算，沒有臨床試驗或文獻佐證，抗 TNF 的機轉也與力學性尾骨疾病缺乏明確關聯。

**若要推進需要：**
- 確認尾骨過度活動是否存在發炎或 TNF 相關的病理機轉
- 取得任何直接研究此疾病的臨床或前臨床證據
- 補充 Adalimumab 的作用機轉資料及香港仿單的警語與禁忌症

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Simlandi (adalimumab-ryvk) prescribing information, Teva Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12f609c9-2088-bb05-e063-6394a90a9ecc) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

