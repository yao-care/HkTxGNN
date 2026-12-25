---
layout: default
title: Enzalutamide
parent: 僅模型預測 (L5)
nav_order: 325
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "ENZALUTAMIDE"
predicted_indications: ["prostate leiomyoma", "Brenner tumor", "fibroma of prostate", "benign reproductive system neoplasm", "benign prostate phyllodes tumor"]
description: "Enzalutamide：預測新適應症為Prostate leiomyoma（證據等級 L5）。香港藥劑製品註冊：4 張（有效 4 張）"
---

# Enzalutamide
{: .fs-9 }

證據等級: **L5** | 預測適應症: **5** 個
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

## Enzalutamide: Prostate leiomyoma
{: .text-alpha }

## 一句話總結

Enzalutamide 是雄性素受體（AR）抑制劑，原本用於治療攝護腺癌。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Prostate leiomyoma |
| TxGNN 預測分數 | 0.9957 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

Enzalutamide 是 AR 抑制劑，作用包括阻斷雄性素與受體結合、抑制受體進入細胞核，以及阻止受體與 DNA 結合。根據美國 FDA 核准的 Enzalutamide 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Enzalutamide 是一種雄激素受體抑制劑，作用於雄激素受體訊息傳遞路徑中的不同步驟。Enzalutamide 已被證實可競爭性抑制雄激素與雄激素受體的結合；並因此抑制雄激素受體的核轉位及其與 DNA 的交互作用。」英文原文："Enzalutamide is an androgen receptor inhibitor that acts on different steps in the androgen receptor signaling pathway. Enzalutamide has been shown to competitively inhibit androgen binding to androgen receptors; and consequently, inhibits nuclear translocation of androgen receptors and their interaction with DNA."（[DailyMed: Xtandi (enzalutamide) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b129fdc9-1d8e-425c-a5a9-8a2ed36dfbdf)，版本日期 2026-07-28；查閱日期 2026-11-19）。

「攝護腺癌／腦癌易感性」是遺傳性癌症易感性的分類，描述的是體質傾向，不是可直接用藥治療的疾病狀態。因此，模型的高分更像是反映疾病分類上的接近，不代表有新的療效訊號。

目前沒有試驗或文獻檢驗 enzalutamide 在這個分類上的作用，預測在臨床上暫時無法採取行動。

**補充說明：**其他預測的適應症也都缺乏直接證據。
- 「男性生殖器官癌症」雖有較多試驗與文獻，但內容主要是攝護腺癌，也就是原有適應症，不算新的再利用機會。
- 攝護腺平滑肌瘤、攝護腺纖維瘤、良性攝護腺葉狀腫瘤等罕見良性腫瘤，目前只有 AR 訊號傳導的理論推測，沒有試驗或文獻。
- Brenner 瘤沒有明確的雄性素受體依賴性，預測可能只是反映疾病分類上的接近。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

<!-- review:begin hk-lt-20261225-enzalutamide-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Enzalutamide 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02003924](https://clinicaltrials.gov/study/NCT02003924) | Safety and Efficacy Study of Enzalutamide in Patients With Nonmetastatic Castration-Resistant Prostate Cancer | Phase 3 | Completed | 1401 | Queen Mary Hospital · Tuen Mun Hospital · UNIMED Medical Institute Limited，另有 1 間 | 2013-10-31 – 2025-11-28 |
| [NCT07711002](https://clinicaltrials.gov/study/NCT07711002) | Saruparib in Combination With Physician's Choice of ARPI in Patients With mHSPC Previously Treated With Docetaxel or 177Lu-PSMA Therapy Without Diseas… | Phase 3 | Recruiting | 1330 | Research Site | 2026-09-15 – 2033-05-27 |
| [NCT06136650](https://clinicaltrials.gov/study/NCT06136650) | A Study of Opevesostat (MK-5684) Versus Alternative Next-generation Hormonal Agent (NHA) in Metastatic Castration-resistant Prostate Cancer (mCRPC) Po… | Phase 3 | Recruiting | 1314 | Hong Kong Integrated Oncology Centre ( Site 0603) · Queen Mary Hospital ( Site 0602) | 2023-12-18 – 2030-12-02 |
| [NCT06136624](https://clinicaltrials.gov/study/NCT06136624) | Study of Opevesostat (MK-5684) Versus Alternative NHA in mCRPC (MK-5684-003) | Phase 3 | Recruiting | 1310 | Queen Mary Hospital ( Site 0727) · Prince of Wales Hospital ( Site 0730) | 2023-12-31 – 2030-03-29 |
| [NCT03768063](https://clinicaltrials.gov/study/NCT03768063) | A Study in Patients Previously Enrolled in a Genentech and/or F. Hoffmann-La Roche Ltd Sponsored Atezolizumab Study | Phase 3 | Active Not Recruiting | 1000 | Queen Mary Hospital | 2019-02-28 – 2028-07-05 |
| [NCT06691984](https://clinicaltrials.gov/study/NCT06691984) | Phase 3 Study of Xaluritamig vs Cabazitaxel or Second Androgen Receptor-Directed Therapy in Participants With Progressive Metastatic Castration-Resist… | Phase 3 | Active Not Recruiting | 707 | Queen Mary Hospital, The University of Hong Kong | 2024-12-09 – 2029-07-30 |
| [NCT02294461](https://clinicaltrials.gov/study/NCT02294461) | An Asian Study to Evaluate Efficacy and Safety of Oral Enzalutamide in Progressive Metastatic Prostate Cancer Participants | Phase 3 | Completed | 395 | HK00402 | 2014-04-23 – 2024-07-17 |
| [NCT04409288](https://clinicaltrials.gov/study/NCT04409288) | Patient Preference of Apalutamide Versus Enzalutamide in Patients With Recurrent or Metastatic Hormone-Sensitive Prostate Cancer | Phase 3 | Terminated | 74 | Prince of Wales Hospital | 2020-07-20 – 2023-10-16 |
| [NCT03899155](https://clinicaltrials.gov/study/NCT03899155) | Pan Tumor Rollover Study | Phase 2 | Recruiting | 1500 | Queen Mary Hospital | 2019-08-09 – 2029-08-25 |
| [NCT02960022](https://clinicaltrials.gov/study/NCT02960022) | A Study for Subjects With Prostate Cancer Who Previously Participated in an Enzalutamide Clinical Study | Phase 2 | Active Not Recruiting | 900 | Site HK85202 | 2016-12-22 – 2029-07-31 |
| [NCT02528643](https://clinicaltrials.gov/study/NCT02528643) | A Study to Assess the Efficacy and Safety of Enzalutamide in Subjects With Advanced Hepatocellular Carcinoma | Phase 2 | Completed | 165 | Site HK85202 · Site HK85204 | 2015-11-09 – 2021-02-09 |
| [NCT02204072](https://clinicaltrials.gov/study/NCT02204072) | BI836845 Plus Enzalutamide in Castrate Resistant Prostate Cancer (CRPC) | Phase 1 | Completed | 120 | Prince of Wales Hospital · Queen Mary Hospital | 2014-11-11 – 2023-06-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 12 項，表中列出 12 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-enzalutamide-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-63493 | XTANDI CAPSULES 40MG | 單一成分 | ASTELLAS PHARMA HONG KONG COMPANY LIMITED | 有效 |
| HK-68829 | XTANDI FILM-COATED TABLETS 40MG | 單一成分 | ASTELLAS PHARMA HONG KONG COMPANY LIMITED | 有效 |
| HK-68830 | XTANDI FILM-COATED TABLETS 80MG | 單一成分 | ASTELLAS PHARMA HONG KONG COMPANY LIMITED | 有效 |
| HK-68934 | ENZACORD 40 CAPSULES 40MG | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-enzalutamide-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Enzalutamide 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | enzalutamide | 4 |
| 註冊證持有商 | ASTELLAS PHARMA HONG KONG COMPANY LIMITED | 3 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 1 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-enzalutamide-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶／荷爾蒙治療藥物（AR 抑制劑），非傳統細胞毒性化療 |

骨髓抑制風險、致吐性分級、監測項目與處置防護，請參考原廠仿單的警語與注意事項。

---

## 安全性考量

- **藥物交互作用**：已查得 100 筆交互作用紀錄，以下為其中部分。
  - **嚴重 (Major)**：Bupropion、Dolasetron、Eliglustat
  - **中度 (Moderate)**：Famotidine、Rabeprazole、Omeprazole、Hydrocortisone、Dexamethasone、Clarithromycin、Aprepitant、Loperamide、Saxagliptin、Empagliflozin 等

其餘警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 該適應症是遺傳易感性分類，不是可治療的疾病狀態，高分很可能來自與原適應症（攝護腺癌）的重疊。

**若要推進需要：**
- 釐清「攝護腺癌／腦癌易感性」在臨床上要治療的具體族群與目標，例如帶有特定基因變異的攝護腺癌患者。
- 針對該族群進行文獻與試驗檢索，確認是否有 enzalutamide 的直接研究。
- 補齊作用機轉與香港仿單的警語、禁忌症資料，再進行安全性評估。
- 若要評估真正的新適應症，建議改以有機轉依據的候選疾病重新篩選，例如 AR 依賴性的良性攝護腺間質腫瘤，並先做前臨床驗證。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Xtandi (enzalutamide) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b129fdc9-1d8e-425c-a5a9-8a2ed36dfbdf) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 12 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

