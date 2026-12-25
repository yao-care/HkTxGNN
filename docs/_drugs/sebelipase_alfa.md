---
layout: default
title: Sebelipase Alfa
parent: 僅模型預測 (L5)
nav_order: 801
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "Sebelipase alfa"
predicted_indications: ["Scheie syndrome", "Hurler syndrome", "growth hormone insensitivity syndrome with immune dysregulation 2, autosomal dominant", "Gaucher disease", "lysosomal storage disease with skeletal involvement", "autosomal ichthyosis syndrome with fatal disease course", "Tay-Sachs disease", "benign neoplasm of adrenal gland"]
description: "Sebelipase Alfa：預測新適應症為史契氏症候群 (Scheie syndrome)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Sebelipase Alfa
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

## Sebelipase Alfa: 史契氏症候群 (Scheie syndrome)
{: .text-alpha }

## 一句話總結

Sebelipase alfa 是一種重組溶小體酸性脂肪酶（lysosomal acid lipase），屬於酵素替代療法。
TxGNN 模型預測它可能對 **史契氏症候群 (Scheie syndrome)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持這個方向，證據僅限於模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 史契氏症候群 (Scheie syndrome) |
| TxGNN 預測分數 | 0.9980 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Sebelipase Alfa 作用機轉（非官方翻譯）：「膽固醇酯水解酶；三酸甘油酯水解酶」。英文原文："Cholesterol ester hydrolytic enzyme; Triglyceride hydrolytic enzyme"（[ChEMBL CHEMBL3039537 (sebelipase alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3039537)，CC BY-SA 3.0；查閱日期 2026-11-19）。已知 Sebelipase alfa 是重組的溶小體酸性脂肪酶，作用是分解膽固醇酯與三酸甘油酯，屬於溶小體酵素替代療法的一員。

史契氏症候群（輕型黏多醣症第一型, attenuated MPS I）的成因是 α-L-艾杜糖醛酸酶（alpha-L-iduronidase）缺乏，累積的物質是葡萄糖胺聚醣（glycosaminoglycans）。這與 Sebelipase alfa 所作用的酵素和受質都不同。

兩者唯一的共通點是「溶小體酵素替代」這個一般性概念。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68733 | KANUMA CONCENTRATE FOR SOLUTION FOR INFUSION 20MG/10ML | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

製造商為 ASTRAZENECA HONG KONG LIMITED，許可證狀態見上表。

<!-- review:begin hk-lic-20261201s-sebelipase_alfa-1 -->

> **查核更正（2026-12-01）**：原文為「許可證狀態為有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-sebelipase_alfa-1 -->

<!-- review:begin hk-lf-20261225-sebelipase_alfa-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Sebelipase Alfa 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | sebelipase alfa | 1 |
| 註冊證持有商 | ASTRAZENECA HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-sebelipase_alfa-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測疾病與 Sebelipase alfa 的酵素與受質完全不同，且沒有任何針對史契氏症候群的臨床試驗或文獻，證據等級僅為 L5。
- 高 TxGNN 分數缺乏生化機轉支持，現階段不足以推動進一步開發。

**若要推進需要：**
- 取得 Sebelipase alfa 的詳細作用機轉資料，並評估其是否可能影響葡萄糖胺聚醣的代謝
- 進行體外或動物模型的前臨床研究，檢驗對 α-L-艾杜糖醛酸酶缺乏的任何作用
- 與已有的 MPS I 專用酵素替代療法比較，確認是否有臨床上的必要性
- 取得香港衛生署的仿單，補齊警語、禁忌症與交互作用資料

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL3039537 (sebelipase alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3039537) |
| 2026-12-01 | 「許可證狀態為有效。…」→「許可證狀態見上表。…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

