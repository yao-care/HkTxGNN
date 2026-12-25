---
layout: default
title: Albutrepenonacog Alfa
parent: 僅模型預測 (L5)
nav_order: 31
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Albutrepenonacog Alfa：預測新適應症為偽性血管性血友病 (pseudo-von Willebrand disease)（證據等級 L5）。原適應症：血友病（hemophilia）、女性帶因者的症狀性血友病"
monitor_inn: "ALBUTREPENONACOG ALFA"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia"]
---

# Albutrepenonacog Alfa
{: .fs-9 }

證據等級: **L5** | 預測適應症: **6** 個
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

## Albutrepenonacog alfa：從血友病到偽性血管性血友病（pseudo-von Willebrand disease）
{: .text-alpha }

## 一句話總結

Albutrepenonacog alfa 是與白蛋白融合的重組第九凝血因子（rFIX-FP），原本用於血友病（hemophilia）的治療。
TxGNN 模型預測它可能對**偽性血管性血友病 (pseudo-von Willebrand disease)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅有模型預測分數，且機轉上缺乏合理依據。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 血友病（hemophilia）、女性帶因者的症狀性血友病 |
| 預測新適應症 | 偽性血管性血友病 (pseudo-von Willebrand disease) |
| TxGNN 預測分數 | 0.9994 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Albutrepenonacog Alfa 作用機轉（非官方翻譯）：「凝血因子IX外源性蛋白質」。英文原文："Coagulation factor IX exogenous protein"（[ChEMBL CHEMBL5315076 (albutrepenonacog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL5315076)，CC BY-SA 3.0；查閱日期 2026-11-19）。已知 Albutrepenonacog alfa 是融合白蛋白的重組第九凝血因子，可延長半衰期，用於 B 型血友病（缺乏第九因子）的補充治療。

偽性血管性血友病是血小板型疾病，由 GP1BA 基因功能增強變異造成，使血小板與血管性血友病因子（VWF）過度結合。第九因子補充無法修正這個血小板受體缺陷。因此，兩者雖同屬出血性疾病，但這個預測的高分（0.9994）來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據，也很可能只是「出血疾病」表型的相似，而非共同的標靶或路徑。

其他預測的適應症也有類似問題：

| 排名 | 預測適應症 | 分數 | 機轉評估 |
|------|-----------|------|---------|
| 2 | 血小板釋放功能異常 (primary release disorder of platelets) | 0.9994 | 第九因子無法矯正血小板功能缺陷 |
| 3 | Glanzmann 血小板無力症 | 0.9992 | 缺陷在 αIIbβ3 整合素與血小板聚集，屬不同路徑；標準治療為血小板輸注、重組第七因子 |
| 4 | Scott 症候群 | 0.9963 | 第九因子屬 tenase 複合體，理論上可能部分補償，但限制因素是膜表面而非第九因子，效益屬推測 |
| 5 | 膠原蛋白受體缺陷所致出血體質 | 0.9928 | 第九因子不影響受體介導的血小板黏附 |
| 6 | 先天性血小板減少所致出血性疾病 | 0.9926 | 第九因子無法矯正血小板數量 |

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65142 | IDELVION POWDER AND SOLVENT FOR SOLUTION FOR INJECTION 250IU | 單一成分 | CSL BEHRING ASIA PACIFIC LIMITED | 有效 |
| HK-65143 | IDELVION POWDER AND SOLVENT FOR SOLUTION FOR INJECTION 500IU | 單一成分 | CSL BEHRING ASIA PACIFIC LIMITED | 有效 |
| HK-65144 | IDELVION POWDER AND SOLVENT FOR SOLUTION FOR INJECTION 1000IU | 單一成分 | CSL BEHRING ASIA PACIFIC LIMITED | 有效 |
| HK-65145 | IDELVION POWDER AND SOLVENT FOR SOLUTION FOR INJECTION 2000IU | 單一成分 | CSL BEHRING ASIA PACIFIC LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證均為單方製劑，持證商為 CSL Behring Asia Pacific Limited。

<!-- review:begin hk-lic-20261201s-albutrepenonacog_alfa-1 -->

> **查核更正（2026-12-01）**：原文為「四張許可證均為單方、有效，持證商為 CSL Behring Asia Pacific Limited。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-albutrepenonacog_alfa-1 -->

---

<!-- review:begin hk-lf-20261225-albutrepenonacog_alfa-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Albutrepenonacog Alfa 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | -; albutrepenonacog alfa | 4 |
| 註冊證持有商 | CSL BEHRING ASIA PACIFIC LIMITED | 4 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-albutrepenonacog_alfa-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 僅有 TxGNN 模型預測（證據等級 L5），無臨床試驗與文獻支持。
- 偽性血管性血友病的病因是血小板受體缺陷，第九因子補充無法針對此機轉，預測可能源自出血性疾病表型的相似性。

**若要推進需要：**
- 取得 Albutrepenonacog alfa 完整的作用機轉資料。
- 取得香港原廠仿單，完成警語與禁忌症的安全性評估。
- 進行文獻與病例回顧，確認是否有第九因子用於血小板型出血疾病的任何證據。
- 若仍要探索，應優先評估機轉上較有可能的 Scott 症候群，並以前臨床研究驗證。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL5315076 (albutrepenonacog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL5315076) |
| 2026-12-01 | 「四張均為單方、有效」→「上表所列均為單方」，持證商保留 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

