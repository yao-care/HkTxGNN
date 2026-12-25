---
layout: default
title: Prednisone
parent: 高證據等級 (L1-L2)
nav_order: 728
evidence_level: L2
indication_count: 9
monitor_inn: "PREDNISONE"
predicted_indications: ["alopecia areata", "alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "prolapse of lacrimal gland"]
last_modified_at: 2026-11-24
description: "Prednisone：預測新適應症為圓形禿 (Alopecia Areata)（證據等級 L2）。原適應症：香港許可證未載明核准適應症"
---

# Prednisone
{: .fs-9 }

證據等級: **L2** | 預測適應症: **9** 個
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

## Prednisone：從自體免疫疾病與腎上腺功能不全到圓形禿（斑禿）
{: .text-alpha }

## 一句話總結

Prednisone 是一種全身性糖皮質激素，在知識圖譜中記錄的相關用途包括自體免疫疾病、急性淋巴性白血病、腎上腺皮質功能不全、克隆氏症等。
TxGNN 模型預測它可能對**圓形禿 (Alopecia Areata)** 有效，
目前有 **1 篇與本藥直接相關的隨機對照試驗（prednisone 低劑量併用 methotrexate）**、數篇早期臨床研究與病例系列支持這個方向，但沒有已登記的臨床試驗。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未載明核准適應症；知識圖譜中記錄的相關用途包括自體免疫疾病、急性淋巴性白血病、腎上腺皮質功能不全、克隆氏症 |
| 預測新適應症 | 圓形禿 (Alopecia Areata) |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L2 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Prednisone 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「天然存在的皮質類固醇（hydrocortisone 及 cortisone）亦具有滯鹽特性，用於腎上腺皮質功能不全狀態的替代治療。其合成類似物（例如 prednisone）主要因其強效抗發炎作用而用於多種器官系統的疾病。」英文原文："Naturally occurring corticosteroids (hydrocortisone and cortisone), which also have salt-retaining properties, are used as replacement therapy in adrenocortical deficiency states. Their synthetic analogs, such as prednisone, are primarily used for their potent anti-inflammatory effects in disorders of many organ systems."（[DailyMed: Prednisone Delayed Release (prednisone) prescribing information, Dr. Reddys Laboratories Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=01bdc479-1f1f-af94-837c-12e7e861321a)，版本日期 2026-09-23；查閱日期 2026-11-19）。Prednisone 屬於全身性糖皮質激素，具有抑制免疫與抗發炎的作用。

圓形禿是 T 細胞媒介的自體免疫疾病，毛囊的免疫豁免狀態遭到破壞。Prednisone 能抑制 T 細胞活化與促發炎細胞激素的訊號，因此在機轉上與降低毛囊周圍發炎相符。而此預測分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，並非生物學證據。

不過，全身性類固醇停藥後容易復發，長期使用也有累積毒性。臨床上較可行的策略是脈衝或低劑量療法，並搭配節省類固醇的藥物（如 methotrexate、JAK 抑制劑）。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [36884234](https://pubmed.ncbi.nlm.nih.gov/36884234/) | 2023 | RCT | JAMA Dermatology | 兩階段雙盲試驗，比較 methotrexate 單用與 methotrexate 併用低劑量 prednisone，用於全禿或普禿患者 |
| [1444500](https://pubmed.ncbi.nlm.nih.gov/1444500/) | 1992 | 對照試驗 | Archives of Dermatology | 32 位患者接受 6 週 prednisone 減量療程，後續隨機使用 2% 外用 minoxidil 或基質對照 |
| [1444509](https://pubmed.ncbi.nlm.nih.gov/1444509/) | 1992 | Review | Archives of Dermatology | 回顧圓形禿療法的療效、安全性與機轉，各研究設計差異大，難以直接比較 |
| [20804894](https://pubmed.ncbi.nlm.nih.gov/20804894/) | 2010 | 世代研究 | Ann Dermatol Venereol | 評估每月一次口服 prednisone 脈衝療法的療效與安全性 |
| [791152](https://pubmed.ncbi.nlm.nih.gov/791152/) | 1976 | 世代研究 | Archives of Dermatology | 18 位隔日服用 prednisone 的患者追蹤，初期有反應但長期效益不大，且副作用多 |
| [37467740](https://pubmed.ncbi.nlm.nih.gov/37467740/) | 2023 | 病例系列 | Clin Exp Dermatol | 8 例極嚴重圓形禿，baricitinib 併用低劑量類固醇後明顯改善 |
| [41958306](https://pubmed.ncbi.nlm.nih.gov/41958306/) | 2026 | 病例系列 | JEADV | baricitinib 併用低劑量 prednisone 治療極嚴重圓形禿的回溯性病例系列 |
| [8996277](https://pubmed.ncbi.nlm.nih.gov/8996277/) | 1997 | 臨床研究 | J Am Acad Dermatol | 全身性 cyclosporine 併用低劑量 prednisone 治療慢性嚴重圓形禿 |

<!-- review:begin hk-lt-20261225-prednisone-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Prednisone 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01193244](https://clinicaltrials.gov/study/NCT01193244) | Study Comparing Orteronel Plus Prednisone in Participants With Chemotherapy-Naive Metastatic Castration-Resistant Prostate Cancer | Phase 3 | Completed | 1560 | Kowloon · Shatin | 2010-10-01 – 2016-04-07 |
| [NCT06925737](https://clinicaltrials.gov/study/NCT06925737) | A Clinical Study of Ifinatamab Deruxtecan (I-DXd) in People With Metastatic Prostate Cancer (MK-2400-001) | Phase 3 | Recruiting | 1440 | Queen Mary Hospital ( Site 0415) · Tuen Mun Hospital ( Site 0416) | 2025-05-13 – 2031-01-06 |
| [NCT01287741](https://clinicaltrials.gov/study/NCT01287741) | A Study of Obinutuzumab in Combination With CHOP Chemotherapy Versus Rituximab With CHOP in Participants With CD20-Positive Diffuse Large B-Cell Lymph… | Phase 3 | Terminated | 1418 | Pamela Youde Nethersole Eastern Hospital; Department of Medicine · Queen Mary Hospital; Dept of Medicine | 2011-07-26 – 2018-01-31 |
| [NCT06136650](https://clinicaltrials.gov/study/NCT06136650) | A Study of Opevesostat (MK-5684) Versus Alternative Next-generation Hormonal Agent (NHA) in Metastatic Castration-resistant Prostate Cancer (mCRPC) Po… | Phase 3 | Recruiting | 1314 | Hong Kong Integrated Oncology Centre ( Site 0603) · Queen Mary Hospital ( Site 0602) | 2023-12-18 – 2030-12-02 |
| [NCT06136624](https://clinicaltrials.gov/study/NCT06136624) | Study of Opevesostat (MK-5684) Versus Alternative NHA in mCRPC (MK-5684-003) | Phase 3 | Recruiting | 1310 | Queen Mary Hospital ( Site 0727) · Prince of Wales Hospital ( Site 0730) | 2023-12-31 – 2030-03-29 |
| [NCT00519285](https://clinicaltrials.gov/study/NCT00519285) | Aflibercept in Combination With Docetaxel in Metastatic Androgen Independent Prostate Cancer | Phase 3 | Completed | 1224 | Sanofi-Aventis Administrative Office | 2007-08 – 2012-04 |
| [NCT06717347](https://clinicaltrials.gov/study/NCT06717347) | A Study to Evaluate Zilovertamab Vedotin (MK-2140) Combination With Rituximab Plus Cyclophosphamide, Doxorubicin, and Prednisone (R-CHP) Versus Rituxi… | Phase 3 | Recruiting | 1046 | Princess Margaret Hospital ( Site 3202) · Queen Mary Hospital ( Site 3201) | 2025-01-27 – 2032-03-29 |
| [NCT04100018](https://clinicaltrials.gov/study/NCT04100018) | A Study of Nivolumab or Placebo in Combination With Docetaxel in Men With Advanced Castration-resistant Prostate Cancer | Phase 3 | Completed | 1030 | Local Institution - 0145 · Local Institution - 0045 · Local Institution - 0146 | 2020-02-06 – 2024-06-25 |
| [NCT01724021](https://clinicaltrials.gov/study/NCT01724021) | A Study of Participant Preference With Subcutaneous Versus Intravenous MabThera/Rituxan in Participants With CD20+ Diffuse Large B-Cell Lymphoma or CD… | Phase 3 | Completed | 743 | Hong Kong | 2012-12 – 2015-01 |
| [NCT01714817](https://clinicaltrials.gov/study/NCT01714817) | Efficacy and Safety Study of Abatacept to Treat Lupus Nephritis | Phase 3 | Terminated | 695 | Local Institution | 2013-01-22 – 2018-05-30 |
| [NCT02626455](https://clinicaltrials.gov/study/NCT02626455) | Study of Copanlisib in Combination With Standard Immunochemotherapy in Relapsed Indolent Non-Hodgkin's Lymphoma (iNHL) | Phase 3 | Terminated | 551 | Prince of Wales Hospital | 2016-01-06 – 2023-11-10 |
| [NCT00430677](https://clinicaltrials.gov/study/NCT00430677) | Efficacy and Safety Study of Abatacept to Treat Lupus Nephritis | Phase 2/3 | Terminated | 423 | Local Institution | 2007-06 – 2011-08 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 20 項，表中列出 12 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-prednisone-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-36262 | APO-PREDNISONE TAB 5MG | 單一成分 | HIND WING CO LTD | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-prednisone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Prednisone 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | prednisone | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-prednisone-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單內容）：高血壓、癲癇、高血糖、充血性心衰竭、麻疹、單純疱疹病毒角膜炎、尿素循環障礙（如 CPS I 缺乏症、瓜胺酸血症、高精胺酸血症），以及腦下垂體功能低下與相關生長激素缺乏症等。
- **藥物交互作用**：資料庫共記錄 100 筆，列出的項目中屬重大（Major）者為 adalimumab；多數為中度（Moderate），例如 zidovudine、isotretinoin、acarbose、ibuprofen、ketorolac、nifedipine、ethinylestradiol 等；formoterol、salbutamol 為輕度。
- **臨床文獻提及的風險**：早期研究指出長期使用後出現痤瘡、肥胖、水晶體混濁、輕度高血壓等類固醇相關副作用，且停藥後易復發。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 有 1 篇隨機對照試驗直接涉及 prednisone 用於嚴重圓形禿（但為併用 methotrexate 的設計），另有多項早期研究支持短期療效，但長期效益有限且副作用明確。
- 香港許可證未載明適應症，圓形禿屬於標籤外使用，需有防護措施。

**若要推進需要：**
- 取得原廠仿單的警語、禁忌與核准適應症資料，並補齊作用機轉資料
- 訂定脈衝或低劑量方案，並設計復發與類固醇累積毒性（血壓、血糖、骨密度、眼壓與感染）的監測計畫
- 評估與 methotrexate 或 JAK 抑制劑併用的策略，並檢視與該類藥物的交互作用
- 以圓形禿為對象的前瞻性對照試驗，以確認單用 prednisone 的療效

---

### 其他預測項目（供參考）

| 預測疾病 | TxGNN 分數 | 證據等級 | 建議 |
|---------|-----------|---------|------|
| 黏蛋白性禿髮 (Alopecia Mucinosa) | 0.9999 | L5 | Hold（僅有個案報告，療效不一致） |
| 休止期落髮 (Telogen Effluvium) | 0.9999 | L5 | Hold |
| 禿髮性毛囊炎 (Folliculitis Decalvans) | 0.9999 | L5 | Hold |

其餘預測（如禿髮抗體缺乏、遺傳性稀毛症等罕見疾病）僅有模型分數或間接文獻，無直接證據支持，建議暫緩。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Prednisone Delayed Release (prednisone) prescribing information, Dr. Reddys Laboratories Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=01bdc479-1f1f-af94-837c-12e7e861321a) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 12 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

