---
layout: default
title: Imipenem
parent: 僅模型預測 (L5)
nav_order: 463
evidence_level: L5
indication_count: 9
monitor_inn: "IMIPENEM"
predicted_indications: ["diffuse scleroderma", "paratyphoid fever", "salmonellosis", "sinusitis", "chronic rhinosinusitis", "typhoid fever", "chronic ethmoidal sinusitis", "paranasal sinus neoplasm (disease)", "eosinophilia-myalgia syndrome"]
last_modified_at: 2026-11-24
description: "Imipenem：預測新適應症為瀰漫性硬皮症 (diffuse scleroderma)（證據等級 L5）。香港藥劑製品註冊：4 張（有效 4 張）"
---

# Imipenem
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Imipenem: 瀰漫性硬皮症 (diffuse scleroderma)
{: .text-alpha }

## 一句話總結

Imipenem 是碳青黴烯類（carbapenem）β-內醯胺抗生素，透過抑制細菌細胞壁合成發揮抗菌作用。
TxGNN 模型預測它可能對**瀰漫性硬皮症 (diffuse scleroderma)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 瀰漫性硬皮症 (diffuse scleroderma) |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Imipenem 作用機轉（非官方翻譯）：「細菌青黴素結合蛋白抑制劑」。英文原文："Bacterial penicillin-binding protein inhibitor"（[ChEMBL CHEMBL43708 (imipenem): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL43708)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，Imipenem 為碳青黴烯類抗生素，其作用是抑制細菌細胞壁合成，主要針對細菌感染。

瀰漫性硬皮症是一種自體免疫性纖維化疾病，沒有已知的細菌性致病因子。Imipenem 的抗菌機轉與此疾病的病理過程之間，看不出合理的機轉關聯。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-53560 | PREPENEM FOR INJ 500MG | 複方 | I & C (HONG KONG) LIMITED | 有效 |
| HK-61317 | PRIMAGAL POWDER FOR SOLUTION FOR INFUSION 500/500MG | 複方 | HIND WING CO LTD | 有效 |
| HK-66808 | IMCIMILL POWDER FOR SOLUTION FOR INFUSION 500MG/500MG | 複方 | CHEMILL PHARMA LIMITED | 有效 |
| HK-64660 | IMIPENEM/CILASTATIN KABI POWDER FOR SOLUTION FOR INFUSION 500MG/500MG | 複方 | FRESENIUS KABI HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-imipenem-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Imipenem 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | cilastatin (as sodium); imipenem | 4 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 註冊證持有商 | CHEMILL PHARMA LIMITED | 1 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 1 |
| 製劑類別 | 複方 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-imipenem-1 -->

## 安全性考量

- **藥物交互作用**：本次彙整的資料共記錄 15 項交互作用，其中屬重大 (Major) 等級者包括：
  - Bupropion
  - Iohexol
  - Iopamidol
  
  中度 (Moderate) 等級者包括 warfarin、dicoumarol、theophylline 類（aminophylline、dyphylline、oxtriphylline、theophylline）、cyclosporine、ethinylestradiol、mycophenolic acid、pemetrexed、lindane、聚乙二醇電解質溶液等。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 本預測沒有任何臨床試驗或文獻支持，證據等級為 L5，且在機轉上缺乏合理關聯，高分很可能是模型假象。
- Imipenem 為抗菌藥物，與自體免疫性纖維化疾病之間沒有已知的藥理連結。

**若要推進需要：**
- 提出可驗證的機轉假說，說明抗菌作用或其他藥理作用如何影響硬皮症病理。
- 進行前臨床研究或機轉研究，作為任何臨床探索的前提。
- 補充作用機轉與仿單安全性資料。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL43708 (imipenem): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL43708) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

