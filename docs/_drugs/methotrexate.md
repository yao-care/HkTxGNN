---
layout: default
title: Methotrexate
parent: 僅模型預測 (L5)
nav_order: 571
evidence_level: L5
indication_count: 7
monitor_inn: "METHOTREXATE"
predicted_indications: ["pulmonary blastoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "Hodgkins lymphoma", "rhabdomyosarcoma (disease)", "parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
last_modified_at: 2026-11-24
description: "Methotrexate：預測新適應症為肺母細胞瘤 (Pulmonary Blastoma)（證據等級 L5）。原適應症：香港許可證資料未載明核准適應症文字"
---

# Methotrexate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **7** 個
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

## Methotrexate：從急性淋巴性白血病到肺母細胞瘤
{: .text-alpha }

## 一句話總結

Methotrexate（甲氨蝶呤）是抗代謝類藥物，在知識圖譜中記錄的原有用途包括急性淋巴性白血病、類風濕性關節炎、乾癬、蕈狀肉芽腫與非何杰金氏淋巴瘤。
TxGNN 模型排名第一的預測是**肺母細胞瘤 (Pulmonary Blastoma)**（分數 0.9945），但該預測沒有任何臨床試驗或文獻佐證，僅屬模型推論。
本報告把資料較多的候選另列於下，其中**橫紋肌肉瘤**與**何杰金氏淋巴瘤**有較多相關資料，但直接證據仍有限。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料未載明核准適應症文字；知識圖譜記錄的相關疾病包括急性淋巴性白血病、類風濕性關節炎、乾癬、非何杰金氏淋巴瘤（僅為知識圖譜關聯，非核准適應症） |
| 預測新適應症 | 肺母細胞瘤 (Pulmonary Blastoma)（排名第一） |
| TxGNN 預測分數 | 0.9945 |
| 證據等級 | L5（無臨床試驗與文獻） |
| 香港上市 | 上市中（有效許可證 9 張／共 9 張） |
| 許可證數 | 9 張（有效 9 張） |
| 核准數 | 見上列「許可證數」（皆為單一成分） |
| 建議決策 | Hold |

<!-- review:begin hk-lic-20261117-methotrexate-2 -->

> **查核更正（2026-11-24）**：原文為「8 張許可證（皆為單一成分）」。已更正：衞生署藥物辦公室註冊藥劑製品名單（2026-11-13 版）另有 HK-69160 屬於本藥的現行註冊（2026-03 版名單之後新增），原本沒有收進本頁資料（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261117-methotrexate-2 -->

## 為什麼這個預測合理？

根據美國 FDA 核准的 Methotrexate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Methotrexate 抑制二氫葉酸還原酶。二氫葉酸必須先經此酶還原為四氫葉酸，才能在嘌呤核苷酸及胸苷酸的合成中作為一碳基團的載體而被利用。」英文原文："Methotrexate inhibits dihydrofolic acid reductase. Dihydrofolates must be reduced to tetrahydrofolates by this enzyme before they can be utilized as carriers of one-carbon groups in the synthesis of purine nucleotides and thymidylate."（[DailyMed: Jylamvo (methotrexate) prescribing information, SHORLA ONCOLOGY INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=96e931f5-51ae-4bdf-a441-bb0dd26d4c0e)，版本日期 2026-11-05；查閱日期 2026-11-19）。Methotrexate 一般被認為是抗葉酸藥物，可抑制二氫葉酸還原酶（DHFR）與胸苷酸合成，影響快速增殖細胞的 DNA 合成。這是一般藥理知識，並非來自本次彙整的 MOA 資料。

肺母細胞瘤是增殖活躍的胚胎型腫瘤，從抗增殖機轉來看有理論上的合理性，但這純屬計算預測。沒有任何試驗或文獻直接研究 methotrexate 用於肺母細胞瘤，因此不能視為有臨床支持。

## 各預測適應症的證據概況

| 預測適應症 | TxGNN 分數 | 直接證據 | 證據等級 | 建議 |
|-----------|-----------|---------|---------|------|
| 肺母細胞瘤 | 0.9945 | 無 | L5 | Hold |
| 原發性肺淋巴瘤 | 0.9945 | 僅間接文獻（病例報告、一般淋巴瘤與中樞神經淋巴瘤研究） | L5 | Hold |
| 高分化胎兒型肺腺癌 | 0.9942 | 無 | L5 | Hold |
| 何杰金氏淋巴瘤 | 0.9932 | 早期 VBM 方案研究（PMID 14635074、21592816） | L3 | Research Question |
| 橫紋肌肉瘤 | 0.9925 | 高劑量 methotrexate 的 Phase 2 研究（PMID 9329466） | L2 | Research Question |
| 腦膜旁胚胎型橫紋肌肉瘤 | 0.9921 | 無 | L5 | Hold |
| 陰道葡萄狀胚胎型橫紋肌肉瘤 | 0.9921 | 無 | L5 | Hold |

註：原發性肺淋巴瘤的文獻主要涉及中樞神經淋巴瘤或一般淋巴瘤，沒有肺部特定的 methotrexate 研究，依規則等級下修為 L5。何杰金氏淋巴瘤與橫紋肌肉瘤的等級以資料中直接研究該疾病的文獻為準，但這些研究年代久遠、規模小且多為非隨機設計，等級應視為上限。

## 臨床試驗證據

排名第一的肺母細胞瘤：目前無相關臨床試驗登記。

為供參考，下表為排名第五的橫紋肌肉瘤候選所列試驗，其中多數並未直接研究橫紋肌肉瘤：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00357084](https://clinicaltrials.gov/study/NCT00357084) | Phase 2 | 完成 | 53 | Methotrexate 合併糖皮質素治療造血幹細胞移植後急性移植物抗宿主病，並非橫紋肌肉瘤研究 |
| [NCT00253552](https://clinicaltrials.gov/study/NCT00253552) | NA | 終止 | 4 | 使用 filgrastim 動員骨髓之移植先導研究，非 methotrexate 研究 |
| [NCT00003273](https://clinicaltrials.gov/study/NCT00003273) | Phase 2 | 撤銷 | 0 | 幼童惡性腦瘤高劑量化療，無實際資料 |
| [NCT00112645](https://clinicaltrials.gov/study/NCT00112645) | Phase 1 | 完成 | 10 | 小兒實體瘤異體移植毒性研究，methotrexate 為輔助成分 |

## 文獻證據

下表為最相關的文獻（橫紋肌肉瘤與何杰金氏淋巴瘤）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [9329466](https://pubmed.ncbi.nlm.nih.gov/9329466/) | 1997 | Phase 2 試驗 | J Pediatr Hematol Oncol | 高劑量 methotrexate 用於未經治療的高風險不可切除或轉移性橫紋肌肉瘤兒童與青少年 |
| [14635074](https://pubmed.ncbi.nlm.nih.gov/14635074/) | 2003 | 臨床研究 | Cancer | VBM（vinblastine、bleomycin、methotrexate）加放療用於早期何杰金氏淋巴瘤 |
| [21592816](https://pubmed.ncbi.nlm.nih.gov/21592816/) | 2012 | Review | Crit Rev Oncol Hematol | VBM 方案治療早期何杰金氏淋巴瘤，完全緩解率 94-100%，早期試驗有明顯肺毒性 |
| [22156656](https://pubmed.ncbi.nlm.nih.gov/22156656/) | 2011 | 先導研究 | Oncotarget | 小兒節律式四藥方案 |
| [12376811](https://pubmed.ncbi.nlm.nih.gov/12376811/) | 2002 | 病例報告/系列 | Pediatr Nephrol | 高流量血液透析移除 methotrexate，用於高劑量輸注後腎毒性 |

<!-- review:begin hk-lt-20261225-methotrexate-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Methotrexate 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00422227](https://clinicaltrials.gov/study/NCT00422227) | Study Comparing Etanercept With Usual DMARD Therapy in Subjects With Rheumatoid Arthritis in the Asia Pacific Region | Phase 4 | Completed | 300 | Hong Kong | 2007-06 – 2009-03 |
| [NCT07486843](https://clinicaltrials.gov/study/NCT07486843) | Preventing Structural Damage in Early Psoriatic Arthritis | Phase 4 | Recruiting | 108 | The Chinese University of Hong Kong, Prince of Wales Hospital | 2026-03-16 – 2028-12-31 |
| [NCT01007435](https://clinicaltrials.gov/study/NCT01007435) | A Study of Tocilizumab as Monotherapy and in Combination With Methotrexate Versus Methotrexate in Patients With Early Moderate to Severe Rheumatoid Ar… | Phase 3 | Completed | 1162 | QUEEN MARY HOSPITAL; Division of Rheumatology & Clinical Immunology · Pamela Youde Nethersole Eastern Hospital; Department of Medicine · Tuen Mun Hospital; Medicine & Geriatrics | 2009-10-31 – 2014-01-28 |
| [NCT02706873](https://clinicaltrials.gov/study/NCT02706873) | A Study to Compare Upadacitinib (ABT-494) Monotherapy to Methotrexate (MTX) Monotherapy in Adults With Rheumatoid Arthritis (RA) Who Have Not Previous… | Phase 3 | Completed | 1002 | Queen Mary Hospital /ID# 143255 · Tuen Mun Hospital /ID# 143256 | 2016-02-23 – 2022-11-10 |
| [NCT02105636](https://clinicaltrials.gov/study/NCT02105636) | Trial of Nivolumab vs Therapy of Investigator's Choice in Recurrent or Metastatic Head and Neck Carcinoma (CheckMate 141) | Phase 3 | Completed | 361 | Local Institution | 2014-05-29 – 2021-09-10 |
| [NCT03007147](https://clinicaltrials.gov/study/NCT03007147) | Imatinib Mesylate and Combination Chemotherapy in Treating Patients With Newly Diagnosed Philadelphia Chromosome Positive Acute Lymphoblastic Leukemia | Phase 3 | Active Not Recruiting | 352 | Hong Kong Children's Hospital | 2017-08-08 – 2034-09-30 |
| [NCT01856478](https://clinicaltrials.gov/study/NCT01856478) | LUX-Head&Neck 3: Afatinib (BIBW2992) Versus Methotrexate for the Treatment of Recurrent and/or Metastatic Head and Neck Squamous Cell Cancer After Pla… | Phase 3 | Completed | 340 | Pamela Youde Nethersole Eastern Hospital · Queen Mary Hospital · Prince of Wales Hospital | 2013-06-07 – 2024-10-02 |
| [NCT03286634](https://clinicaltrials.gov/study/NCT03286634) | ASIA Down Syndrome Acute Lymphoblastic Leukemia 2016 | Phase 2 | Active Not Recruiting | 60 | Prince of Wales Hospital | 2017-04-18 – 2033-03-31 |
| [NCT02303821](https://clinicaltrials.gov/study/NCT02303821) | Study of Carfilzomib in Combination With Induction Chemotherapy in Children With Relapsed or Refractory Acute Lymphoblastic Leukemia | Phase 1 | Completed | 141 | Hong Kong Childrens Hospital | 2015-02-16 – 2024-06-28 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 9 項，表中列出 9 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-methotrexate-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-29818 | METHOTREXAT-EBEWE CONC FOR IV INF 5000MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-67078 | METHOTREXATE TABLETS 2.5MG | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |
| HK-16293 | METHOTREXATE INJ 50MG/2ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-36225 | METHOTREXAT TAB 2.5MG (EBEWE) | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-27062 | EMTHEXATE TAB 2.5MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |

上表列出其中 5 張（共 9 張）。

<!-- licenses:end -->

含本藥成分的許可證皆為單一成分（張數見本頁快速總覽與「香港上市資訊」的許可證表），上表僅列出 5 張。

<!-- review:begin hk-lic-20261117-methotrexate-1 -->

> **查核更正（2026-11-24）**：原文為「共 8 張有效單一成分許可證」。已更正：衞生署藥物辦公室註冊藥劑製品名單（2026-11-13 版）另有 HK-69160 屬於本藥的現行註冊（2026-03 版名單之後新增），原本沒有收進本頁資料（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261117-methotrexate-1 -->

<!-- review:begin hk-lf-20261225-methotrexate-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Methotrexate 在資料中有 9 項註冊，其中 9 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | methotrexate | 6 |
| 有效成分組合（註冊名單原文） | methotrexate (as sodium) | 3 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 3 |
| 註冊證持有商 | HEALTHCARE PHARMASCIENCE LIMITED | 2 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 1 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 1 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 1 |
| 註冊證持有商 | 其餘 1 項 | 1 |
| 製劑類別 | 單一成分 | 9 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 9 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-methotrexate-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（抗代謝／抗葉酸類） |
| 骨髓抑制風險 | 知識圖譜記錄白血球減少、血小板減少、貧血為禁忌相關疾病，提示有骨髓抑制風險 |
| 監測項目 | 全血球計數、肝腎功能；詳細項目請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

## 安全性考量

- **知識圖譜記錄的禁忌相關疾病**（非仿單內容）：肝衰竭、肝病、腎病、膽囊疾病、血小板減少、白血球減少、貧血（含巨球性貧血）、消化性潰瘍、潰瘍性結腸炎、發炎性腸病、口腔炎、間質性肺病、肺纖維化、物質濫用／依賴、免疫系統疾病、膿尿輸尿管。
- **藥物交互作用**：共查得 100 筆，主要為 Major 等級者包括 rabeprazole、amoxicillin、acetylsalicylic acid（阿斯匹靈）；另有多項 Moderate 等級，例如 doxycycline、tetracycline、clarithromycin、類固醇（hydrocortisone、dexamethasone 等）、mesalazine、amphotericin B。
- 文獻中亦出現 methotrexate 相關淋巴增生性疾病、肺毒性及高劑量後腎毒性的訊號。

香港仿單的警語與禁忌資料尚未取得，安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 排名第一的肺母細胞瘤沒有任何臨床試驗或文獻，僅為模型預測（L5）。
- 證據較多的橫紋肌肉瘤與何杰金氏淋巴瘤只有小型、年代久遠的研究，且現行標準治療已有其他方案，尚不足以支持推進。

**若要推進需要：**
- 取得香港仿單的警語、禁忌與核准適應症文字。
- 補充 DrugBank 的作用機轉資料。
- 針對肺母細胞瘤與原發性肺淋巴瘤做專題文獻回顧。
- 若選擇橫紋肌肉瘤或何杰金氏淋巴瘤，需評估 methotrexate 相對現行標準方案是否有附加價值，並規劃肝腎功能、血液學與肺毒性監測。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「共 8 張有效單一成分許可證」→「含本藥成分的許可證皆為單一成分（張數見本頁快速總覽與「香港上」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-11-24 | 「8 張許可證（皆為單一成分）」→「見上列「許可證數」（皆為單一成分）」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Jylamvo (methotrexate) prescribing information, SHORLA ONCOLOGY INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=96e931f5-51ae-4bdf-a441-bb0dd26d4c0e) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 9 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 9 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

