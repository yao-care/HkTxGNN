---
layout: default
title: Polatuzumab Vedotin
parent: 僅模型預測 (L5)
nav_order: 710
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Polatuzumab Vedotin：預測新適應症為HER2 陽性乳癌 (HER2 positive breast carcinoma)（證據等級 L5）。原適應症：資料未載明"
monitor_inn: "POLATUZUMAB VEDOTIN"
predicted_indications: ["HER2 positive breast carcinoma"]
---

# Polatuzumab Vedotin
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

## Polatuzumab Vedotin：從原適應症（資料未載明）到 HER2 陽性乳癌
{: .text-alpha }

## 一句話總結

Polatuzumab vedotin 是一種抗體藥物複合體（ADC），在香港已由羅氏（Roche）取得上市許可，但本次整理的資料未載明其核准適應症。
TxGNN 模型預測它可能對 **HER2 陽性乳癌 (HER2 positive breast carcinoma)** 有效。
目前**沒有臨床試驗和文獻**支持這個方向，僅有模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未載明 |
| 預測新適應症 | HER2 陽性乳癌 (HER2 positive breast carcinoma) |
| TxGNN 預測分數 | 0.9934 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Polatuzumab Vedotin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Polatuzumab vedotin-piiq是一種以CD79b為標靶的抗體藥物複合體，對分裂中的B細胞具有活性。小分子MMAE是一種抗有絲分裂藥物，經由可裂解連接子以共價鍵連接於抗體上。該單株抗體會與CD79b結合，CD79b是一種B細胞專一性表面蛋白，為B細胞受體的組成部分。」英文原文："Polatuzumab vedotin-piiq is a CD79b-directed antibody-drug conjugate with activity against dividing B cells. The small molecule, MMAE, is an anti-mitotic agent covalently attached to the antibody via a cleavable linker. The monoclonal antibody binds to CD79b, a B-cell specific surface protein, which is a component of the B-cell receptor."（[DailyMed: Polivy (polatuzumab vedotin) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=20a16ab2-f338-4abb-9dcd-254bd949a2bc)，版本日期 2026-08-24；查閱日期 2026-11-19）。根據已知資訊，Polatuzumab vedotin 是一種靶向 CD79b 的抗體藥物複合體，攜帶破壞微管的 MMAE（monomethyl auristatin E）作為細胞毒性藥物。

CD79b 是 B 細胞受體的組成成分，主要表現於 B 細胞惡性腫瘤，並非 HER2 陽性乳癌的已知靶點。兩者之間唯一可能的連結，是 MMAE 對增生中細胞的一般細胞毒性作用，但這並非特定於此腫瘤類型。

TxGNN 分數雖高（0.9934），但僅是模型預測。現有資料中沒有任何機轉或生物學證據支持 CD79b 與 HER2 陽性乳癌有關，也無法與已整理的標靶資料交叉驗證。因此，這個預測的合理性目前**偏低**，需要進一步的生物學驗證。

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
| HK-66664 | POLIVY POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 140MG | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |
| HK-67107 | POLIVY POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 30MG | 單一成分 | ROCHE HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單一成分製劑，持有者為 ROCHE HONG KONG LIMITED。

<!-- review:begin hk-lic-20261201s-polatuzumab_vedotin-1 -->

> **查核更正（2026-12-01）**：原文為「兩張許可證皆為單一成分製劑，狀態有效，」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-polatuzumab_vedotin-1 -->

---

<!-- review:begin hk-lf-20261225-polatuzumab_vedotin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Polatuzumab Vedotin 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | polatuzumab vedotin | 2 |
| 註冊證持有商 | ROCHE HONG KONG LIMITED | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-polatuzumab_vedotin-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 抗體藥物複合體（ADC），攜帶微管抑制劑 MMAE |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項（一般建議包含 CBC 與肝腎功能） |
| 處置防護 | 請參考原廠仿單；ADC 含細胞毒性成分，一般應依細胞毒性藥物處置規範操作 |

---

## 安全性考量

- **藥物交互作用**：已查詢到 100 筆交互作用紀錄，以下列出部分主要項目：
  - **嚴重 (Major)**：Clarithromycin、Cobicistat、Deferiprone、Samarium (153Sm) lexidronam
  - **中度 (Moderate)**：Aprepitant、Cimetidine、Naltrexone、Metronidazole、Miconazole、Rosuvastatin、Simvastatin、Tinidazole、Ticagrelor、Chloroquine、Hydroxychloroquine 等

其他警語與禁忌症資料，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 目前只有模型預測（證據等級 L5），沒有任何臨床試驗或文獻支持。
- 藥物靶點 CD79b 與 HER2 陽性乳癌之間缺乏已知的生物學連結，且作用機轉與原適應症資料皆不完整。

**若要推進需要：**
- 補齊 DrugBank 的作用機轉資料，以及香港許可證的核准適應症與仿單內容
- 評估 CD79b 在 HER2 陽性乳癌中是否表現（組織或細胞株層級的前臨床研究）
- 進行文獻與臨床試驗的系統性檢索，確認是否有尚未納入的證據
- 與現有 HER2 標靶 ADC 比較，釐清此預測相對於既有療法的價值
- 補齊安全性資料後，再進入安全性篩選

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Polivy (polatuzumab vedotin) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=20a16ab2-f338-4abb-9dcd-254bd949a2bc) |
| 2026-12-01 | 「兩張…狀態有效」→「上表所列皆為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

