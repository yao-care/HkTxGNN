---
layout: default
title: Venetoclax
parent: 僅模型預測 (L5)
nav_order: 930
evidence_level: L5
indication_count: 6
monitor_inn: "VENETOCLAX"
predicted_indications: ["Hodgkins lymphoma", "chronic myelogenous leukemia, BCR-ABL1 positive", "Ewing sarcoma", "follicular lymphoma", "metastatic neoplasm", "malignant spiradenoma"]
last_modified_at: 2026-11-24
description: "Venetoclax：預測新適應症為Hodgkins lymphoma（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Venetoclax
{: .fs-9 }

證據等級: **L5** | 預測適應症: **6** 個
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

## Venetoclax: Hodgkins lymphoma
{: .text-alpha }

## 一句話總結

Venetoclax 是口服 BCL-2 抑制劑，知識圖譜記錄的原適應症關係為急性淋巴性白血病與 Richter 症候群。
TxGNN 模型預測它可能對**何杰金氏淋巴瘤 (Hodgkin's lymphoma)** 有效，但目前沒有任何研究直接針對此疾病，因此證據等級僅為 **L5**；支持證據多來自其他 B 細胞淋巴瘤。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Hodgkins lymphoma |
| TxGNN 預測分數 | 0.9951 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Venetoclax 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Venetoclax 是一種具選擇性且可口服生體可用的 BCL-2 小分子抑制劑，BCL-2 為一種抗細胞凋亡蛋白。已證實 BCL-2 在 CLL 及 AML 細胞中過度表現，並在其中介導腫瘤細胞存活，且與對化學治療藥物的抗藥性有關。」英文原文："Venetoclax is a selective and orally bioavailable small-molecule inhibitor of BCL-2, an anti-apoptotic protein. Overexpression of BCL-2 has been demonstrated in CLL and AML cells where it mediates tumor cell survival and has been associated with resistance to chemotherapeutics."（[DailyMed: Venclexta (venetoclax) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b118a40d-6b56-cee3-10f6-ded821a97018)，版本日期 2026-05-20；查閱日期 2026-11-19）。根據本報告彙整的資料，venetoclax 是選擇性 BCL-2 抑制劑，能恢復惡性 B 細胞的細胞凋亡能力。

古典型何杰金氏淋巴瘤對 BCL-2 的依賴程度低於慢性淋巴球性白血病、非何杰金氏淋巴瘤或被套細胞淋巴瘤，因此機轉上的連結合理但屬間接。此外，文獻指出 Richter 轉化偶爾可呈現何杰金氏淋巴瘤型態；TxGNN 模型（深度學習）的分數可能反映模型從相關疾病之間學到的相似性，而非生物學證據。

TxGNN 的高分是計算預測，不能取代臨床證據。現有臨床資料多來自 B 細胞非何杰金氏淋巴瘤或混合型復發／難治性淋巴惡性腫瘤，缺乏何杰金氏淋巴瘤專屬研究。

## 臨床試驗證據

下列試驗皆未以何杰金氏淋巴瘤為專屬研究對象，僅列出最相關的淋巴瘤研究：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT03223610](https://clinicaltrials.gov/study/NCT03223610) | Phase 1/2 | 招募中 | 155 | ViPOR 複方（venetoclax、ibrutinib、prednisone、obinutuzumab、lenalidomide）用於復發／難治性 B 細胞淋巴瘤，尚無何杰金氏專屬結果 |
| [NCT05371054](https://clinicaltrials.gov/study/NCT05371054) | Phase 1/2 | 完成 | 8 | VIP152＋venetoclax＋prednisone 用於復發／難治性淋巴惡性腫瘤，樣本極少 |
| [NCT03036904](https://clinicaltrials.gov/study/NCT03036904) | Phase 1 | 完成 | 31 | Venetoclax＋DA-EPOCH-R 用於侵襲性 B 細胞淋巴瘤，以 DLBCL 為主 |
| [NCT02611323](https://clinicaltrials.gov/study/NCT02611323) | Phase 1/2 | 完成 | 133 | Obinutuzumab／rituximab＋polatuzumab＋venetoclax 用於濾泡性淋巴瘤與 DLBCL，間接相關 |
| [NCT04447716](https://clinicaltrials.gov/study/NCT04447716) | Phase 1 | 進行中（不再招募） | 4 | Venetoclax＋lenalidomide＋rituximab 用於惰性非何杰金氏淋巴瘤，樣本極少 |
| [NCT03112174](https://clinicaltrials.gov/study/NCT03112174) | Phase 3 | 完成 | 366 | Ibrutinib＋venetoclax 對比 ibrutinib＋安慰劑，用於被套細胞淋巴瘤 |
| [NCT03984448](https://clinicaltrials.gov/study/NCT03984448) | Phase 2/3 | 進行中（不再招募） | 363 | Venetoclax＋化學免疫療法用於 MYC/BCL2 雙打擊淋巴瘤 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [40009494](https://pubmed.ncbi.nlm.nih.gov/40009494/) | 2025 | RCT | Blood | MURANO 最終分析：venetoclax＋rituximab 用於復發／難治性 CLL，優於 bendamustine＋rituximab（疾病為 CLL，非本預測適應症） |
| [38700035](https://pubmed.ncbi.nlm.nih.gov/38700035/) | 2024 | Cohort | Am J Hematol | Polatuzumab＋venetoclax＋抗 CD20 用於復發／難治性 FL 與 DLBCL |
| [38264906](https://pubmed.ncbi.nlm.nih.gov/38264906/) | 2024 | Phase 1 | Leuk Lymphoma | Bendamustine、rituximab、ibrutinib、venetoclax 用於被套細胞淋巴瘤，常見血小板低下 |
| [28724540](https://pubmed.ncbi.nlm.nih.gov/28724540/) | 2017 | Review | Blood | 回顧 BCL-2 在 B 細胞淋巴瘤中的角色與 venetoclax |
| [35659041](https://pubmed.ncbi.nlm.nih.gov/35659041/) | 2022 | 文獻回顧 | J Hematol Oncol | 淋巴惡性腫瘤使用 venetoclax 的經驗，常見腫瘤溶解症候群與骨髓抑制 |
| [33775465](https://pubmed.ncbi.nlm.nih.gov/33775465/) | 2021 | 文獻回顧 | Blood Rev | Richter 轉化，少數情況為何杰金氏淋巴瘤 |

<!-- review:begin hk-lt-20261225-venetoclax-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Venetoclax 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT06764238](https://clinicaltrials.gov/study/NCT06764238) | Newly-diagnosed Intermediate/High Risk Pediatric B-cell ALL Protocol | Phase 2/3 | Recruiting | 1800 | Hong Kong Children's Hospital | 2025-01-03 – 2031-06 |
| [NCT03768063](https://clinicaltrials.gov/study/NCT03768063) | A Study in Patients Previously Enrolled in a Genentech and/or F. Hoffmann-La Roche Ltd Sponsored Atezolizumab Study | Phase 3 | Active Not Recruiting | 1000 | Queen Mary Hospital | 2019-02-28 – 2028-07-05 |
| [NCT06855810](https://clinicaltrials.gov/study/NCT06855810) | Newly-diagnosed Pediatric T-cell ALL Protocol | Phase 2/3 | Recruiting | 610 | Hong Kong Children's Hospital | 2025-03-11 – 2031-06 |
| [NCT06852222](https://clinicaltrials.gov/study/NCT06852222) | A Study of Bleximenib, Venetoclax and Azacitidine For Treatment of Participants With Newly Diagnosed Acute Myeloid Leukemia (AML) | Phase 3 | Recruiting | 600 | Queen Mary Hospital | 2025-06-04 – 2029-08-15 |
| [NCT05079230](https://clinicaltrials.gov/study/NCT05079230) | Study of Magrolimab Versus Placebo in Combination With Venetoclax and Azacitidine in Participants With Acute Myeloid Leukemia | Phase 3 | Terminated | 378 | Department of Medicine and Therapeutics, The Chinese University of Hong Kong, Prince of Wales Hospital · Princess Margaret Hospital · Queen Mary Hospital，另有 1 間 | 2022-07-07 – 2024-04-11 |
| [NCT04778397](https://clinicaltrials.gov/study/NCT04778397) | Study of Magrolimab in Combination With Azacitidine Versus Physician's Choice of Venetoclax in Combination With Azacitidine or Intensive Chemotherapy… | Phase 3 | Terminated | 258 | Prince of Wales Hospital, The Chinese University of Hong Kong · Queen Mary Hospital | 2021-07-01 – 2024-03-25 |
| [NCT02980731](https://clinicaltrials.gov/study/NCT02980731) | A Study Evaluating the Impact of Venetoclax on the Quality of Life for Subjects With Relapsed (Your Cancer Has Come Back) or Refractory (no Response t… | Phase 3 | Completed | 210 | Prince of Wales Hospital /ID# 150837 · Queen Mary Hospital /ID# 150836 | 2016-12-13 – 2021-12-29 |
| [NCT03844048](https://clinicaltrials.gov/study/NCT03844048) | An Extension Study of Venetoclax for Subjects Who Have Completed a Prior Venetoclax Clinical Trial | Phase 3 | Active Not Recruiting | 165 | Queen Mary Hospital /ID# 224944 | 2019-09-06 – 2027-08 |
| [NCT05155709](https://clinicaltrials.gov/study/NCT05155709) | A Study of Siremadlin in Combination With Venetoclax Plus Azacitidine in Adult Participants With Acute Myeloid Leukemia (AML) Who Are Ineligible for C… | Phase 1 | Completed | 14 | Novartis Investigative Site | 2022-05-17 – 2024-04-17 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 9 項，表中列出 9 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-venetoclax-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65283 | VENCLEXTA TABLETS 50MG | 單一成分 | ABBVIE LIMITED | 有效 |
| HK-65285 | VENCLEXTA TABLETS 100MG | 單一成分 | ABBVIE LIMITED | 有效 |
| HK-65284 | VENCLEXTA TABLETS 10MG | 單一成分 | ABBVIE LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單一成分製劑，持有人為 ABBVIE LIMITED。

<!-- review:begin hk-lic-20261201s-venetoclax-1 -->

> **查核更正（2026-12-01）**：原文為「三張皆為單一成分製劑，持有人為 ABBVIE LIMITED，狀態有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-venetoclax-1 -->

<!-- review:begin hk-lf-20261225-venetoclax-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Venetoclax 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | venetoclax | 3 |
| 註冊證持有商 | ABBVIE LIMITED | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-venetoclax-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（BCL-2 抑制劑） |
| 骨髓抑制風險 | 文獻指出骨髓抑制與腫瘤溶解症候群為最常見的毒性 |
| 監測項目 | CBC（含分類）、腫瘤溶解相關電解質、肝腎功能 |

其餘項目請參考原廠仿單的警語與注意事項。

## 安全性考量

- **藥物交互作用**：資料庫共查得 100 筆交互作用，以下列出部分主要者：
  - 嚴重（Major）：Aprepitant、Dexamethasone、Clarithromycin、Eliglustat、Rolapitant、Fidaxomicin、Cobicistat、Deferiprone、Samarium (153Sm) lexidronam
  - 中度（Moderate）：Alvimopan、Loperamide、Cimetidine、Naldemedine、Metreleptin、Miconazole、Rifaximin、Clotrimazole、Troglitazone、Deferasirox
  - 輕微（Minor）：Naloxegol

警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗或文獻直接研究 venetoclax 用於何杰金氏淋巴瘤，證據僅為 L5（模型預測）。
- 古典型何杰金氏淋巴瘤對 BCL-2 依賴較低，且現有淋巴瘤資料多為其他亞型。

**若要推進需要：**
- 何杰金氏淋巴瘤細胞 BCL-2 依賴性的前臨床或生物標記研究
- 何杰金氏淋巴瘤專屬的早期臨床試驗（Phase 1/2）
- 完整的作用機轉資料與香港仿單的警語、禁忌症
- 骨髓抑制與腫瘤溶解症候群的監測計畫，以及主要交互作用藥物（如 CYP3A 強抑制劑）的處置原則

---

**補充：本次資料中的其他預測適應症（供參考）**

| 預測適應症 | TxGNN 分數 | 證據概況 | 建議 |
|-----------|-----------|---------|------|
| 濾泡性淋巴瘤 | 0.9915 | 有多項 Phase 1/2 與 Phase 2 研究，無 Phase 3 | Proceed with Guardrails |
| 尤文氏肉瘤 | 0.9921 | 僅前臨床研究，無臨床試驗 | Hold |
| 轉移性腫瘤 | 0.9914 | 類別非特異，實體瘤證據限於 Phase 1、病例與前臨床 | 研究問題 |
| 惡性汗腺瘤 | 0.9912 | 無試驗與文獻 | Hold |

註：以上各適應症的證據等級為資料庫原始評分，未依本報告「須有直接研究該疾病」的上限規則重新核對，僅供參考。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Venclexta (venetoclax) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b118a40d-6b56-cee3-10f6-ded821a97018) |
| 2026-12-01 | 「三張皆為單一成分製劑，持有人為 ABBVIE LIMIT…」→「上表所列許可證皆為單一成分製劑，持有人為 ABBVIE …」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 9 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

