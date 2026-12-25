---
layout: default
title: Alpelisib
parent: 僅模型預測 (L5)
nav_order: 41
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Alpelisib：預測新適應症為肺動脈高壓 (Pulmonary Hypertension)（證據等級 L5）。原適應症：香港許可證資料未載明"
monitor_inn: "Alpelisib"
predicted_indications: ["pulmonary hypertension"]
---

# Alpelisib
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

## Alpelisib：從乳癌（原適應症資料未載明）到肺動脈高壓
{: .text-alpha }

## 一句話總結

Alpelisib 是 PI3Kα 選擇性抑制劑，在香港已取得上市許可。本次編入的資料未載明其核准適應症。
TxGNN 模型預測它可能對**肺動脈高壓 (Pulmonary Hypertension)** 有效，但目前沒有相關臨床試驗，只有 **1 篇文獻**（病例報告），且內容是藥物引起肺部不良反應，不是療效證據。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料未載明 |
| 預測新適應症 | 肺動脈高壓 (Pulmonary Hypertension) |
| TxGNN 預測分數 | 0.9903 |
| 證據等級 | L5（僅有 1 篇病例報告，且為安全性訊號） |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Alpelisib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Alpelisib為一種磷脂醯肌醇-3-激酶（PI3K）抑制劑，主要對PI3Kα具有抑制活性。編碼PI3K催化α次單元之基因（PIK3CA）的功能獲得性突變，會在體外及體內模型中導致PI3Kα及Akt訊息傳遞活化、細胞轉化及腫瘤生成。」英文原文："Alpelisib is an inhibitor of phosphatidylinositol-3-kinase (PI3K) with inhibitory activity predominantly against PI3Kα. Gain-of-function mutations in the gene encoding the catalytic α-subunit of PI3K (PIK3CA) lead to activation of PI3Kα and Akt-signaling, cellular transformation and the generation of tumors in in vitro and in vivo models."（[DailyMed: Piqray (alpelisib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b20b4e18-7a4b-4500-a08f-06c6dab0ee5b)，版本日期 2026-10-28；查閱日期 2026-11-19）。Alpelisib 為 PI3Kα 選擇性抑制劑，PI3K 訊號路徑與肺血管重塑在生物學上可能有關聯，所以模型給出高分。

不過，目前沒有證據顯示抑制 PI3Kα 能治療肺動脈高壓。唯一相關的文獻是 alpelisib 引起間質性肺病的病例報告，這是肺部毒性的警訊，反而提示需要謹慎。

TxGNN 分數很高，但排名為 15076，且此分數來自 TxGNN 模型（深度學習），可能反映模型在相關疾病之間學到的相似性，並非生物學證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [35730191](https://pubmed.ncbi.nlm.nih.gov/35730191/) | 2023 | 病例報告 | J Oncol Pharm Pract | 晚期乳癌患者使用 alpelisib 後發生間質性肺病，屬安全性訊號，並非療效證據 |

---

<!-- review:begin hk-lt-20261225-alpelisib-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Alpelisib 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02437318](https://clinicaltrials.gov/study/NCT02437318) | Study Assessing the Efficacy and Safety of Alpelisib Plus Fulvestrant in Men and Postmenopausal Women With Advanced Breast Cancer Which Progressed on… | Phase 3 | Completed | 572 | Novartis Investigative Site | 2015-07-23 – 2023-06-09 |
| [NCT01923168](https://clinicaltrials.gov/study/NCT01923168) | Study of Letrozole With or Without BYL719 or Buparlisib, for the Neoadjuvant Treatment of Postmenopausal Women | Phase 2 | Completed | 340 | Novartis Investigative Site | 2014-03-11 – 2017-07-08 |
| [NCT04589650](https://clinicaltrials.gov/study/NCT04589650) | Study Assessing the Efficacy, Safety and PK of Alpelisib (BYL719) in Pediatric and Adult Patients With PIK3CA-related Overgrowth Spectrum | Phase 2 | Active Not Recruiting | 236 | Novartis Investigative Site | 2021-04-19 – 2031-01-09 |
| [NCT01602315](https://clinicaltrials.gov/study/NCT01602315) | A Phase Ib/II Study of BYL719 and Cetuximab in Recurrent or Metastatic Head and Neck Squamous Cell Carcinoma | Phase 1/2 | Terminated | 179 | Novartis Investigative Site | 2012-11-12 – 2016-09-16 |
| [NCT02077933](https://clinicaltrials.gov/study/NCT02077933) | Study of Safety and Efficacy of Alpelisib With Everolimus or Alpelisib With Everolimus and Exemestane in Advanced Breast Cancer Patients, Renal Cell C… | Phase 1 | Completed | 79 | Novartis Investigative Site | 2014-05-14 – 2019-04-12 |
| [NCT02058381](https://clinicaltrials.gov/study/NCT02058381) | A Phase Ib Dose De-escalation Study With BYL719 in Premenopausal Patients With Locally Advanced or Metastatic Breast Cancer | Phase 1 | Completed | 40 | Novartis Investigative Site | 2014-05-06 – 2018-06-19 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 6 項，表中列出 6 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-alpelisib-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66925 | PIQRAY TABLETS 150MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-66926 | PIQRAY TABLETS 200MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-66927 | PIQRAY TABLETS 200MG+50MG | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |

<!-- licenses:end -->

上表所列許可證皆為單一成分製劑，持證商為 Novartis Pharmaceuticals (HK) Limited。

<!-- review:begin hk-lic-20261201s-alpelisib-1 -->

> **查核更正（2026-12-01）**：原文為「三張許可證皆為單一成分、有效狀態，持證商為 Novartis Pharmaceuticals (HK) Limited。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-alpelisib-1 -->

---

<!-- review:begin hk-lf-20261225-alpelisib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Alpelisib 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | alpelisib | 3 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 3 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-alpelisib-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（PI3Kα 抑制劑），用於 PIK3CA 突變的 HR+/HER2- 晚期乳癌 |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 血糖（高血糖為已知不良反應）；其餘請參考原廠仿單 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

---

## 安全性考量

- **肺部毒性**：文獻有 alpelisib 引起間質性肺病的病例報告，對肺部疾病族群尤須留意。
- **高血糖**：相關試驗（NCT04300790）顯示高血糖是常見不良反應，需使用 metformin 預防。
- **藥物交互作用**：已查得 100 筆交互作用，以下為部分中度（Moderate）交互作用：
  - 降血糖藥物：Acarbose、Albiglutide、Alogliptin、Metformin、Pioglitazone、Glimepiride、Glipizide、Canagliflozin、Dapagliflozin、Empagliflozin 等
  - 其他：Dexamethasone、Bupropion、Alosetron、Dronabinol、Fidaxomicin

仿單的警語與禁忌症資料尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 模型分數雖高，但沒有臨床試驗，唯一的文獻是肺部不良反應的病例報告，不支持療效。
- 肺部毒性的訊號使這個方向風險更高。

**若要推進需要：**
- 取得 alpelisib 完整作用機轉資料與香港仿單（警語、禁忌症、核准適應症）
- 前臨床研究，評估 PI3Kα 抑制在肺動脈高壓模型中的作用
- 釐清間質性肺病風險，以及高血糖對肺動脈高壓族群的影響

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Piqray (alpelisib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b20b4e18-7a4b-4500-a08f-06c6dab0ee5b) |
| 2026-12-01 | 「三張皆為單一成分、有效」→「上表所列皆為單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 6 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

