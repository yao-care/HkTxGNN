---
layout: default
title: Rivaroxaban
parent: 僅模型預測 (L5)
nav_order: 781
evidence_level: L5
indication_count: 4
last_modified_at: 2027-01-01
description: "Rivaroxaban：預測新適應症為類風濕性關節炎 (Rheumatoid Arthritis)（證據等級 L5）。原適應症：本次彙整資料未載明"
monitor_inn: "RIVAROXABAN"
predicted_indications: ["rheumatoid arthritis", "gout", "HIV infectious disease", "brachydactyly-syndactyly syndrome"]
---

# Rivaroxaban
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

## Rivaroxaban：從（原適應症未載明）到類風濕性關節炎
{: .text-alpha }

## 一句話總結

Rivaroxaban 是直接 Factor Xa 抑制劑（口服抗凝血劑），在香港已有多張單方許可證，但本次彙整的資料未載明原核准適應症。
TxGNN 模型預測它可能對**類風濕性關節炎 (Rheumatoid Arthritis)** 有效，但目前**沒有任何相關臨床試驗**，僅有 **4 篇間接相關文獻**，證據仍屬模型預測階段。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本次彙整資料未載明 |
| 預測新適應症 | 類風濕性關節炎 (Rheumatoid Arthritis) |
| TxGNN 預測分數 | 0.9957 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 36 張／共 36 張） |
| 許可證數 | 36 張（有效 36 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Rivaroxaban 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「XARELTO 為一種選擇性 FXa 抑制劑。其活性不需要輔因子（例如抗凝血酶 III [Anti-thrombin III]）。Rivaroxaban 可抑制游離 FXa 及凝血酶原酶（prothrombinase）活性。Rivaroxaban 對血小板凝集無直接作用，但可間接抑制由凝血酶誘發的血小板凝集。」英文原文："XARELTO is a selective inhibitor of FXa. It does not require a cofactor (such as Anti-thrombin III) for activity. Rivaroxaban inhibits free FXa and prothrombinase activity. Rivaroxaban has no direct effect on platelet aggregation, but indirectly inhibits platelet aggregation induced by thrombin."（[DailyMed: Xarelto (rivaroxaban) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10db92f9-2300-4a80-836b-673e1ae91610)，版本日期 2026-09-10；查閱日期 2026-11-19）。已知 rivaroxaban 是直接 Factor Xa 抑制劑，主要用於抗凝血治療。

理論上，類風濕性關節炎存在「凝血與發炎的交互作用」：凝血酶與 FXa 可能透過 PAR-1/PAR-2 訊號促進滑膜發炎，且類風濕性關節炎患者本身血栓風險較高。這是此預測在機轉上可能成立的假說。

不過，目前檢索到的文獻僅涵蓋下肢靜脈血栓處置、自體免疫疾病的凝血酶生成檢測，以及心房顫動的用藥順從性，**沒有任何研究測試 rivaroxaban 是否能治療類風濕性關節炎本身**。因此這個連結仍是計算預測與理論假說，並非已被證實的疾病修飾作用。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [33141212](https://pubmed.ncbi.nlm.nih.gov/33141212/) | 2020 | Review | JAMA | 下肢深層靜脈血栓的診斷與治療回顧，與類風濕性關節炎療效無直接關聯 |
| [34175144](https://pubmed.ncbi.nlm.nih.gov/34175144/) | 2021 | Review | La Revue de medecine interne | 凝血酶生成檢測可用於評估自體免疫疾病的高凝血狀態與心血管風險 |
| [29621248](https://pubmed.ncbi.nlm.nih.gov/29621248/) | 2018 | Cohort | PloS one | 非瓣膜性心房顫動患者使用 rivaroxaban 與 apixaban 的用藥順從性比較 |
| [41918541](https://pubmed.ncbi.nlm.nih.gov/41918541/) | 2026 | Case report | Cureus | 服用口服類固醇的類風濕性關節炎合併心房顫動患者，抗凝治療下仍發生栓塞事件的個案 |

---

<!-- review:begin hk-lt-20261225-rivaroxaban-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Rivaroxaban 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04258488](https://clinicaltrials.gov/study/NCT04258488) | Long-term Anticoagulation With Oral Factor Xa Inhibitor Versus Vitamin K Antagonist After Mechanical Aortic Valve Replacement | Phase 4 | Recruiting | 1300 | Queen Mary Hospital | 2022-02-21 – 2028-12-30 |
| [NCT00403767](https://clinicaltrials.gov/study/NCT00403767) | An Efficacy and Safety Study of Rivaroxaban With Warfarin for the Prevention of Stroke and Non-Central Nervous System Systemic Embolism in Patients Wi… | Phase 3 | Completed | 14269 | Aberdeen · Hong Kong · Kln，另有 1 間 | 2006-12 – 2010-09 |
| [NCT00571649](https://clinicaltrials.gov/study/NCT00571649) | Venous Thromboembolic Event (VTE) Prophylaxis in Medically Ill Patients | Phase 3 | Completed | 8101 | Shatin | 2007-12 – 2010-11 |
| [NCT00439777](https://clinicaltrials.gov/study/NCT00439777) | Oral Direct Factor Xa Inhibitor Rivaroxaban in Patients With Acute Symptomatic Pulmonary Embolism - The EINSTEIN PE Study | Phase 3 | Completed | 4833 | Hong Kong · Wan Chai | 2007-03 – 2011-12 |
| [NCT00440193](https://clinicaltrials.gov/study/NCT00440193) | Oral Direct Factor Xa Inhibitor Rivaroxaban in Patients With Acute Symptomatic Deep Vein Thrombosis - The EINSTEIN DVT Study | Phase 3 | Completed | 3449 | Hong Kong · Wan Chai | 2007-03 – 2010-04 |
| [NCT00439725](https://clinicaltrials.gov/study/NCT00439725) | Once - Daily Oral Direct Factor Xa Inhibitor Rivaroxaban In The Long-Term Prevention Of Recurrent Symptomatic Venous Thromboembolism In Patients With… | Phase 3 | Completed | 1197 | Hong Kong | 2007-02 – 2009-09 |
| [NCT02234843](https://clinicaltrials.gov/study/NCT02234843) | EINSTEIN Junior: Oral Rivaroxaban in Children With Venous Thrombosis | Phase 3 | Completed | 500 | Hong Kong | 2014-11-13 – 2019-01-30 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 7 項，表中列出 7 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-rivaroxaban-1 -->

## 香港上市資訊

香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出部分主要許可證（資料中未提供劑型與核准適應症文字）：

<!-- review:begin hk-lic-20261117-rivaroxaban-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 20 張有效單方許可證，以下列出 5 張主要許可證（資料中未提供劑型與核准適應症文字）：」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對；2026-11-24 依 2026-11-20 版註冊名單更新：新增 HK-69294～HK-69296 RIVAROXABAN TEVA TABLETS 10／15／20MG）。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261117-rivaroxaban-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-57861 | XARELTO TAB 10MG | 單一成分 | BAYER HEALTHCARE LIMITED | 有效 |
| HK-61395 | XARELTO TAB 20MG | 單一成分 | BAYER HEALTHCARE LIMITED | 有效 |
| HK-61396 | XARELTO TAB 15MG | 單一成分 | BAYER HEALTHCARE LIMITED | 有效 |
| HK-67833 | RIVAROXABAN SANDOZ TABLETS 20MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-68572 | RALTEG 20 TABLETS 20MG | 單一成分 | I & C (HONG KONG) LIMITED | 有效 |

上表列出其中 5 張（共 36 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-rivaroxaban-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Rivaroxaban 在資料中有 36 項註冊，其中 36 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | rivaroxaban | 36 |
| 註冊證持有商 | BAYER HEALTHCARE LIMITED | 12 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 3 |
| 註冊證持有商 | ABBOTT LAB LTD | 3 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 3 |
| 註冊證持有商 | AUGXANO HONG KONG LIMITED | 3 |
| 註冊證持有商 | 其餘 4 項 | 12 |
| 製劑類別 | 單一成分 | 36 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 36 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2027-01-01

<!-- review:end hk-lf-20261225-rivaroxaban-1 -->

## 安全性考量

- **知識圖譜中的禁忌疾病**（來自 TxGNN 知識圖譜的藥物－疾病關聯，非仿單內容）：肝衰竭、腎臟疾病、輸尿管積膿、肝臟疾病、膽囊疾病、凝血疾病。
- **藥物交互作用**：共查得 100 筆，以下列出部分主要者：
  - 嚴重 (Major)：Acetylsalicylic acid（阿斯匹靈）、Cobicistat、Deferasirox、Ibritumomab tiuxetan、Tositumomab (I-131)
  - 中度 (Moderate)：Aprepitant、Dexamethasone、Cimetidine、Clarithromycin、Miconazole、Clotrimazole 等

其餘警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- TxGNN 分數雖高（0.9957），但沒有任何臨床試驗，文獻也只有間接相關內容，證據等級為 L5。
- 凝血與發炎交互作用的機轉僅屬假說，且香港仿單的警語與禁忌資料尚未取得，無法進入安全性篩選。

**若要推進需要：**
- 取得香港衛生署仿單，補齊原適應症、警語與禁忌資料
- 取得 DrugBank 的作用機轉資料，強化機轉連結分析
- 進行類風濕性關節炎的前臨床研究（如 FXa/PAR 訊號在滑膜發炎中的作用）
- 評估類風濕性關節炎患者的出血風險與常用藥物（如類固醇、NSAIDs）的交互作用，再考慮設計探索性臨床試驗

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 20 張有效單方許可證，以下列出 5 張主要許可證（資料中未提供劑型與」→「香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Xarelto (rivaroxaban) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10db92f9-2300-4a80-836b-673e1ae91610) |
| 2027-01-01 | 香港註冊資料的事實摘要（以仍在名單的 36 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 7 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

