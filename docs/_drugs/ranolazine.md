---
layout: default
title: Ranolazine
parent: 僅模型預測 (L5)
nav_order: 758
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Ranolazine：預測新適應症為腎因性抗利尿不適當症候群 (NSIAD)（證據等級 L5）。原適應症：香港許可證資料未載明"
monitor_inn: "RANOLAZINE"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
---

# Ranolazine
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

## Ranolazine：從慢性心絞痛（原適應症資料缺漏）到腎因性抗利尿不適當症候群
{: .text-alpha }

## 一句話總結

Ranolazine 是晚期鈉電流（late sodium current）抑制劑；香港含本藥成分的許可證皆為單方製劑（張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表）。
TxGNN 模型預測它可能對**腎因性抗利尿不適當症候群 (Nephrogenic Syndrome of Inappropriate Antidiuresis, NSIAD)** 有效。
目前**沒有任何臨床試驗或文獻**支持，僅有模型預測分數，屬於初步假說。

<!-- review:begin hk-lic-20261201s-ranolazine-1 -->

> **查核更正（2026-12-01）**：原文為「Ranolazine 是晚期鈉電流（late sodium current）抑制劑，在香港已有 3 張有效許可證，目前以單方製劑上市。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-ranolazine-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料未載明 |
| 預測新適應症 | 腎因性抗利尿不適當症候群 (NSIAD) |
| TxGNN 預測分數 | 0.9965 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ranolazine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Ranolazine 抗心絞痛作用的作用機轉尚未確定。Ranolazine 具有抗缺血及抗心絞痛作用，且此等作用不依賴心率或血壓的降低。在最大運動量時，本藥不影響心率血壓乘積（rate-pressure product，一項心肌做功的指標）。」英文原文："The mechanism of action of ranolazine's antianginal effects has not been determined. Ranolazine has anti-ischemic and antianginal effects that do not depend upon reductions in heart rate or blood pressure. It does not affect the rate-pressure product, a measure of myocardial work, at maximal exercise."（[DailyMed: Aspruzyo Sprinkle (ranolazine) prescribing information, SUN PHARMACEUTICAL INDUSTRIES, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd9f81e4-50da-4551-aed5-559d304df42e)，版本日期 2025-01-29；查閱日期 2026-11-19）。就一般藥理知識而言，Ranolazine 是晚期鈉電流（INa-late）抑制劑，對部分脂肪酸氧化以及部分鉀、鈣電流也有作用。

NSIAD 是由血管加壓素 V2 受體（AVPR2）功能獲得性突變所造成，會導致水分滯留與低血鈉，且與血管加壓素本身無關。Ranolazine 對 V2 受體或腎集合管的 cAMP／水通道蛋白-2（AQP2）路徑**沒有已知的直接作用**，因此兩者之間的機轉關聯目前只是推測。

TxGNN 的高分（0.9965）屬於計算預測，不等同於證據。若要驗證，需先做前臨床研究，例如 V2 受體訊號分析或 AQP2 轉運試驗。此外，NSIAD 是罕見疾病，多見於兒童，目前以限水、尿素等方式處理。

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
| HK-63607 | RANEXA PROLONGED-RELEASE TABLETS 375MG | 單一成分 | A. MENARINI HONG KONG LIMITED | 有效 |
| HK-63608 | RANEXA PROLONGED-RELEASE TABLETS 500MG | 單一成分 | A. MENARINI HONG KONG LIMITED | 有效 |
| HK-63609 | RANEXA PROLONGED-RELEASE TABLETS 750MG | 單一成分 | A. MENARINI HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證均由 A. MENARINI HONG KONG LIMITED 持有，皆為單方製劑。

<!-- review:begin hk-lic-20261201s-ranolazine-2 -->

> **查核更正（2026-12-01）**：原文為「三張許可證均由 A. MENARINI HONG KONG LIMITED 持有，皆為有效的單方製劑。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-ranolazine-2 -->

---

<!-- review:begin hk-lf-20261225-ranolazine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Ranolazine 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | ranolazine | 3 |
| 註冊證持有商 | A. MENARINI HONG KONG LIMITED | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-ranolazine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自 TxGNN 知識圖譜的藥物—疾病禁忌關聯，非仿單內容）：長 QT 症候群、家族性長 QT 症候群、尖端扭轉型心室頻脈、腎臟疾病、輸尿管積膿、肝硬化。
- **藥物交互作用**：共記錄 100 筆，以下為資料中列出的部分項目。
  - **嚴重 (Major)**：Aprepitant、Dexamethasone、Clarithromycin、Dolasetron、Eliglustat
  - **中度 (Moderate)**：Famotidine、Metformin、Loperamide、Bisacodyl、Budesonide、Canagliflozin、Dapagliflozin、Empagliflozin 等
  - **輕微 (Minor)**：Bupropion、Lorcaserin、Cimetidine
- 此外，Ranolazine 涉及 CYP3A4 與 P-gp 的交互作用，並會延長 QT 間期。對於罕見且多為兒童的 NSIAD，這些風險需審慎權衡。

仿單的警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 目前僅有模型預測，沒有任何臨床或文獻證據（L5）。
- 藥理上缺乏與 V2 受體路徑的已知關聯，且藥物交互作用多、有 QT 延長風險，因此不建議推進。

**若要推進需要：**
- 前臨床機轉驗證（V2 受體訊號、AQP2 轉運試驗）
- 取得完整作用機轉（MOA）資料
- 取得香港原廠仿單的警語與禁忌症，完成安全性篩選
- 補齊香港許可證的核准適應症資料
- 評估在目標族群（多為兒童）使用的風險效益，包含 QT 與藥物交互作用

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Aspruzyo Sprinkle (ranolazine) prescribing information, SUN PHARMACEUTICAL INDUSTRIES, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd9f81e4-50da-4551-aed5-559d304df42e) |
| 2026-12-01 | 「已有 3 張有效、以單方上市」→「皆為單方」＋指向表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-01 | 「皆為有效單方」→「皆為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

