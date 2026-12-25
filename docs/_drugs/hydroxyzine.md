---
layout: default
title: Hydroxyzine
parent: 僅模型預測 (L5)
nav_order: 449
drugbank_id: DB00557
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Hydroxyzine"
predicted_indications: ["rosacea conjunctivitis"]
description: "Hydroxyzine：預測新適應症為Rosacea conjunctivitis（證據等級 L5）。香港藥劑製品註冊：11 張（有效 11 張）"
---

# Hydroxyzine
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

## Hydroxyzine: Rosacea conjunctivitis
{: .text-alpha }

## 一句話總結

Hydroxyzine 是第一代 H1 受體拮抗劑，原本用於異位性皮膚炎、過敏性鼻炎、蕁麻疹及血管性水腫等過敏性疾病。
目前**無臨床試驗**登記，但有 **18 篇文獻**（多為抗組織胺類別的綜述）支持這個方向。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Rosacea conjunctivitis |
| TxGNN 預測分數 | 0.9970 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 11 張／共 11 張） |
| 許可證數 | 11 張（有效 11 張） |
| 建議決策 | Hold（過敏性蕁麻疹）；備選方向「寒冷性蕁麻疹」可 Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Hydroxyzine 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Hydroxyzine並非皮質抑制劑，但其作用可能源於抑制中樞神經系統皮質下區域某些關鍵部位的活性。實驗已證實其具有原發性骨骼肌鬆弛作用。」英文原文："Hydroxyzine is not a cortical depressant, but its action may be due to a suppression of activity in certain key regions of the subcortical area of the central nervous system. Primary skeletal muscle relaxation has been demonstrated experimentally."（[DailyMed: hydroxyzine hydrochloride prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a3e389f-391d-4f37-9e34-ce3c6f5fe8c1)，版本日期 2026-11-12；查閱日期 2026-11-19）。就已知的藥理分類，Hydroxyzine 是第一代 H1 受體拮抗劑（反向促效劑）。過敏性蕁麻疹的風團與紅暈，主要由肥大細胞釋放組織胺所驅動，因此阻斷 H1 受體在機轉上直接對應。

蕁麻疹與血管性水腫本來就在 Hydroxyzine 的原適應症清單中，所以這項預測較接近既有適應症的延伸，而非全新的治療方向。

需要注意：目前文獻多為抗組織胺類別的綜述，且不少討論的是它的活性代謝物 cetirizine 或其他藥物，並非 Hydroxyzine 本身的試驗。此外，近年立場聲明（如 CSACI 2019）建議新一代抗組織胺因安全性較佳，應作為過敏性鼻炎與蕁麻疹的第一線用藥。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下表依優先順序列出較相關者（以 Review 為主，無 RCT）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [28913986](https://pubmed.ncbi.nlm.nih.gov/28913986/) | 2017 | Review | Allergy Asthma Immunol Res | 慢性自發性蕁麻疹以抗組織胺為起點，過去曾使用 hydroxyzine 等第一代藥物，劑量常需高於過敏性鼻炎 |
| [31582993](https://pubmed.ncbi.nlm.nih.gov/31582993/) | 2019 | Review | Allergy Asthma Clin Immunol | 立場聲明：第一代抗組織胺（含 hydroxyzine）有鎮靜、認知受損等副作用，新一代應為首選 |
| [16278258](https://pubmed.ncbi.nlm.nih.gov/16278258/) | 2005 | Review | Ann Pharmacother | 回顧第一代與新一代口服抗組織胺用於過敏性鼻炎與慢性特發性蕁麻疹的療效與安全性 |
| [12113226](https://pubmed.ncbi.nlm.nih.gov/12113226/) | 2002 | Review | Clin Allergy Immunol | H1 拮抗劑對兒童過敏性鼻結膜炎有一級證據支持 |
| [10582734](https://pubmed.ncbi.nlm.nih.gov/10582734/) | 1999 | Review | Ann Allergy Asthma Immunol | 彙整 cetirizine（Hydroxyzine 代謝物）在皮膚疾病的療效與安全性 |
| [7528133](https://pubmed.ncbi.nlm.nih.gov/7528133/) | 1994 | 藥理與臨床回顧 | Drugs | Loratadine 與 hydroxyzine 等藥物在對照研究中療效相當 |
| [11034010](https://pubmed.ncbi.nlm.nih.gov/11034010/) | 2000 | Case report | J Clin Gastroenterol | Cetirizine 引起膽汁鬱滯的個案（安全性訊號，非療效證據） |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-48205 | POLIZINE TAB 10MG | 單一成分 | NATURAL HEALTH RESOURCES COMPANY LIMITED | 有效 |
| HK-58686 | ALLERAX-FC TAB 10MG | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-48897 | HYDROXYZINE TAB 25MG | 單一成分 | EUROPHARM LAB CO LTD | 有效 |
| HK-43483 | APO-HYDROXYZINE CAP 25MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-49038 | HYDROXYZINE TAB 10MG | 單一成分 | EUROPHARM LAB CO LTD | 有效 |

上表列出其中 5 張（共 11 張）。

<!-- licenses:end -->

上表列出部分許可證；香港含本藥成分的許可證皆為單方製劑。

<!-- review:begin hk-lic-20261201s-hydroxyzine-1 -->

> **查核更正（2026-12-01）**：原文為「以上為 11 張有效許可證中的 5 張，均為單方製劑，無已註銷者。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-hydroxyzine-1 -->

<!-- review:begin hk-lf-20261225-hydroxyzine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Hydroxyzine 在資料中有 11 項註冊，其中 11 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | hydroxyzine hydrochloride | 11 |
| 註冊證持有商 | NATURAL HEALTH RESOURCES COMPANY LIMITED | 2 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 2 |
| 註冊證持有商 | HIND WING CO LTD | 2 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 2 |
| 註冊證持有商 | TRENTON-BOMA LTD | 1 |
| 註冊證持有商 | 其餘 2 項 | 2 |
| 製劑類別 | 單一成分 | 11 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 11 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-hydroxyzine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（非仿單文字）：高血壓、癲癇、肝病、膽囊疾病、甲狀腺功能低下或亢進、消化性潰瘍、開角型與閉角型青光眼、精神疾病、糖尿病、良性前列腺增生、物質濫用或依賴、冠狀動脈疾病、心肌梗塞、心臟傳導疾病、心臟猝死及其他心血管疾病。
- **藥物交互作用**：共查得 100 筆，以下為主要的 Major 等級：
  - Morphine
  - Potassium citrate
  - Dolasetron
  
  另有多筆 Moderate 等級，如抗膽鹼藥（Atropine、Hyoscyamine、Dicyclomine、Trospium）、Clarithromycin、Levofloxacin 等。
- **文獻提示的風險**：鎮靜、抗膽鹼負擔、QT 延長風險，以及老年與兒童劑量需特別留意。

完整警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold（針對「過敏性蕁麻疹」）**

**理由：**
- 此外，蕁麻疹本已是既有適應症，新增價值有限，且新一代抗組織胺為首選。
- 同一份預測中，**寒冷性蕁麻疹 (Cold Urticaria)** 的證據較佳（L3）：有 1984 年比較 hydroxyzine 與其他藥物的雙盲研究（PMID 6480953）及單一病人研究（PMID 475987），可考慮以 Proceed with Guardrails 方式作為優先探索方向。其餘預測（酒糟性結膜炎、頑固型異位性皮膚炎、異位性 IgE 反應性）僅有模型分數，建議 Hold。

**若要推進需要：**
- 取得 Hydroxyzine 專屬的作用機轉資料（MOA）
- 取得香港許可證的核准適應症文字與仿單警語、禁忌症
- 設計或檢索 Hydroxyzine 對蕁麻疹的對照試驗，並與新一代抗組織胺做比較
- 建立安全性監測計畫，涵蓋鎮靜、抗膽鹼作用、QT 延長，以及老年與兒童族群的劑量

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: hydroxyzine hydrochloride prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a3e389f-391d-4f37-9e34-ce3c6f5fe8c1) |
| 2026-12-01 | 「11 張有效中的 5 張，均單方，無已註銷」→「上表列部分；皆為單方」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 11 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

