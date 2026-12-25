---
layout: default
title: Vancomycin
parent: 僅模型預測 (L5)
nav_order: 925
evidence_level: L5
indication_count: 10
monitor_inn: "VANCOMYCIN"
predicted_indications: ["diffuse scleroderma", "paratyphoid fever", "salmonellosis", "congenital analbuminemia", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "typhoid fever", "blood group incompatibility", "streptococcal pneumonia", "premalignant hematological system disease"]
last_modified_at: 2026-11-24
description: "Vancomycin：預測新適應症為瀰漫性硬皮症 (Diffuse Scleroderma)（證據等級 L5）。原適應症：知識圖譜記錄的關聯：艱難梭菌結腸炎、葡萄球菌感染、心內膜炎等"
---

# Vancomycin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **10** 個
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

## Vancomycin：從艱難梭菌結腸炎與葡萄球菌感染到瀰漫性硬皮症
{: .text-alpha }

## 一句話總結

Vancomycin 是一種糖肽類抗生素，知識圖譜中記錄的用途包括艱難梭菌結腸炎、葡萄球菌感染、心內膜炎與葡萄球菌肺炎等。
TxGNN 模型預測它可能對**瀰漫性硬皮症 (Diffuse Scleroderma)** 有效，但目前**沒有臨床試驗**，僅有 1 篇不直接相關的病例報告，這個預測屬於模型推論，缺乏實質證據。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜記錄的關聯：艱難梭菌結腸炎、葡萄球菌感染、心內膜炎等（本地許可證未載明適應症文字） |
| 預測新適應症 | 瀰漫性硬皮症 (Diffuse Scleroderma) |
| TxGNN 預測分數 | 0.9992 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 6 張／共 7 張） |
| 許可證數 | 7 張（有效 6 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Vancomycin 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Vancomycin 為一種抗菌藥物。[…] vancomycin 的殺菌作用主要源自抑制細胞壁生物合成。此外，vancomycin 會改變細菌細胞膜的通透性及 RNA 合成。」英文原文："Vancomycin is an antibacterial drug. […] The bactericidal action of vancomycin results primarily from inhibition of cell-wall biosynthesis. In addition, vancomycin alters bacterial-cell-membrane permeability and RNA synthesis."（[DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560)，版本日期 2026-08-19；查閱日期 2026-11-19）。就已知的藥理學而言，Vancomycin 是糖肽類抗生素，透過抑制細菌細胞壁合成，對革蘭氏陽性菌發揮作用。

瀰漫性硬皮症是一種自體免疫性纖維化疾病，與細菌細胞壁合成沒有可辨識的機轉關聯。因此，這個高分預測來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。

唯一檢索到的文獻是一篇關於伴隨敗血症與嗜酸性白血球增多的瀰漫性剝脫性皮疹的病例報告，並非研究 Vancomycin 治療硬皮症，不構成直接支持。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [31541072](https://pubmed.ncbi.nlm.nih.gov/31541072/) | 2019 | 病例報告 | The American Journal of Case Reports | 一名 56 歲男性出現伴隨敗血症與嗜酸性白血球增多的瀰漫性剝脫性皮疹（紅皮症），並非硬皮症，與本預測無直接關聯 |

<!-- review:begin hk-lt-20261225-vancomycin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Vancomycin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00084266](https://clinicaltrials.gov/study/NCT00084266) | Nosocomial Pneumonia With Suspected Or Proven Methicillin-Resistant Staphylococcus Aureus (MRSA) | Phase 4 | Completed | 1225 | Pfizer Investigational Site | 2004-10 – 2010-03 |
| [NCT02926846](https://clinicaltrials.gov/study/NCT02926846) | IV Antibiotics With Lavage for Severe PD Peritonitis | Phase 4 | Completed | 46 | Alice Ho Miu Ling Nethersole Hospital | 2014-03 – 2018-01 |
| [NCT01499277](https://clinicaltrials.gov/study/NCT01499277) | Evaluation of Ceftaroline Fosamil Versus Vancomycin Plus Aztreonam in the Treatment of Patients With Skin Infections | Phase 3 | Completed | 802 | Research Site | 2012-05 – 2015-01 |
| [NCT03839914](https://clinicaltrials.gov/study/NCT03839914) | Evaluating the Efficacy and Safety of Intra-wound Vancomycin Powder in High Risk Patients | N/A | Active Not Recruiting | 76 | Queen Mary Hospital | 2020-08-01 – 2027-06-30 |
| [NCT02570477](https://clinicaltrials.gov/study/NCT02570477) | FMT for Moderate to Severe CDI: A Randomised Study With Concurrent Stool Microbiota Assessment | N/A | Unknown | 30 | Prince of Wales Hospital | 2015-01 – 2024-12 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 5 項，表中列出 5 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-vancomycin-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68968 | MYCOVAN POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION AND ORAL SOLUTION 500MG | 單一成分 | HANG LUNG TRADING (H.K.) CO | 有效 |
| HK-65454 | VONDEM POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 500MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-33907 | VANCOMYCIN HCL FOR INJ 500MG IV | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-68633 | VANCOMYCIN POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 500MG | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-64106 | VANCOMYCIN KABI POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 500MG | 單一成分 | FRESENIUS KABI HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 7 張）。

<!-- licenses:end -->

香港含本藥成分的許可證皆為單一成分製劑，上表列出部分（張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表）。

<!-- review:begin hk-lic-20261201s-vancomycin-1 -->

> **查核更正（2026-12-01）**：原文為「本藥共 7 張單一成分許可證，上表僅列出前 5 張。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-vancomycin-1 -->

<!-- review:begin hk-lf-20261225-vancomycin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Vancomycin 在資料中有 7 項註冊，其中 6 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | vancomycin (as hydrochloride) | 6 |
| 註冊證持有商 | HANG LUNG TRADING (H.K.) CO | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 1 |
| 註冊證持有商 | VIATRIS HEALTHCARE HONG KONG LIMITED | 1 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 1 |
| 註冊證持有商 | 其餘 1 項 | 1 |
| 製劑類別 | 單一成分 | 6 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 6 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-vancomycin-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單內容）：腎臟疾病、輸尿管膿腫、嗜中性白血球低下、顆粒球缺乏症、聽力障礙、聽覺系統疾病。
- **藥物交互作用**：共查得 100 筆，以下為部分範例。
  - 重大 (Major)：人類免疫球蛋白 G（靜脈注射）、人類肉毒桿菌神經毒素 A/B 免疫球蛋白、霍亂弧菌 CVD 103-HgR 活疫苗。
  - 中度 (Moderate)：Amphotericin B、Amikacin、Capreomycin、Carboplatin、Bacitracin、Ketorolac、Ibuprofen、Diclofenac、Celecoxib、Metformin、Cholestyramine 等；其中多為腎毒性或耳毒性疊加的組合。

其他警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測缺乏機轉依據，Vancomycin 為抗菌藥物，而硬皮症為自體免疫纖維化疾病；分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，而非生物學證據。
- 無臨床試驗，僅有一篇不相關病例報告，證據等級為 L5。

**若要推進需要：**
- 提出合理的生物學假說（例如抗菌以外的免疫調節作用）並進行前臨床驗證。
- 補充作用機轉資料與仿單警語、適應症文字。
- 若要探索 Vancomycin 的新用途，可優先評估機轉上較合理的革蘭氏陽性菌感染相關適應症（例如肺炎鏈球菌肺炎，但目前證據仍屬間接，且需注意既有臨床用法與耐受株問題），而非硬皮症。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560) |
| 2026-12-01 | 「共 7 張單一成分，列前 5 張」→「皆為單一成分，列部分」＋指向表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 6 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 5 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

