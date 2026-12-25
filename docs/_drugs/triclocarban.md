---
layout: default
title: Triclocarban
parent: 僅模型預測 (L5)
nav_order: 906
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Triclocarban：預測新適應症為偏頭痛 (Migraine Disorder)（證據等級 L5）。原適應症：許可證資料未載明核准適應症"
monitor_inn: "Triclocarban"
predicted_indications: ["migraine disorder", "migraine with brainstem aura"]
---

# Triclocarban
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

## Triclocarban：從外用抗菌用途到偏頭痛（預測）
{: .text-alpha }

## 一句話總結

Triclocarban 是一種抗菌成分，歷史上常用於肥皂等外用產品，香港目前有含本藥成分的許可證（皆為複方；張數見本頁快速總覽與「香港上市資訊」的許可證表）。
TxGNN 模型預測它可能對**偏頭痛 (Migraine Disorder)** 有效，但目前**沒有任何臨床試驗或文獻**支持，屬於純模型預測。

<!-- review:begin hk-lic-20261124b-triclocarban-1 -->

> **查核更正（2026-11-24）**：原文為「Triclocarban 是一種抗菌成分，歷史上常用於肥皂等外用產品，香港目前有 2 張單方許可證。」。已更正：依衞生署藥物辦公室註冊名單的成分欄，含本藥成分的許可證皆為複方；原句的單一成分／複方說法或張數跟註冊名單不符（舊報告依證據包以「;;」切成分，每張都算成單方）。張數見本頁快速總覽與許可證表（2026-11-24 核對）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261124b-triclocarban-1 -->

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 許可證資料未載明核准適應症 |
| 預測新適應症 | 偏頭痛 (Migraine Disorder) |
| TxGNN 預測分數 | 0.9927 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。根據已知資訊，Triclocarban 是抗菌劑，主要對革蘭氏陽性菌有活性，歷史上用於肥皂與外用產品。

目前**無法建立**它與偏頭痛之間的機轉連結。它沒有已知作用於偏頭痛相關路徑（如 CGRP、血清素或三叉神經血管訊號）。體外研究曾提到它可能增強雄激素訊號並調節離子通道，但這些都未與偏頭痛連結。

0.9927 的高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據，也未經任何試驗或文獻驗證。排名較後的預測（如腦幹先兆偏頭痛 0.9906）很可能只是因為與偏頭痛相近而得分偏高，並非獨立證據。

其他預測新適應症（皆為 L5、Hold）：

| 排名 | 預測疾病 | 分數 | 備註 |
|------|---------|------|------|
| 2 | 伴腦幹先兆的偏頭痛 | 0.9906 | 與偏頭痛本體相近，無獨立證據 |

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-56733 | ST. LUKE'S PRICKLY HEAT LAVENDER POWDER | 複方 | CHIU FAT TRADING COMPANY LIMITED | 有效 |
| HK-01178 | POLIBABY CREAM | 複方 | SATO PHARMACEUTICAL (HK) CO LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-triclocarban-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Triclocarban 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | menthol; triclocarban | 1 |
| 有效成分組合（註冊名單原文） | diphenhydramine; ergocalciferol; triclocarban; vitamin A; zinc oxide | 1 |
| 註冊證持有商 | CHIU FAT TRADING COMPANY LIMITED | 1 |
| 註冊證持有商 | SATO PHARMACEUTICAL (HK) CO LTD | 1 |
| 製劑類別 | 複方 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-triclocarban-1 -->

## 安全性考量

- **內分泌相關疑慮**：體外研究曾報告 Triclocarban 可放大睪固酮誘導的雄激素受體訊號，若考慮系統性使用，需特別評估內分泌干擾風險。

其餘安全性資訊（警語、禁忌症、藥物交互作用）請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 所有預測都只有模型分數，沒有臨床試驗、文獻或可辨識的作用機轉支持。
- 該藥主要為外用抗菌成分，且有內分泌干擾的疑慮，不適合在缺乏證據下推進系統性新適應症。

**若要推進需要：**
- 取得並解析香港衛生署的仿單，補齊警語與禁忌症
- 補充 DrugBank 的作用機轉資料
- 針對偏頭痛或抗感染方向（如痲瘋病）進行文獻與前臨床證據的系統性檢索
- 評估給藥途徑的可行性，以及系統性暴露的安全性（特別是內分泌影響）

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「Triclocarban 是一種抗菌成分，歷史上常用於肥皂等外用產品，香港目前有」→「Triclocarban 是一種抗菌成分，歷史上常用於肥皂等」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk；證據包 Release data-20261123-235245）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

