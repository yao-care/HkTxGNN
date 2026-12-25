---
layout: default
title: Entecavir
parent: 中證據等級 (L3-L4)
nav_order: 323
evidence_level: L4
indication_count: 9
last_modified_at: 2026-12-15
monitor_inn: "ENTECAVIR"
predicted_indications: ["chronic hepatitis C virus infection", "HIV infectious disease", "hepatitis C virus infection", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "hepatitis, viral, animal", "hepatitis E virus infection", "hepatitis A virus infection"]
description: "Entecavir：預測新適應症為慢性 C 型肝炎 (chronic hepatitis C virus infection)（證據等級 L4）。香港藥劑製品註冊：27 張（有效 23 張）"
---

# Entecavir
{: .fs-9 }

證據等級: **L4** | 預測適應症: **9** 個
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

## Entecavir: 慢性 C 型肝炎 (chronic hepatitis C virus infection)
{: .text-alpha }

## 一句話總結

Entecavir 是一種核苷類似物抗病毒藥，原本用於治療慢性 B 型肝炎病毒感染。
TxGNN 模型預測它可能對**慢性 C 型肝炎 (Chronic hepatitis C virus infection)** 有效，
但目前僅有 **2 個間接相關的臨床試驗**和 **20 篇文獻**，且這些資料談的都是 B 型肝炎成分，並非 C 型肝炎本身的療效，因此這個預測的實質證據很弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 慢性 C 型肝炎 (chronic hepatitis C virus infection) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L4（僅有間接的機轉與共感染研究，無 C 型肝炎本身的療效證據） |
| 香港上市 | 上市中（有效許可證 23 張／共 27 張） |
| 許可證數 | 27 張（有效 23 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Entecavir 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Entecavir 是一種對抗 B 型肝炎病毒的抗病毒藥物。[…] Entecavir 是一種具有抗 HBV 反轉錄酶（rt）活性的 deoxyguanosine 核苷類似物，可被有效率地磷酸化為具活性的三磷酸形式，其細胞內半衰期為 15 小時。Entecavir 三磷酸藉由與天然受質 deoxyguanosine 三磷酸競爭，在功能上抑制 HBV 反轉錄酶的全部三種活性：鹼基引發（base priming）、由前基因體傳訊 RNA 反轉錄負股，以及合成 HBV DNA 的正股。」英文原文："Entecavir is an antiviral drug against hepatitis B virus. […] Entecavir, a deoxyguanosine nucleoside analogue with activity against HBV reverse transcriptase (rt), is efficiently phosphorylated to the active triphosphate form, which has an intracellular half-life of 15 hours. By competing with the natural substrate deoxyguanosine triphosphate, entecavir triphosphate functionally inhibits all three activities of the HBV reverse transcriptase: base priming, reverse transcription of the negative strand from the pregenomic messenger RNA, and synthesis of the positive strand of HBV DNA."（[DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20)，版本日期 2019-11-06；查閱日期 2026-11-19）。依已知藥理，Entecavir 是鳥苷核苷類似物，在體內轉為活性三磷酸形式後，抑制 B 型肝炎病毒 (HBV) 聚合酶，也就是病毒的引發、反轉錄與 DNA 合成。

C 型肝炎病毒 (HCV) 是 RNA 病毒，靠 NS5B RNA 依賴性 RNA 聚合酶複製。Entecavir 並不作用於這個酶，**機轉上沒有合理的直接抗 HCV 作用**。TxGNN 的高分較可能反映的是 B 型與 C 型肝炎在疾病網絡上的相近，而不是藥物對 HCV 真的有效。

相關臨床研究都是 HBV/HCV 共感染的情境：HCV 由直接作用抗病毒藥 (DAA) 治療，Entecavir 的角色是預防 HBV 在 DAA 治療期間再活化。這是 B 型肝炎的管理，不是治療 C 型肝炎。而且 HCV 現在已可用 DAA 治癒，重新定位 Entecavir 並無臨床必要。

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT02555943](https://clinicaltrials.gov/study/NCT02555943) | Phase 2/3 | 完成 | 23 | HCV/HBV 共感染患者接受 DAA 期間，評估 HBV 再活化的發生率與相關因素；HCV 活性藥物是 DAA，非 Entecavir |
| [NCT04405011](https://clinicaltrials.gov/study/NCT04405011) | 無分期 | 未知 | 60 | 隨機三組試驗，比較在 DAA 治療時預防性使用核苷類似物（12 週 vs 24 週）能否預防 HBV 再活化；針對 HBV，非 HCV |

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [24773464](https://pubmed.ncbi.nlm.nih.gov/24773464/) | 2014 | Review | Expert Opin Pharmacother | HBV/HCV 共感染風險高，需有效治療 |
| [25027705](https://pubmed.ncbi.nlm.nih.gov/25027705/) | 2014 | Review | Minerva Gastroenterol Dietol | 回顧 B 型、C 型肝炎抗病毒藥（含 Entecavir）及其對腎功能的影響 |
| [35327336](https://pubmed.ncbi.nlm.nih.gov/35327336/) | 2022 | Review | Biomedicines | 慢性病毒性肝炎治療；B 型肝炎以核苷（酸）類似物長期抑制病毒 |
| [36146665](https://pubmed.ncbi.nlm.nih.gov/36146665/) | 2022 | Cohort | Viruses | 66 位抗 HCV 抗體陽性的慢性 B 型肝炎患者，觀察接受抗 HBV 治療後 HCV 再活化情形 |
| [34864158](https://pubmed.ncbi.nlm.nih.gov/34864158/) | 2022 | RCT（依標題判斷） | Clin Gastroenterol Hepatol | Entecavir 可預防 HCV/HBV 雙重感染者在 DAA 治療期間的 HBV 再活化 |
| [35108715](https://pubmed.ncbi.nlm.nih.gov/35108715/) | 2022 | 未分類 | Dig Dis | 探討接受 DAA 治療 C 型肝炎者的 HBV 再活化發生率與臨床過程 |
| [28230928](https://pubmed.ncbi.nlm.nih.gov/28230928/) | 2017 | 未分類 | J Gastroenterol Hepatol | 探討慢性 C 型肝炎合併 HBV 感染者使用 DAA 時的 HBV 再活化風險 |
| [24868325](https://pubmed.ncbi.nlm.nih.gov/24868325/) | 2014 | 未分類 | World J Hepatol | 肝、腎移植前後 B、C 型肝炎處置；Entecavir、Tenofovir 可預防移植後 HBV 復發 |
| [32173307](https://pubmed.ncbi.nlm.nih.gov/32173307/) | 2020 | 未分類 | Clin Res Hepatol Gastroenterol | 兒童 B 型與 C 型肝炎的現在與未來處置 |
| [21497740](https://pubmed.ncbi.nlm.nih.gov/21497740/) | 2011 | 未分類 | Best Pract Res Clin Gastroenterol | 慢性病毒性肝炎纖維化；HBV 病毒抑制可改善發炎與纖維化 |

---

<!-- review:begin hk-lt-20261225-entecavir-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Entecavir 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00614471](https://clinicaltrials.gov/study/NCT00614471) | A Study of PEGASYS (Peginterferon Alfa-2a (40KD)) Plus Entecavir in Treatment-Naive Patients With HBeAg-Positive Chronic Hepatitis B. | Phase 4 | Completed | 219 | Hong Kong | 2007-08 – 2009-10 |
| [NCT00410202](https://clinicaltrials.gov/study/NCT00410202) | Entecavir Plus Adefovir Combination Therapy Versus Entecavir Monotherapy vs Therapy With Adefovir Plus Lamivudine for Chronic Hepatitis B Infected Sub… | Phase 3 | Completed | 629 | Local Institution | 2008-03 – 2012-07 |
| [NCT00065507](https://clinicaltrials.gov/study/NCT00065507) | Comparison of Entecavir to Adefovir in Chronic Hepatitis B Virus (HBV) Patients With Hepatic Decompensation | Phase 3 | Completed | 195 | Local Institution | 2003-08 – 2013-05 |
| [NCT00096785](https://clinicaltrials.gov/study/NCT00096785) | Comparative Trial of Entecavir Versus Adefovir in the Treatment of Chronic Hepatitis B Infection | Phase 3 | Completed | 69 | Local Institution | 2004-12 – 2008-04 |
| [NCT01204762](https://clinicaltrials.gov/study/NCT01204762) | Dose Ranging Study of Pegylated Interferon Lambda in Patients With Hepatitis B and Positive for the Hepatitis B e Antigen | Phase 2 | Completed | 197 | Local Institution | 2010-11 – 2013-12 |
| [NCT01217632](https://clinicaltrials.gov/study/NCT01217632) | A Study of FG-3019 in Subjects With Liver Fibrosis Due to Chronic Hepatitis B Infection | Phase 2 | Terminated | 114 | Queen Mary Hospital · Ruttonjee Hospital · Princess Margaret Hospital，另有 3 間 | 2010-08 – 2015-06 |
| [NCT04398134](https://clinicaltrials.gov/study/NCT04398134) | A Study of ABI-H2158-containing Regimens in Participants With Chronic Hepatitis B Virus Infection | Phase 2 | Terminated | 88 | Prince of Wales Hospital · Queen Mary Hospital | 2020-08-28 – 2021-12-28 |
| [NCT02065336](https://clinicaltrials.gov/study/NCT02065336) | A Multicenter Study to Determine the Depth and Duration of Hepatitis B Surface Antigen (HBsAg) Reduction After Single or Multiple Doses of ARC-520, in… | Phase 2 | Terminated | 58 | Research Site 1 · Research Site 2 | 2014-03 – 2017-01 |
| [NCT03109730](https://clinicaltrials.gov/study/NCT03109730) | Phase 1b/2a Study of ABI-H0731 in Patients With Chronic Hepatitis B | Phase 1/2 | Completed | 38 | University of Hong Kong | 2017-06-15 – 2018-06-12 |
| [NCT02391805](https://clinicaltrials.gov/study/NCT02391805) | A Study of Treatment With RO6864018 in Virologically Suppressed Participants With Chronic Hepatitis B Virus (HBV) Infection | Phase 2 | Completed | 31 | Queen Mary Hospital · Prince of Wales Hospital; Special Medical Clinic | 2015-05-17 – 2017-10-16 |
| [NCT04465916](https://clinicaltrials.gov/study/NCT04465916) | Study of EYP001a to Assess Its Safety and Anti-viral Effect in CHB Patients in Combination With NA (ETV or TD) | Phase 2 | Terminated | 26 | ENYO PHARMA Investigative site HK01 | 2020-05-12 – 2021-11-25 |
| [NCT04365933](https://clinicaltrials.gov/study/NCT04365933) | A Study of the Oral Farnesoid X Receptor Modulator EYP001a to Assess Its Safety and Anti-viral Effect in Chronic Hepatitis B Patients in Combination W… | Phase 2 | Completed | 20 | ENYO PHARMA Investigative site HK01 | 2020-05-25 – 2021-11-29 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 15 項，表中列出 12 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-entecavir-1 -->

## 香港上市資訊

香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出 5 張主要許可證（資料中未載明劑型與核准適應症文字）：

<!-- review:begin hk-lic-20261117-entecavir-1 -->

> **查核更正（2026-11-24）**：原文為「Entecavir 在香港共有 20 張有效單一成分許可證，」。已更正：HK-64799、HK-64483、HK-64482 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-entecavir-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-55152 | BARACLUDE TAB 0.5MG | 單一成分 | BRISTOL-MYERS SQUIBB PHARMA (HK) LTD | 有效 |
| HK-55153 | BARACLUDE TAB 1MG | 單一成分 | BRISTOL-MYERS SQUIBB PHARMA (HK) LTD | 有效 |
| HK-65737 | ENTECAVIR LEK SANDOZ TABLETS 0.5MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-68822 | ENTECAVIR TEVA TABLETS 0.5MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-64435 | PMS-ENTECAVIR TABLETS 0.5MG | 單一成分 | TRENTON-BOMA LTD | 有效 |

上表列出其中 5 張（共 27 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-entecavir-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Entecavir 在資料中有 27 項註冊，其中 23 項仍在現行名單，4 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | entecavir | 23 |
| 註冊證持有商 | LSB (HK) LIMITED | 3 |
| 註冊證持有商 | BRISTOL-MYERS SQUIBB PHARMA (HK) LTD | 2 |
| 註冊證持有商 | SINO PACIFIC PHARMA COMPANY LIMITED | 2 |
| 註冊證持有商 | MAIN LIFE CORP LTD | 2 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 2 |
| 註冊證持有商 | 其餘 11 項 | 12 |
| 製劑類別 | 單一成分 | 23 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 23 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-entecavir-1 -->

## 安全性考量

- **知識圖譜標示的禁忌或需謹慎情況**（來自藥物－疾病關聯，非仿單原文）：腎功能不全、脂肪肝、非酒精性脂肪肝炎、乳酸中毒。
- **藥物交互作用**：共查得 44 筆，以下為中度交互作用的主要例子：
  - 腎毒性或影響腎排泄的藥物：Amphotericin B（含脂質體等劑型）、Vancomycin、Kanamycin、Neomycin、Polymyxin B
  - 胃酸抑制劑：Famotidine、Ranitidine、Cimetidine
  - 其他：Metformin、Amoxicillin、Levofloxacin、Mesalazine、Sulfasalazine、Orlistat
- 文獻另提到，核苷類似物有類別性不良反應（肌病、神經病變、乳酸中毒），並有 Entecavir 相關血小板低下的個案報告。

完整警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- Entecavir 作用於 HBV 聚合酶，對 HCV 的 NS5B 聚合酶沒有已知作用，所有相關試驗與文獻討論的都是 B 型肝炎成分，並非 HCV 療效。C 型肝炎已有高治癒率的 DAA，沒有重新定位的臨床必要。
- TxGNN 分數很高，但更可能反映疾病網絡的相近性。

**若要推進需要：**
- 先有體外 HCV 複製子等基礎實驗，證明對 HCV 有直接活性。
- 取得完整作用機轉資料與香港仿單的警語、禁忌資料（目前缺乏）。
- 臨床上的實際價值在於 HCV/HBV 共感染者 DAA 治療期間的 HBV 再活化預防，這屬於原適應症的延伸應用，不是新適應症。

---

**補充：其他預測適應症的排序**

- **HIV 感染（排名 3）**：證據等級 L3。Entecavir 對 HIV-1 僅有微弱活性，且會選出 M184V 突變，可能損害 HIV 治療選擇；試驗的終點是 HBV 病毒血症，並非 HIV 控制。不建議作為 HIV 治療，僅適合在完全抑制性抗反轉錄病毒療法下用於 HBV 共感染。
- **其餘預測**（C 型肝炎病毒感染、E 型肝炎、A 型肝炎、動物病毒性肝炎、猿猴免疫缺乏病毒、貓後天免疫缺乏症候群、罕見神經發展疾病）：缺乏合理機轉或僅為模型預測，皆為 Hold。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「Entecavir 在香港共有 20 張有效單一成分許可證，」→「香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 23 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 12 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

