---
layout: default
title: Titanium Dioxide
parent: 僅模型預測 (L5)
nav_order: 883
evidence_level: L5
indication_count: 10
monitor_inn: "Titanium dioxide"
predicted_indications: ["drug-induced osteoporosis", "diabetic retinopathy", "diabetic cataract", "severe nonproliferative diabetic retinopathy", "craniostenosis cataract", "tetanic cataract", "immature cataract", "mature cataract", "diabetes mellitus type 2 associated cataract", "cortical cataract"]
last_modified_at: 2026-11-24
description: "Titanium Dioxide：預測新適應症為藥物誘發性骨質疏鬆症（證據等級 L5）。原適應症：許可證資料未載明"
---

# Titanium Dioxide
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

## 二氧化鈦 (Titanium dioxide)：從未載明的原適應症到藥物誘發性骨質疏鬆症
{: .text-alpha }

## 一句話總結

二氧化鈦是一種惰性、幾乎不被吸收的賦形劑、色素及防曬／植入物塗層材料，香港許可證資料中未載明其核准適應症。
TxGNN 模型預測它可能對**藥物誘發性骨質疏鬆症 (Drug-induced Osteoporosis)** 有效，但目前**沒有臨床試驗，也沒有直接研究此疾病的文獻**支持，證據等級為 L5，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 許可證資料未載明 |
| 預測新適應症 | 藥物誘發性骨質疏鬆症 |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。根據已知資訊，二氧化鈦是惰性、吸收極差的賦形劑、色素及防曬／植入物塗層材料，對骨重塑沒有已知的藥理作用。

因此，這個預測在機轉上找不到合理的連結。極高的 TxGNN 分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病間學到的相似性，並非生物學證據，也不是臨床或文獻證據，不應視為療效的依據。

其他排名較高的預測（糖尿病視網膜病變、各類白內障等）也屬同一情況：沒有臨床試驗，且現有文獻多把二氧化鈦當作分析、影像材料使用，沒有顯示對疾病的治療效果。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無直接研究藥物誘發性骨質疏鬆症的相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-01669 | EPICOR CREAM | 複方 | JEAN-MARIE PHARMACAL CO LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-titanium_dioxide-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Titanium Dioxide 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | chlorphenamine maleate; dequalinium chloride; titanium dioxide; zinc oxide | 1 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-titanium_dioxide-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

另外，奈米顆粒形態的二氧化鈦已有氧化壓力與毒性方面的疑慮，若考慮任何治療用途，須特別留意。

## 結論與下一步

**決策：Hold**

**理由：**
- 只有模型預測，沒有臨床試驗與直接文獻，機轉上也沒有合理依據，證據等級為 L5。
- 香港許可證未載明適應症，安全性資料亦缺乏，無法進入安全性篩選。

**若要推進需要：**
- 取得香港衛生署仿單，補齊核准適應症、警語與禁忌資料
- 補充作用機轉資料（如查詢 DrugBank）
- 提出二氧化鈦影響骨代謝的前臨床或機轉證據
- 完成給藥途徑相容性評估，並說明吸收與毒性風險

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

