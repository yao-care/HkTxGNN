---
layout: default
title: Lamotrigine
parent: 高證據等級 (L1-L2)
nav_order: 506
evidence_level: L2
indication_count: 2
last_modified_at: 2026-11-24
description: "Lamotrigine：預測新適應症為三叉神經腫瘤（證據等級 L2）。原適應症：癲癇"
monitor_inn: "LAMOTRIGINE"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia"]
---

# Lamotrigine
{: .fs-9 }

證據等級: **L2** | 預測適應症: **2** 個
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

## Lamotrigine：從癲癇到三叉神經腫瘤
{: .text-alpha }

## 一句話總結

Lamotrigine 是一種抗癲癇藥物，原本用於癲癇、部分性癲癇與 Lennox-Gastaut 症候群等。
TxGNN 模型排名第一的預測是「三叉神經腫瘤」，但這項預測缺乏機轉支持，應視為模型假象。
證據最完整的新適應症是**三叉神經痛 (Trigeminal Neuralgia)**，目前有 **2 個臨床試驗**和 **多篇文獻**支持（以下以三叉神經痛為主要評估對象）。

> 說明：預測排名第一的「三叉神經腫瘤」(TxGNN 分數 0.9997) 僅有 2 篇與腫瘤治療無關的三叉神經痛文獻，沒有臨床試驗，也沒有可信的機轉連結，分數高的原因應是 TxGNN 模型（深度學習）學到的相關疾病之間的相似性，而非生物學證據。因此本報告把有實際證據的「三叉神經痛」作為主要評估對象，並另列其他預測供參考。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 癲癇（部分性癲癇、Lennox-Gastaut 症候群等；香港許可證資料中未載明核准適應症文字） |
| 預測新適應症 | 三叉神經痛 (Trigeminal Neuralgia)；排名第一的「三叉神經腫瘤」不建議推進 |
| TxGNN 預測分數 | 三叉神經痛 0.9989（三叉神經腫瘤 0.9997） |
| 證據等級 | L2（三叉神經痛）；三叉神經腫瘤為 L5 |
| 香港上市 | 上市中（有效許可證 22 張／共 22 張） |
| 許可證數 | 22 張（有效 22 張） |
| 建議決策 | 三叉神經痛：Proceed with Guardrails；三叉神經腫瘤：Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Lamotrigine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Lamotrigine發揮抗驚厥作用的確切機制未明。在用於檢測抗驚厥活性的動物模型中，lamotrigine在最大電休克（MES）及戊四氮（scMet）試驗中能有效防止癲癇發作擴散，並在用於評估抗癲癇活性的視覺及電誘發後放電（EEAD）試驗中防止癲癇發作。」英文原文："The precise mechanism(s) by which lamotrigine exerts its anticonvulsant action are unknown. In animal models designed to detect anticonvulsant activity, lamotrigine was effective in preventing seizure spread in the maximum electroshock (MES) and pentylenetetrazol (scMet) tests, and prevented seizures in the visually and electrically evoked after-discharge (EEAD) tests for antiepileptic activity."（[DailyMed: Lamotrigine Kit (lamotrigine) prescribing information, OWP Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=474fb321-575c-4b97-9dbe-080061652ee4)，版本日期 2026-10-12；查閱日期 2026-11-19）。根據已知藥理，lamotrigine 可阻斷電壓門控鈉通道並抑制麩胺酸釋放，這是抗癲癇藥物的典型作用方式。

三叉神經痛的成因多為血管壓迫三叉神經根，造成局部去髓鞘與異常放電。鈉通道阻斷可減少這種過度興奮的神經放電，與一線藥物 carbamazepine、oxcarbazepine 的機轉相同。歐洲神經學會 (EAN) 2019 年指引將 lamotrigine 列為輔助或替代選項，而非一線用藥。

相對地，「三叉神經腫瘤」的高分來自 TxGNN 模型（深度學習），可能反映模型學到的與三叉神經痛等相關疾病之間的相似性，而非生物學證據。Lamotrigine 沒有已知的抗腫瘤活性，兩篇檢索到的文獻也都不是在談以 lamotrigine 治療腫瘤。

---

## 臨床試驗證據

以下為三叉神經痛的試驗（三叉神經腫瘤無臨床試驗）：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00913107](https://clinicaltrials.gov/study/NCT00913107) | Phase 2/3 | 完成 | 21 | Lamotrigine 與 carbamazepine 用於三叉神經痛的療效與安全性比較；樣本小，僅支持 Phase 2 等級證據 |
| [NCT00203229](https://clinicaltrials.gov/study/NCT00203229) | NA | 完成 | 20 | 雙盲、安慰劑對照的附加治療試驗，評估 lamotrigine 減少發作的效果與安全性；階段未分類且人數少 |

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [37892981](https://pubmed.ncbi.nlm.nih.gov/37892981/) | 2023 | 系統性回顧 | Biomedicines | 彙整三叉神經痛各類藥物的療效與副作用 |
| [30860637](https://pubmed.ncbi.nlm.nih.gov/30860637/) | 2019 | 指引 | Eur J Neurol | 歐洲神經學會三叉神經痛處置指引 |
| [34108244](https://pubmed.ncbi.nlm.nih.gov/34108244/) | 2021 | Review | Pract Neurol | 三叉神經痛實務指南，涵蓋診斷與藥物及手術治療 |
| [31908187](https://pubmed.ncbi.nlm.nih.gov/31908187/) | 2020 | Review | Mol Pain | 從病理生理到藥物治療的概覽 |
| [38870050](https://pubmed.ncbi.nlm.nih.gov/38870050/) | 2024 | Review | Expert Rev Neurother | carbamazepine 與 oxcarbazepine 有效但副作用多；第三代抗癲癇藥可作為輔助或單一療法 |
| [24297457](https://pubmed.ncbi.nlm.nih.gov/24297457/) | 2013 | 系統性回顧 | Cochrane Database Syst Rev | Lamotrigine 用於慢性神經痛與纖維肌痛，更新未新增研究 |
| [38246671](https://pubmed.ncbi.nlm.nih.gov/38246671/) | 2024 | 文獻回顧 | No Shinkei Geka | carbamazepine 為一線；lamotrigine 等在日本為仿單外使用，亦有效 |
| [11903537](https://pubmed.ncbi.nlm.nih.gov/11903537/) | 2001 | Review | Headache | 抗癲癇藥物於叢集性頭痛與三叉神經痛的應用 |

---

## 其他預測適應症（供參考）

| 預測適應症 | TxGNN 分數 | 證據等級 | 評估 |
|-----------|-----------|---------|------|
| 三叉神經腫瘤 | 0.9997 | L5 | 無機轉連結，相關文獻皆為三叉神經痛，不建議推進 |

---

<!-- review:begin hk-lt-20261225-lamotrigine-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Lamotrigine 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00137709](https://clinicaltrials.gov/study/NCT00137709) | Hormone Profiles in Adults With Newly Diagnosed Epilepsy | Phase 4 | Unknown | 80 | United Christian Hospital · Prince of Wales Hospital | 2004-11 – 2008-07 |
| [NCT00280059](https://clinicaltrials.gov/study/NCT00280059) | Study Of The Safety And Efficacy Of Lyrica In The Treatment Of Newly Diagnosed Partial Epilepsy | Phase 3 | Completed | 660 | Pfizer Investigational Site | 2006-08 – 2010-04 |
| [NCT01357902](https://clinicaltrials.gov/study/NCT01357902) | Lamotrigine Bioequivalence Study to Compare Dispersible Tables With Compressed Tablets in China | Phase 1 | Completed | 24 | GSK Investigational Site | 2011-04-18 – 2011-05-23 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 3 項，表中列出 3 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-lamotrigine-1 -->

## 香港上市資訊

香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。核准適應症文字在資料中未提供。

<!-- review:begin hk-lic-20261117-lamotrigine-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 20 張有效單方許可證，無已註銷者。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-lamotrigine-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-37451 | LAMICTAL TAB 100MG | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-37452 | LAMICTAL TAB 50MG | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-39443 | LAMICTAL DISPERSIBLE TAB 5MG | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-56609 | LAMOTRIGINE-TEVA 100MG TAB | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-57291 | APO-LAMOTRIGINE TAB 100MG | 單一成分 | HIND WING CO LTD | 有效 |

上表列出其中 5 張（共 22 張）。

<!-- licenses:end -->

另有 PMS-Lamotrigine、Lamoga、Epsylam DT、Lamotrix、Lamepil 等其他品牌，香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。

<!-- review:begin hk-lic-20261117-lamotrigine-2 -->

> **查核更正（2026-11-24）**：原文為「另有 PMS-Lamotrigine、Lamoga、Epsylam DT、Lamotrix、Lamepil 等其他品牌，合計 20 張。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-lamotrigine-2 -->

---

<!-- review:begin hk-lf-20261225-lamotrigine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Lamotrigine 在資料中有 22 項註冊，其中 22 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | lamotrigine | 22 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 4 |
| 註冊證持有商 | GLAXOSMITHKLINE LIMITED | 4 |
| 註冊證持有商 | TRENTON-BOMA LTD | 3 |
| 註冊證持有商 | HEALTH ALLIANCE INTERNATIONAL CO LTD | 3 |
| 註冊證持有商 | HANG LUNG TRADING (H.K.) CO | 3 |
| 註冊證持有商 | 其餘 3 項 | 5 |
| 製劑類別 | 單一成分 | 22 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 22 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-lamotrigine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自藥物－疾病關聯，非仿單原文）：焦慮症、神經官能症、情感遲鈍症、肝病、膽囊疾病、血小板減少、嗜中性球減少、顆粒球缺乏症、貧血（含巨球性貧血）、全血球減少、再生不良性貧血、非感染性腦膜炎。
- **藥物交互作用**：資料庫共查得 100 筆。列出的前 20 筆中，中度交互作用包括 Morphine（含脂質體劑型）、Dronabinol、Nabilone、Metoclopramide、Opium、Orlistat；Metformin 為輕度；其餘（如 Omeprazole、Pantoprazole、Doxycycline、Vancomycin 等）等級未知。

香港仿單的警語與禁忌尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Proceed with Guardrails（三叉神經痛）／Hold（三叉神經腫瘤及其他癲癇亞型預測）**

**理由：**
- 三叉神經痛有 1 項已完成的 Phase 2/3 對照試驗（對照 carbamazepine）與 1 項雙盲安慰劑對照試驗，達 L2 證據，且機轉合理；但樣本僅約 20 人，指引僅列為輔助或替代選項。
- 三叉神經腫瘤的高分缺乏機轉與證據支持，不應推進。

**若要推進需要：**
- 取得香港仿單的警語、禁忌與核准適應症資料，完成安全性篩選（目前為阻斷性資料缺口）
- 補充藥物作用機轉資料
- 設計較大樣本的對照試驗，或系統性彙整 lamotrigine 對三叉神經痛的現有試驗數據
- 針對 TxGNN 模型（深度學習）所提示的血液疾病與肝病風險，擬定監測計畫
- 確認三叉神經痛為仿單外使用，並評估其法規路徑

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 20 張有效單方許可證，無已註銷者。」→「香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-24 | 「另有 PMS-Lamotrigine、Lamoga、Epsylam DT、Lam」→「另有 PMS-Lamotrigine、Lamoga、Epsy」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lamotrigine Kit (lamotrigine) prescribing information, OWP Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=474fb321-575c-4b97-9dbe-080061652ee4) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 22 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 3 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

