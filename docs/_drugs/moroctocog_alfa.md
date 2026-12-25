---
layout: default
title: Moroctocog Alfa
parent: 僅模型預測 (L5)
nav_order: 598
evidence_level: L5
indication_count: 8
monitor_inn: "MOROCTOCOG ALFA"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "acquired coagulation factor deficiency", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "flood factor deficiency"]
last_modified_at: 2026-11-24
description: "Moroctocog Alfa：預測新適應症為原發性血小板釋放障礙（證據等級 L5）。原適應症：知識圖譜記錄為血友病"
---

# Moroctocog Alfa
{: .fs-9 }

證據等級: **L5** | 預測適應症: **8** 個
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

## Moroctocog alfa：從血友病到原發性血小板釋放障礙
{: .text-alpha }

## 一句話總結

Moroctocog alfa 是重組第八凝血因子（B 區域刪除型），在 TxGNN 知識圖譜中記錄的原有用途為血友病。
TxGNN 模型預測它可能對**原發性血小板釋放障礙 (primary release disorder of platelets)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜記錄為血友病（香港許可證資料未載明核准適應症文字） |
| 預測新適應症 | 原發性血小板釋放障礙 |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Moroctocog Alfa 作用機轉（非官方翻譯）：「凝血因子 VIII 外源性蛋白質」。英文原文："Coagulation factor VIII exogenous protein"（[ChEMBL CHEMBL2109137 (moroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2109137)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，Moroctocog alfa 是重組第八凝血因子，作用是補充內源性凝血路徑中缺乏的第八因子，用於血友病相關出血的治療。

血小板釋放障礙是血小板顆粒分泌功能的缺陷，並非第八因子缺乏，兩者在機轉上的關聯薄弱。即使有任何益處，也只可能是間接的（例如支持凝血酶生成），屬於推測。高預測分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。

其他排名較前的預測疾病（資料中共 8 項）同樣缺乏證據：

| 排名 | 預測疾病 | 預測分數 | 機轉關聯評估 |
|------|---------|---------|-------------|
| 2 | 假性血管性血友病 (pseudo-von Willebrand disease) | 0.9997 | 缺陷在血小板 GPIbα，外源性第八因子無法矯正主要缺陷，僅在路徑層面可能合理 |
| 3 | 血小板無力症 (Glanzmann thrombasthenia) | 0.9996 | 缺陷在整合素 αIIbβ3，標準處置為血小板輸注、重組第七因子與抗纖溶藥，無支持證據 |
| 4 | 後天性凝血因子缺乏 (acquired coagulation factor deficiency) | 0.9988 | 機轉上最連貫，但後天性血友病多由抑制性自體抗體造成，標準第八因子常無效，且此詞也涵蓋第八因子無法補充的其他因子缺乏 |
| 5 | Scott 症候群 | 0.9986 | 第八因子屬於 tenase 複合物，路徑上有鬆散關聯，但補充第八因子無法恢復缺失的膜表面 |
| 6 | 膠原蛋白受體缺陷所致出血體質 | 0.9973 | 血小板功能障礙且第八因子正常，無明確作用標的 |
| 7 | 先天性血小板低下所致出血性疾病 | 0.9972 | 問題在血小板數量或功能，補充第八因子無法解決 |
| 8 | flood factor deficiency | 0.9911 | 術語不明確，無法對應已知凝血疾病，需先釐清 |

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66835 | XYNTHA POWDER AND SOLVENT FOR SOLUTION FOR INJECTION 250IU | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-66834 | XYNTHA POWDER AND SOLVENT FOR SOLUTION FOR INJECTION 1000IU | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-66836 | XYNTHA POWDER AND SOLVENT FOR SOLUTION FOR INJECTION 500IU | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證均為單一成分產品，持有人為 Pfizer Corporation Hong Kong Limited。

<!-- review:begin hk-lic-20261201s-moroctocog_alfa-1 -->

> **查核更正（2026-12-01）**：原文為「三張許可證均為單一成分產品，持有人為 Pfizer Corporation Hong Kong Limited，狀態皆為有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-moroctocog_alfa-1 -->

<!-- review:begin hk-lf-20261225-moroctocog_alfa-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Moroctocog Alfa 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | -; moroctocog alfa | 3 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-moroctocog_alfa-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。目前針對藥物交互作用的查詢也未找到相關紀錄。

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測的新適應症都只有模型預測，沒有臨床試驗或文獻直接研究，證據等級為 L5。
- 排名第一的血小板釋放障礙在機轉上與第八因子缺乏無關，高分數不足以支持推進。

**若要推進需要：**
- 補充詳細的作用機轉資料與香港仿單中的核准適應症、警語及禁忌症。
- 優先評估機轉上較合理的「後天性凝血因子缺乏」，並釐清抑制性抗體問題。
- 釐清「flood factor deficiency」的定義，確認是否為資料誤植。
- 先進行系統性文獻檢索與臨床前或機轉研究，再考慮是否值得啟動臨床研究。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL2109137 (moroctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2109137) |
| 2026-12-01 | 「三張…狀態皆有效」→「上表所列均為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

