---
layout: default
title: Lisinopril
parent: 僅模型預測 (L5)
nav_order: 534
evidence_level: L5
indication_count: 6
monitor_inn: "LISINOPRIL"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "Braddock syndrome", "chronic pulmonary heart disease", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome"]
last_modified_at: 2026-11-24
description: "Lisinopril：預測新適應症為Pulmonary hypertension owing to lung disease and/or hypoxia（證據等級 L5）。香港藥劑製品註冊：34 張（有效 33 張）"
---

# Lisinopril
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

## Lisinopril: Pulmonary hypertension owing to lung disease and/or hypoxia
{: .text-alpha }

## 一句話總結

Lisinopril 是一種血管收縮素轉化酶（ACE）抑制劑，知識圖譜記錄的原有用途包括高血壓與心肌梗塞。
TxGNN 模型預測它可能對**肺部疾病及／或缺氧所致肺高壓 (pulmonary hypertension owing to lung disease and/or hypoxia)** 有效，
但目前**沒有臨床試驗**，所retrieved 的 14 篇文獻多為間接證據（動物、離體、其他組織），整體仍屬模型預測階段。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Pulmonary hypertension owing to lung disease and/or hypoxia |
| TxGNN 預測分數 | 0.9989 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 33 張／共 34 張） |
| 許可證數 | 34 張（有效 33 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Lisinopril 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Lisinopril在人體及動物中抑制血管收縮素轉化酶（ACE）。ACE是一種肽基二肽酶，催化angiotensin I轉化為血管收縮物質angiotensin II。Angiotensin II亦刺激腎上腺皮質分泌醛固酮。」英文原文："Lisinopril inhibits angiotensin-converting enzyme (ACE) in human subjects and animals. ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II. Angiotensin II also stimulates aldosterone secretion by the adrenal cortex."（[DailyMed: Qbrelis (lisinopril) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6e4e57-a489-4b36-b093-b93865d3717c)，版本日期 2025-12-16；查閱日期 2026-11-19）。根據已知資訊，lisinopril 屬於 ACE 抑制劑類別，可降低血管收縮素 II 的生成，理論上可能減少肺血管收縮與血管重塑，因此在缺氧相關的肺血管疾病上具生物學上的合理性。

不過，目前取得的文獻大多與此適應症無直接關係，內容涵蓋骨骼肌、早產兒視網膜病變、胰臟纖維化及魚類生理等。其中一篇離體大鼠肺動脈研究（PMID 10456287）顯示，缺氧引起的血管收縮主要與內皮素有關，而非血管收縮素 II，這反而削弱了機轉上的依據。

另有一篇文獻（PMID 8016291）提到，ACE 抑制劑舌下給藥後，在心導管檢查患者中曾出現肺動脈壓與肺血管阻力短暫上升，需要留意。

由於沒有任何文獻直接研究 lisinopril 用於此疾病，證據等級依規則定為 L5。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下為與主題相對較接近的文獻（均為間接證據，無直接以此疾病為對象的研究）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [10456287](https://pubmed.ncbi.nlm.nih.gov/10456287/) | 1999 | 離體／動物研究 | Fundamental & Clinical Pharmacology | 大鼠肺動脈缺氧收縮反應由內皮素而非血管收縮素 II 主導 |
| [8016291](https://pubmed.ncbi.nlm.nih.gov/8016291/) | 1994 | 藥理研究 | Puerto Rico Health Sciences Journal | ACE 抑制劑舌下給藥後曾見肺動脈壓與肺血管阻力短暫上升 |
| [8405086](https://pubmed.ncbi.nlm.nih.gov/8405086/) | 1993 | 細胞研究 | European Journal of Pharmacology | Lisinopril 提升心肌細胞再氧合後的恢復與抗氧化損傷能力 |
| [1371757](https://pubmed.ncbi.nlm.nih.gov/1371757/) | 1992 | 動物研究 | Diabetologia | Lisinopril 預防糖尿病大鼠肌肉與神經功能障礙並促進血管新生 |
| [12671898](https://pubmed.ncbi.nlm.nih.gov/12671898/) | 2003 | 動物研究 | Gastroenterology | Lisinopril 減輕大鼠慢性胰臟炎的發炎與纖維化 |
| [26407530](https://pubmed.ncbi.nlm.nih.gov/26407530/) | 2016 | 臨床生理研究 | Scand J Med Sci Sports | ACE 抑制改變運動誘發的促血管新生與粒線體基因表現 |
| [19451833](https://pubmed.ncbi.nlm.nih.gov/19451833/) | 2009 | 病例報告 | J Cardiovasc Med | 一例 nicorandil、lisinopril 合併過量，出現缺氧與難治性低血壓 |

<!-- review:begin hk-lt-20261225-lisinopril-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Lisinopril 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02358642](https://clinicaltrials.gov/study/NCT02358642) | Drug to Prevent Pneumonia in the Tube Fed | Phase 4 | Terminated | 93 | Prince of Wales Hospital | 2010-09 – 2012-12 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-lisinopril-1 -->

## 香港上市資訊

以下為已列出的許可證（含本藥成分的許可證包括單一成分與複方製劑；張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表；此處列出部分；資料中未載明劑型與核准適應症文字）：

<!-- review:begin hk-lic-20261117-lisinopril-1 -->

> **查核更正（2026-11-24）**：原文為「以下為已列出的許可證（總數至少 20 張，清單可能不完整，此處列出 5 張；資料中未載明劑型與核准適應症文字）：」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-lisinopril-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-30505 | ZESTRIL TAB 5MG | 單一成分 | PRUDENTLINK LIMITED | 有效 |
| HK-30515 | ZESTRIL TAB 20MG | 單一成分 | PRUDENTLINK LIMITED | 有效 |
| HK-47998 | LISINOPRIL STADA TAB 20MG | 單一成分 | HONG KONG MEDICAL SUPPLIES LTD | 有效 |
| HK-51882 | DAPRIL TAB 10MG | 單一成分 | STAR MEDICAL SUPPLIES LTD | 有效 |
| HK-64625 | LISINOPRIL ACTAVIS TABLETS 20MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |

上表列出其中 5 張（共 34 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-lisinopril-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Lisinopril 在資料中有 34 項註冊，其中 33 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | lisinopril | 32 |
| 有效成分組合（註冊名單原文） | hydrochlorothiazide; lisinopril | 1 |
| 註冊證持有商 | APT PHARMA LIMITED | 6 |
| 註冊證持有商 | TRENTON-BOMA LTD | 4 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 3 |
| 註冊證持有商 | STAR MEDICAL SUPPLIES LTD | 3 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 3 |
| 註冊證持有商 | 其餘 6 項 | 14 |
| 製劑類別 | 單一成分 | 32 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 33 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-lisinopril-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單內容）**：腎臟疾病、肝臟疾病、胰臟炎、血管性水腫（包含遺傳性及 RAAS 阻斷劑誘發型）、全身性紅斑狼瘡、糖尿病酮酸中毒、嗜中性球低下、主動脈瓣狹窄、低血壓、副甲狀腺機能亢進、肝性腦病變、結締組織疾病等。
- **藥物交互作用**：共查得 100 筆。其中屬**嚴重（Major）**的有 potassium citrate 與 potassium bicarbonate（高血鉀風險）；中度者包括 aspirin、metformin、多種 SGLT2 抑制劑與 DPP-4 抑制劑、皮質類固醇（hydrocortisone、dexamethasone 等）、morphine、bupropion 等。
- **文獻中的安全訊號**：tizanidine 與 lisinopril 併用曾有嚴重心搏過緩與低血壓的病例報告（PMID 20852161）；ACE 抑制劑相關小腸血管性水腫的病例報告（PMID 42226836）。

完整警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅來自模型分數，沒有臨床試驗，且文獻皆為間接證據，其中一篇甚至不支持血管收縮素 II 在缺氧肺血管收縮中的角色。
- 這是 L5 等級的預測，現階段不足以支持推進。

**若要推進需要：**
- 取得 lisinopril 的作用機轉資料，並釐清在缺氧性肺高壓中 RAS 與內皮素路徑的相對貢獻
- 系統性搜尋直接以此疾病為對象的臨床研究或前臨床研究
- 取得香港仿單的警語與禁忌，完成安全性篩選
- 評估在肺高壓患者中的血壓、腎功能與血鉀風險，並確認用藥族群

**其他預測適應症備註：** 排名 5 的「慢性肺心病 (chronic pulmonary heart disease)」有兩篇俄文小型臨床研究（PMID 14524095、17047621），但設計與規模無法確認，且與本報告主要預測疾病不同，建議作為後續研究方向另行評估。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「以下為已列出的許可證（總數至少 20 張，清單可能不完整，此處列出 5 張；資料」→「以下為已列出的許可證（含本藥成分的許可證包括單一成分與複方製」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Qbrelis (lisinopril) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6e4e57-a489-4b36-b093-b93865d3717c) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 33 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

