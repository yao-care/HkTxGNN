---
layout: default
title: Nicardipine
parent: 僅模型預測 (L5)
nav_order: 617
drugbank_id: DB00622
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Nicardipine"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "Braddock syndrome"]
description: "Nicardipine：預測新適應症為肺疾病及（或）缺氧所致肺高壓 (pulmonary hypertension owing to lung disease and/or hypoxia)（證據等級 L5）。香港藥劑製品註冊：1 張（有效 1 張）"
---

# Nicardipine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Nicardipine: 肺疾病及（或）缺氧所致肺高壓 (pulmonary hypertension owing to lung disease and/or hypoxia)
{: .text-alpha }

## 一句話總結

Nicardipine 是二氫吡啶類鈣離子通道阻斷劑，原本用於治療高血壓。
TxGNN 模型預測它可能對**肺疾病及（或）缺氧所致肺高壓 (Pulmonary hypertension owing to lung disease and/or hypoxia)** 有效，
但目前**沒有臨床試驗**，僅有 **19 篇文獻**，且多為間接或前臨床研究，證據偏弱。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 肺疾病及（或）缺氧所致肺高壓 (pulmonary hypertension owing to lung disease and/or hypoxia) |
| TxGNN 預測分數 | 0.9926 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Nicardipine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Nicardipine抑制鈣離子跨膜流入心肌及平滑肌，而不改變血清鈣濃度。心肌及血管平滑肌的收縮過程，有賴於細胞外鈣離子經由特定離子通道進入這些細胞。」英文原文："Nicardipine inhibits the transmembrane influx of calcium ions into cardiac muscle and smooth muscle without changing serum calcium concentrations. The contractile processes of cardiac muscle and vascular smooth muscle are dependent upon the movement of extracellular calcium ions into these cells through specific ion channels."（[DailyMed: Nicardipine Hydrochloride In Sodium Chloride (nicardipine hydrochloride) prescribing information, WG Critical Care, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ffe6b6f-b8bc-413f-9bec-7639e9d71d3d)，版本日期 2026-07-31；查閱日期 2026-11-19）。根據已知資訊，Nicardipine 是二氫吡啶類 L 型鈣離子通道阻斷劑，透過抑制血管平滑肌的鈣離子內流，使血管舒張、降低血壓。

缺氧性肺血管收縮部分依賴肺動脈平滑肌的鈣離子內流，因此在機轉上，鈣離子通道阻斷劑可能舒張肺血管，這是預測合理的基礎。1988 年一項犬隻生理研究也觀察到 Nicardipine 對區域性缺氧性肺血管收縮的影響。

但須注意：全身性鈣離子通道阻斷劑可能非選擇性地抑制缺氧性肺血管收縮，使通氣／灌流匹配惡化，進而影響肺部疾病患者的氣體交換。此外，鈣離子通道阻斷劑僅對少數有血管反應性的肺動脈高壓患者有用，且目前沒有 Nicardipine 專屬的臨床證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下表依規則優先列出與主題較相關者（無 RCT；以生理／臨床研究及綜述為主）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [3132192](https://pubmed.ncbi.nlm.nih.gov/3132192/) | 1988 | 前臨床／生理研究 | Br J Anaesth | 在 14 隻開胸犬中研究 Nicardipine 對區域性缺氧性肺血管收縮的影響，較高劑量會增加心輸出量 |
| [19035721](https://pubmed.ncbi.nlm.nih.gov/19035721/) | 2008 | 臨床研究（間接） | J Neurosurg | 探討靜脈注射 Nicardipine 治療腦部疾病之高血壓急症時對腦組織氧合的影響 |
| [2693295](https://pubmed.ncbi.nlm.nih.gov/2693295/) | 1989 | Review | Fundam Clin Pharmacol | 綜述鈣離子拮抗劑的中樞神經作用，涉及腦缺血、血管痙攣與缺氧 |
| [3288055](https://pubmed.ncbi.nlm.nih.gov/3288055/) | 1988 | Review | Ann N Y Acad Sci | 心肌細胞病理生理學，與肺高壓關聯間接 |
| [10456287](https://pubmed.ncbi.nlm.nih.gov/10456287/) | 1999 | 前臨床（離體血管） | Fundam Clin Pharmacol | 大鼠肺動脈缺氧收縮反應與內皮素有關，血管收縮素 II 無明顯貢獻；實驗中使用 Nicardipine 阻斷鈣離子通道 |
| [14751848](https://pubmed.ncbi.nlm.nih.gov/14751848/) | 2004 | 前臨床 | Am J Physiol Lung Cell Mol Physiol | 5-HT 誘發大鼠小型肺內動脈鈣離子內流，與缺氧性肺血管收縮及肺動脈高壓相關 |
| [22366846](https://pubmed.ncbi.nlm.nih.gov/22366846/) | 2012 | 前臨床（間接） | Anesth Analg | 小鼠實驗中，Nimodipine 誘發低血壓可保留記憶（非 Nicardipine 專屬） |
| [8057251](https://pubmed.ncbi.nlm.nih.gov/8057251/) | 1994 | 前臨床（細胞） | J Physiol | 缺氧對大鼠頸動脈體細胞膜電位與細胞內鈣的影響 |
| [10861843](https://pubmed.ncbi.nlm.nih.gov/10861843/) | 2000 | 前臨床（細胞，間接） | J Cell Biochem | 缺氧時人臍靜脈內皮細胞出現鈣離子動員與內流 |
| [2031262](https://pubmed.ncbi.nlm.nih.gov/2031262/) | 1991 | 前臨床 | Transplantation | 含 Nicardipine 的無鈣保存液可加強大鼠心室肌細胞的保護 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66577 | NICARDIPINE AGUETTANT SOLUTION FOR INJECTION/INFUSION 10MG/10ML | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-nicardipine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Nicardipine 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | nicardipine hydrochloride | 1 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-nicardipine-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共查得 100 筆交互作用，以下為部分範例。
  - 嚴重 (Major)：Dolasetron
  - 中度 (Moderate)：Cimetidine、Aprepitant、Bupropion、Miconazole、Acetylsalicylic acid、Morphine、Magnesium sulfate、多種皮質類固醇（Hydrocortisone、Dexamethasone、Betamethasone、Budesonide、Triamcinolone）、SGLT2 抑制劑（Canagliflozin、Dapagliflozin、Empagliflozin）
- **知識圖譜標示的禁忌疾病**（來自藥物－疾病關聯，非仿單原文）：肝臟疾病、膽囊疾病、低血壓、腎功能不全、腦出血、腦梗塞、缺血性中風易感性、腦血管疾病、腦動脈閉塞、腦幹梗塞。
- **肺部情境的特別疑慮**：全身性鈣離子通道阻斷劑可能抑制缺氧性肺血管收縮，使肺疾病患者的氣體交換惡化。

仿單的警語與禁忌症資料尚未取得，請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前僅有機轉上的合理性與間接的前臨床資料，沒有任何臨床試驗，證據等級為 L4。
- 在肺疾病／缺氧相關肺高壓中，Nicardipine 可能惡化通氣／灌流匹配，安全性疑慮大於潛在效益。

**若要推進需要：**
- 取得香港仿單的警語與禁忌症，完成安全性篩選
- 補充詳細的作用機轉資料（MOA）
- 進行 Nicardipine 在肺高壓的專屬前臨床或血行動力學研究，評估對氣體交換與 V/Q 匹配的影響
- 評估靜脈劑型是否適合此族群的給藥途徑

## 其他預測適應症（補充）

下列預測皆無臨床試驗或文獻支持，目前均為 L5、建議 Hold：

| 預測適應症 | TxGNN 分數 | 說明 |
|-----------|-----------|------|
| 機轉不明的多因素肺高壓 | 0.9926 | 僅憑模型分數與鈣離子通道阻斷劑的一般血管舒張作用；僅少數有血管反應性的肺動脈高壓患者適用 |
| 惡性高血壓腎病 | 0.9913 | 降壓機轉相關，但無該疾病的臨床證據 |
| Braddock 症候群 | 0.9903 | 資料不支持明確機轉，可能僅反映肺高壓相關表型，尚未驗證 |

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Nicardipine Hydrochloride In Sodium Chloride (nicardipine hydrochloride) prescribing information, WG Critical Care, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9ffe6b6f-b8bc-413f-9bec-7639e9d71d3d) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

