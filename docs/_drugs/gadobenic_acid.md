---
layout: default
title: Gadobenic Acid
parent: 僅模型預測 (L5)
nav_order: 406
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Gadobenic Acid：預測新適應症為退化性關節炎 (Osteoarthritis)（證據等級 L5）。原適應症：資料未載明"
monitor_inn: "Gadobenic acid"
predicted_indications: ["osteoarthritis"]
---

# Gadobenic Acid
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Gadobenic acid：從（未載明原適應症）到退化性關節炎
{: .text-alpha }

## 一句話總結

Gadobenic acid（釓貝酸，gadobenate dimeglumine）是一種釓類 MRI 顯影劑，在香港已有上市許可證，但本報告所用資料未載明其核准適應症。
TxGNN 模型預測它可能對**退化性關節炎 (Osteoarthritis)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅為模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未載明（香港許可證未列出核准適應症文字） |
| 預測新適應症 | 退化性關節炎 (Osteoarthritis) |
| TxGNN 預測分數 | 0.9921 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。Gadobenic acid 是釓類磁振造影（MRI）顯影劑，用途是增強影像對比，本身沒有已知的治療性藥理作用。

退化性關節炎與此藥的關聯分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據。釓類顯影劑常用於關節影像檢查（如 MR 關節攝影），這屬於**診斷用途，並非治療**。因此 0.9921 的高分不應視為藥理上的支持。

此外，釓類顯影劑有已知的安全疑慮（如腎因性系統性纖維化、組織釓滯留），不利於作為治療藥物使用。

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
| HK-57789 | MULTIHANCE INJ 334MG | 單一成分 | BRACCO FAR EAST LIMITED | 有效 |

<!-- licenses:end -->

廠商：BRACCO FAR EAST LIMITED；單一成分製劑（狀態見上表）。

<!-- review:begin hk-lic-20261201s-gadobenic_acid-1 -->

> **查核更正（2026-12-01）**：原文為「狀態：有效（單一成分）。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-gadobenic_acid-1 -->

---

<!-- review:begin hk-lf-20261225-gadobenic_acid-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Gadobenic Acid 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | gadobenic acid (as meglumine gadobenate) | 1 |
| 註冊證持有商 | BRACCO FAR EAST LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-gadobenic_acid-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 50 筆交互作用紀錄，以下為部分中等等級（Moderate）項目：
  - 化療藥物：Paclitaxel、Docetaxel、Cisplatin、Doxorubicin、Daunorubicin（含微脂體劑型）、Methotrexate、Tamoxifen
  - β 阻斷劑：Acebutolol、Atenolol、Betaxolol、Bisoprolol、Carvedilol、Nadolol、Timolol（眼用）等
  - 抗病毒藥物：Atazanavir、Ritonavir、Saquinavir
- **釓類顯影劑的一般性風險**（來自預測分析）：腎因性系統性纖維化、組織釓滯留。

警語與禁忌症的詳細內容請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 此藥是診斷用顯影劑，沒有已知治療機轉；所有預測適應症都僅有模型分數，沒有臨床試驗或文獻，證據等級為 L5。
- 釓類藥物的安全疑慮與治療用途方向相反，且仿單安全資訊目前缺漏。

**若要推進需要：**
- 取得香港衛生署仿單（警語、禁忌症、核准適應症）
- 補充 DrugBank 的作用機轉資料
- 進行機轉與前臨床研究，確認是否存在任何治療性作用
- 評估關節腔或全身給藥的安全性與給藥途徑可行性

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「狀態：有效（單一成分）。…」→「單一成分製劑（狀態見上表）。…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

