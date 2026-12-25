---
layout: default
title: Stannous Fluoride
parent: 僅模型預測 (L5)
nav_order: 833
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Stannous Fluoride：預測新適應症為腦膜炎球菌感染 (Meningococcal Infection)（證據等級 L5）。原適應症：未載明"
monitor_inn: "STANNOUS FLUORIDE"
predicted_indications: ["meningococcal infection"]
---

# Stannous Fluoride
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

## Stannous Fluoride：從（原適應症未載明）到腦膜炎球菌感染
{: .text-alpha }

## 一句話總結

Stannous Fluoride（氟化亞錫）香港的註冊張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表，但目前資料中未記錄其核准適應症。
TxGNN 模型預測它可能對**腦膜炎球菌感染 (Meningococcal Infection)** 有效，
但目前**沒有任何臨床試驗或文獻**支持，僅有模型預測。

<!-- review:begin hk-lic-20261201s-stannous_fluoride-1 -->

> **查核更正（2026-12-01）**：原文為「在香港有一張上市許可證，」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-stannous_fluoride-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 未載明 |
| 預測新適應症 | 腦膜炎球菌感染 (Meningococcal Infection) |
| TxGNN 預測分數 | 0.9966 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料，也沒有記錄原適應症。唯一的支持是 TxGNN 模型（深度學習）給出的高預測分數（0.9966），此分數可能反映模型學到的相關疾病之間的相似性，並非生物學證據，尚未經過實驗或臨床驗證。

一個合理但未經證實的假設是：亞錫離子與氟離子具有抗菌活性（例如干擾細菌酶與細胞膜，如口腔生物膜控制所見）。然而，這是否能延伸到腦膜炎球菌（*Neisseria meningitidis*，一種侵襲性全身性病原體）並無證據支持。

此外，氟化亞錫在牙科上以局部使用為主，全身暴露量極低，若無相關證據，很難在侵襲性腦膜炎球菌疾病中達到治療濃度。現有治療（如第三代頭孢菌素、青黴素）與預防措施（疫苗、化學預防）已相當有效，因此對局部用藥再利用的未滿足需求偏低。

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
| HK-59808 | KIT FOR THE PREPARATION OF TECHNETIUM TC99M MEBROFENIN | 複方 | GLOBAL MEDICAL SOLUTIONS HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

此許可證為含氟化亞錫成分的鎝-99m Mebrofenin 製備套組（診斷用放射性藥物配套），製造商為 Global Medical Solutions Hong Kong Limited。氟化亞錫在此套組中可能作為配方成分，並非作為治療腦膜炎球菌感染之用。

---

<!-- review:begin hk-lf-20261225-stannous_fluoride-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Stannous Fluoride 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | mebrofenin; stannous fluoride | 1 |
| 註冊證持有商 | GLOBAL MEDICAL SOLUTIONS HONG KONG LIMITED | 1 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-stannous_fluoride-1 -->

## 安全性考量

- **知識圖譜標示之禁忌疾病**：牙齒氟斑症 (dental fluorosis)（來自 TxGNN 知識圖譜的藥物－疾病禁忌關係，並非仿單內容）

其餘安全性資訊（警語、禁忌症）請參考原廠仿單。藥物交互作用查詢未找到相關資料。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 僅有模型預測分數，缺乏任何臨床試驗、文獻或機轉資料支持（證據等級 L5）。
- 氟化亞錫主要為局部使用、全身暴露有限，難以用於侵襲性感染；且現有標準治療與預防措施已相當有效。

**若要推進需要：**
- 補充 DrugBank 作用機轉（MOA）資料
- 取得香港衛生署仿單，確認警語、禁忌症與核准適應症
- 進行體外抗 *N. meningitidis* 活性試驗，並評估全身藥動學與可達濃度
- 確認路徑相容性（目前尚待評估）
- 在上述證據出現前，不建議投入進一步開發資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「在香港有一張上市許可證，…」→「香港的註冊張數與狀態見本頁快速總覽與「香港上市資訊」的許…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

