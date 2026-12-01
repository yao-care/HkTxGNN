---
layout: default
title: Baricitinib
parent: 僅模型預測 (L5)
nav_order: 95
evidence_level: L5
indication_count: 2
monitor_inn: "BARICITINIB"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome"]
last_modified_at: 2026-11-24
description: "Baricitinib：預測新適應症為脈絡膜缺損性小眼症-肢根型發育不良症候群 (colobomatous microphthalmia-rhizomelic dysplasia syndrome)（證據等級 L5）。香港藥劑製品註冊：2 張（有效 2 張）"
---

# Baricitinib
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

## Baricitinib：JAK 抑制劑 → 脈絡膜缺損性小眼症-肢根型發育不良症候群 (colobomatous microphthalmia-rhizomelic dysplasia syndrome)
{: .text-alpha }

## 一句話總結

Baricitinib 是一種 JAK1/JAK2 抑制劑，目前已在香港上市。
TxGNN 模型預測它可能對**脈絡膜缺損性小眼症-肢根型發育不良症候群 (colobomatous microphthalmia-rhizomelic dysplasia syndrome)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 脈絡膜缺損性小眼症-肢根型發育不良症候群 (colobomatous microphthalmia-rhizomelic dysplasia syndrome) |
| TxGNN 預測分數 | 0.9994 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Baricitinib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Baricitinib 是一種 Janus 激酶（JAK）抑制劑。JAK 是細胞內酵素，負責傳遞細胞膜上細胞激素或生長因子與受體交互作用所產生的訊號，以影響造血及免疫細胞功能的細胞過程。」英文原文："Baricitinib is a Janus kinase (JAK) inhibitor. JAKs are intracellular enzymes which transmit signals arising from cytokine or growth factor-receptor interactions on the cellular membrane to influence cellular processes of hematopoiesis and immune cell function."（[DailyMed: Olumiant (baricitinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=866e9f35-9035-4581-a4b1-75a621ab55cf)，版本日期 2026-10-09；查閱日期 2026-11-19）。已知 baricitinib 屬於 JAK1/JAK2 抑制劑，透過干擾 JAK-STAT 訊號傳導發揮免疫調節作用。

然而，根據本報告所整理的資料，無法建立 JAK-STAT 訊號與這個罕見發育症候群（眼部缺損、小眼症、肢根型骨骼發育不良）之間的生物學關聯。先天性發育異常通常源自胚胎發育期的結構形成缺陷，一般不預期會對免疫調節型 JAK 抑制有反應。

因此，這個高分預測較可能反映模型網路鄰近性的假象，而非真實的藥理作用，只能視為提供假說的訊號。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

目前無相關文獻

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65664 | OLUMIANT TABLETS 4MG | 單一成分 | ELI LILLY ASIA, INC. | 有效 |
| HK-65663 | OLUMIANT TABLETS 2MG | 單一成分 | ELI LILLY ASIA, INC. | 有效 |

<!-- licenses:end -->

## 安全性考量

- **藥物交互作用**：共查得 100 筆交互作用紀錄，以下為部分主要項目：
  - 重大 (Major)：Hydrocortisone、Triamcinolone、Betamethasone、Budesonide、Dexamethasone、Prednisolone、Prednisone 等皮質類固醇，以及 Deferiprone、Ibritumomab tiuxetan、Iobenguane (I-131)、Tositumomab (I-131)
  - 中度 (Moderate)：Morphine、Acetylsalicylic acid、Nitisinone、Opium
  - 輕微 (Minor)：各種鋅製劑（Zinc acetate、gluconate、sulfate）

其他警語與禁忌症資料，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 僅有 TxGNN 模型的高分預測（0.9994），沒有任何臨床試驗或文獻直接研究此疾病，證據等級為 L5。
- 無法從現有資料建立機轉上的合理連結，且此為先天發育性疾病，不太可能對免疫調節藥物有反應。

**若要推進需要：**
- 完整的作用機轉資料，並釐清 JAK-STAT 訊號與此症候群致病機轉的關聯
- 前臨床研究（如細胞或動物模型）驗證生物學合理性
- 原廠仿單的警語與禁忌症，以進行安全性評估
- 針對發育性疾病族群（含孕期致畸風險）的安全性評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Olumiant (baricitinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=866e9f35-9035-4581-a4b1-75a621ab55cf) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

