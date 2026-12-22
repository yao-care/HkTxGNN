---
layout: default
title: Lactose Monohydrate
parent: 僅模型預測 (L5)
nav_order: 591
evidence_level: L5
indication_count: 10
drugbank_id: DB04465
monitor_inn: "Lactose"
predicted_indications: ["esophageal varices with bleeding", "esophageal varices without bleeding", "varicose disease", "Steel syndrome", "cystinosis", "growth hormone insensitivity syndrome with immune dysregulation 2, autosomal dominant", "mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies", "Immunoerythromyeloid hypoplasia", "familial apolipoprotein C-II deficiency", "hypophosphatasia"]
last_modified_at: 2026-12-22
description: "Lactose Monohydrate：預測新適應症為食道靜脈曲張出血 (esophageal varices with bleeding)（證據等級 L5）。香港藥劑製品註冊：5 張（有效 5 張）"
---

# Lactose Monohydrate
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

## Lactose Monohydrate: 食道靜脈曲張出血 (esophageal varices with bleeding)
{: .text-alpha }

## 一句話總結

乳糖一水合物是一種常見的藥用賦形劑，本身屬於雙糖，在製劑中主要作為填充劑使用。
TxGNN 模型預測它可能與**食道靜脈曲張出血 (esophageal varices with bleeding)** 有關，預測分數為 0.9993。
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，機轉上也找不到合理的連結，證據等級為 L5。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 食道靜脈曲張出血 (esophageal varices with bleeding) |
| TxGNN 預測分數 | 0.9993 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。乳糖一水合物是惰性的藥用賦形劑，也是一種雙糖，不具備已知的血管活性或降低門脈壓的藥理作用。

這個預測在機轉上缺乏可信的支持。一種可能的解釋是模型把乳糖與乳果糖 (lactulose) 混淆。乳果糖是另一種化合物，用於與門脈高壓相關的肝性腦病變，但兩者的藥理作用不同，不能互相推論。因此，這個高分更可能是計算上的假訊號，而非真實的藥理關聯。

預測分數高，只代表模型的排序結果，不代表有臨床或實驗證據。在沒有任何研究佐證的情況下，不應把這個預測視為可行的再利用方向。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-43329 | MICROGYNON 30 ED TAB | 複方 | BAYER HEALTHCARE LIMITED | 有效 |
| HK-56563 | YAZ TAB | 複方 | BAYER HEALTHCARE LIMITED | 有效 |
| HK-59784 | QLAIRA TAB | 複方 | BAYER HEALTHCARE LIMITED | 有效 |
| HK-65968 | MEDIAZ TABLETS | 複方 | DKSH HONG KONG LIMITED | 有效 |
| HK-68562 | ALYSSA TABLETS | 複方 | LOTUS PHARMACEUTICAL HK LIMITED | 有效 |

<!-- licenses:end -->

乳糖一水合物在香港的有效許可證，目前都是含此成分的複方製劑（例如複方口服避孕藥類產品），乳糖在其中作為賦形劑。這些複方許可證不能用來說明乳糖作為單一成分藥物的核准或上市情形。

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 這個預測沒有任何臨床試驗或文獻支持，機轉上也缺乏合理連結，只有模型分數，屬於 L5。
- 乳糖一水合物是惰性賦形劑，沒有已知的血管或門脈壓相關藥理作用，預測很可能是計算上的假訊號。

**若要推進需要：**
- 確認這個預測是否與乳果糖等不同化合物的混淆有關。
- 取得乳糖一水合物的作用機轉資料，評估與食道靜脈曲張出血是否有任何生物學關聯。
- 進行系統性文獻檢索，確認是否有直接研究此疾病的證據。
- 取得香港原廠仿單的警語與禁忌資料，完成基本安全性評估。
- 在出現直接證據之前，不建議投入進一步的再利用開發資源。
## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

