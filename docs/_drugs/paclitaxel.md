---
layout: default
title: Paclitaxel
parent: 僅模型預測 (L5)
nav_order: 656
evidence_level: L5
indication_count: 2
monitor_inn: "PACLITAXEL"
predicted_indications: ["parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
last_modified_at: 2026-12-15
description: "Paclitaxel：預測新適應症為副腦膜胚胎型橫紋肌肉瘤 (parameningeal embryonal rhabdomyosarcoma)（證據等級 L5）。香港藥劑製品註冊：22 張（有效 21 張）"
---

# Paclitaxel
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Paclitaxel: 副腦膜胚胎型橫紋肌肉瘤 (parameningeal embryonal rhabdomyosarcoma)
{: .text-alpha }

## 一句話總結

Paclitaxel（紫杉醇）在知識圖譜中記錄的已知用途包括卵巢癌及其多種亞型，另有高血壓、開角型青光眼等紀錄。
TxGNN 模型預測它可能對**副腦膜胚胎型橫紋肌肉瘤 (Parameningeal Embryonal Rhabdomyosarcoma)** 有效。
目前本報告彙整的資料中**沒有任何臨床試驗或文獻**直接支持這個方向，證據僅來自模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 副腦膜胚胎型橫紋肌肉瘤 (parameningeal embryonal rhabdomyosarcoma) |
| TxGNN 預測分數 | 0.9973 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 21 張／共 22 張） |
| 許可證數 | 22 張（有效 21 張） |
| 建議決策 | Hold |

另一個排名第 2 的預測是「陰道葡萄狀型胚胎型橫紋肌肉瘤」（分數 0.9973），同樣沒有任何臨床試驗或文獻支持，證據等級亦為 L5，建議決策為 Hold。

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Paclitaxel 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Paclitaxel 蛋白結合微粒注射用懸浮劑（白蛋白結合型）是一種微管抑制劑，可促進微管蛋白二聚體組裝成微管，並透過防止解聚合作用而使微管穩定。此穩定作用導致微管網絡正常的動態重組受到抑制，而此動態重組對細胞的重要間期及有絲分裂功能不可或缺。」英文原文："Paclitaxel protein-bound particles for injectable suspension (albumin-bound) is a microtubule inhibitor that promotes the assembly of microtubules from tubulin dimers and stabilizes microtubules by preventing depolymerization. This stability results in the inhibition of the normal dynamic reorganization of the microtubule network that is essential for vital interphase and mitotic cellular functions."（[DailyMed: Paclitaxel Protein-Bound Particles For Injectable Suspension (Albumin-Bound) (paclitaxel) prescribing information, NorthStar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e9d5093-fbfc-470a-8520-811c46a8870c)，版本日期 2025-09-17；查閱日期 2026-11-19）。根據一般藥理知識（非本報告所彙整資料所證實），paclitaxel 是微管穩定型的紫杉烷類藥物，會使細胞停滯於 G2/M 期並誘發細胞凋亡，對快速增殖的腫瘤細胞具有作用。

橫紋肌肉瘤是增殖活躍的兒童軟組織肉瘤，從機轉上看，微管穩定劑有可能影響這類腫瘤。不過，這只是依一般藥理所做的推論，並非來自本報告資料的證據。

此外，兩個預測的分數非常接近（約 0.9973），顯示模型可能是在「橫紋肌肉瘤」這個疾病類別層級做預測，而非針對副腦膜亞型的特異生物學。在沒有試驗或文獻佐證前，這個關聯仍屬假說。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

<!-- review:begin hk-lt-20261225-paclitaxel-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Paclitaxel 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | Queen Mary Hospital; Dept. of Clinical Oncology · Queen Mary Hospital; Surgery | 2011-11-08 – 2024-11-28 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | Hong Kong United Oncology Centre ( Site 1304) · Queen Mary Hospital ( Site 1300) · Prince of Wales Hospital ( Site 1301)，另有 1 間 | 2025-06-30 – 2034-12-29 |
| [NCT03498716](https://clinicaltrials.gov/study/NCT03498716) | A Study Comparing Atezolizumab (Anti PD-L1 Antibody) In Combination With Adjuvant Anthracycline/Taxane-Based Chemotherapy Versus Chemotherapy Alone In… | Phase 3 | Terminated | 2199 | Queen Mary Hospital · Pamela Youde Nethersole Eastern Hospital; Clinical Oncology · Queen Elizabeth Hospital Department of Clinical Oncology | 2018-08-02 – 2023-08-14 |
| [NCT06112379](https://clinicaltrials.gov/study/NCT06112379) | A Phase III Randomised Study to Evaluate Dato-DXd and Durvalumab for Neoadjuvant/Adjuvant Treatment of Triple-Negative or Hormone Receptor-low/HER2-ne… | Phase 3 | Active Not Recruiting | 1902 | Research Site | 2023-11-14 – 2032-09-23 |
| [NCT01966471](https://clinicaltrials.gov/study/NCT01966471) | A Study of Trastuzumab Emtansine (Kadcyla) Plus Pertuzumab (Perjeta) Following Anthracyclines in Comparison With Trastuzumab (Herceptin) Plus Pertuzum… | Phase 3 | Completed | 1846 | Princess Margaret Hospital; Oncology · Tuen Mun Hospital; Clinical Oncology · Queen Mary Hospital; Dept of Surgery | 2014-01-31 – 2021-06-04 |
| [NCT01572038](https://clinicaltrials.gov/study/NCT01572038) | A Study of Pertuzumab in Combination With Trastuzumab (Herceptin) and a Taxane in First-Line Treatment in Participants With Human Epidermal Growth Fac… | Phase 3 | Completed | 1436 | Queen Elizabeth Hospital; Clinical Oncology | 2012-06-01 – 2019-09-20 |
| [NCT00322452](https://clinicaltrials.gov/study/NCT00322452) | First Line IRESSA™ Versus Carboplatin/Paclitaxel in Asia | Phase 3 | Completed | 1329 | Research Site | 2006-03 – 2010-06 |
| [NCT06312176](https://clinicaltrials.gov/study/NCT06312176) | A Study of Sacituzumab Tirumotecan (MK-2870) as a Single Agent and in Combination With Pembrolizumab (MK-3475) Versus Treatment of Physician's Choice… | Phase 3 | Active Not Recruiting | 1320 | Queen Mary Hospital ( Site 2040) · Prince of Wales Hospital ( Site 2041) | 2024-04-14 – 2032-06-11 |
| [NCT01285609](https://clinicaltrials.gov/study/NCT01285609) | Phase 3 Trial in Squamous Non Small Cell Lung Cancer Subjects Comparing Ipilimumab Versus Placebo in Addition to Paclitaxel and Carboplatin | Phase 3 | Completed | 1289 | Local Institution | 2011-01-16 – 2017-08-22 |
| [NCT00662597](https://clinicaltrials.gov/study/NCT00662597) | ASA404 or Placebo in Combination With Paclitaxel and Carboplatin as First-Line Treatment for Stage IIIb/IV Non-Small Cell Lung Cancer | Phase 3 | Terminated | 1285 | Novartis Investigative Site | 2008-04 – 2010-05 |
| [NCT01239732](https://clinicaltrials.gov/study/NCT01239732) | A Study of the Addition of Avastin (Bevacizumab) to Carboplatin and Paclitaxel Therapy in Patients With Ovarian Cancer | Phase 3 | Completed | 1021 | Hong Kong | 2010-12 – 2015-03 |
| [NCT05502237](https://clinicaltrials.gov/study/NCT05502237) | Zimberelimab and Domvanalimab in Combination With Chemotherapy Versus Pembrolizumab With Chemotherapy in Patients With Untreated Metastatic Non-Small… | Phase 3 | Active Not Recruiting | 1021 | Queen Elizabeth Hospital · Queen Mary Hospital · Prince of Wales Hospital | 2022-10-12 – 2029-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 73 項，表中列出 12 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-paclitaxel-1 -->

## 香港上市資訊

各許可證的核准適應症文字與劑型在資料中皆為空白。

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68100 | PACLITAXEL ADVAGEN CONCENTRATE FOR SOLUTION FOR INFUSION 300MG/50ML | 單一成分 | ADVAGEN (H.K.) LIMITED | 有效 |
| HK-68817 | PAZENIR POWDER FOR DISPERSION FOR INFUSION 100MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-60886 | PACLITAXEL CONCENTRATE FOR SOLUTION FOR INFUSION 100MG/16.7ML | 單一成分 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-62459 | ABRAXANE POWDER FOR INJECTABLE SUSPENSION 100MG | 單一成分 | BRISTOL-MYERS SQUIBB PHARMA (HK) LTD | 有效 |
| HK-37867 | TAXOL INJ 6MG/ML | 單一成分 | DKSH HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 22 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-paclitaxel-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Paclitaxel 在資料中有 22 項註冊，其中 21 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | paclitaxel | 21 |
| 註冊證持有商 | ADVAGEN (H.K.) LIMITED | 3 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 3 |
| 註冊證持有商 | VIATRIS HEALTHCARE HONG KONG LIMITED | 3 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 2 |
| 註冊證持有商 | CHEMILL PHARMA LIMITED | 2 |
| 註冊證持有商 | 其餘 6 項 | 8 |
| 製劑類別 | 單一成分 | 21 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 21 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-paclitaxel-1 -->

## 細胞毒性

Paclitaxel 屬於抗腫瘤藥物。

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（紫杉烷類、微管穩定劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項（知識圖譜另記錄與嗜中性白血球低下、血小板低下、貧血相關的禁忌關聯） |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 一般應監測血球計數（CBC）、肝腎功能；詳細項目請參考原廠仿單 |
| 處置防護 | 請依細胞毒性藥物處置規範操作，詳細要求請參考原廠仿單 |

---

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（來自知識圖譜，並非仿單內容）：焦慮症、神經症、心境惡劣障礙、腎臟疾病、肝臟疾病、膽囊疾病、血小板低下、嗜中性白血球低下、顆粒球缺乏症、貧血、氣喘、乾癬、糖尿病、糖尿病酮酸中毒、低血壓、周邊神經病變、心肌梗塞、冠狀動脈血栓、血紅素病變、高膽紅素血症（含 Gilbert 症候群）、心臟驟停等。
- **藥物交互作用**：資料庫共查得 100 筆，以下為部分摘錄。
  - 中度：Aprepitant、Cimetidine、Clarithromycin、Clotrimazole、Dexamethasone、Eliglustat、Metronidazole、Miconazole、Rolapitant、Rosuvastatin、Simvastatin、Tinidazole、Troglitazone
  - 輕度：Ascorbic acid、Levofloxacin
  - 等級未知：Glimepiride、Doxycycline、Morphine、Metformin、Omeprazole

香港仿單的警語與禁忌尚未取得，詳細安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 雖然 TxGNN 分數很高（0.9973），但沒有任何臨床試驗或文獻直接研究此疾病，證據等級為 L5，僅屬模型預測。
- 香港仿單的警語與禁忌尚未取得，安全性評估無法進入下一階段。

**若要推進需要：**
- 檢索 ClinicalTrials.gov 與 PubMed，確認 paclitaxel 用於橫紋肌肉瘤（特別是副腦膜亞型）是否已有試驗或研究
- 取得香港衛生署核准的仿單（警語、禁忌症、核准適應症）
- 補充 paclitaxel 的作用機轉資料（如 DrugBank）
- 評估兒童族群的劑量與安全性，並與現行橫紋肌肉瘤標準化療方案比較

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Paclitaxel Protein-Bound Particles For Injectable Suspension (Albumin-Bound) (paclitaxel) prescribing information, NorthStar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e9d5093-fbfc-470a-8520-811c46a8870c) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 21 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 12 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

