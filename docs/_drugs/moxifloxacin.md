---
layout: default
title: Moxifloxacin
parent: 僅模型預測 (L5)
nav_order: 601
evidence_level: L5
indication_count: 9
monitor_inn: "MOXIFLOXACIN"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "congenital hematological disorder", "hematopoietic and lymphoid system neoplasm"]
last_modified_at: 2026-12-15
description: "Moxifloxacin：預測新適應症為多形性高黏滯症候群 (Polyclonal Hyperviscosity Syndrome)（證據等級 L5）。原適應症：知識圖譜記錄的細菌感染相關用途（如細菌性肺炎、腹膜炎、結膜炎、鼠疫）"
---

# Moxifloxacin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Moxifloxacin：從細菌感染到多形性高黏滯症候群（預測分數最高者）
{: .text-alpha }

## 一句話總結

Moxifloxacin 是氟喹諾酮類抗菌藥物，知識圖譜中記錄的原適應症包括肺炎、腹膜炎、結膜炎、鼠疫等細菌感染。
TxGNN 模型預測分數最高的新適應症為**多形性高黏滯症候群 (Polyclonal Hyperviscosity Syndrome)**，但目前**沒有任何臨床試驗或文獻**直接支持，證據等級為 L5，建議暫緩（Hold）。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜記錄的細菌感染相關用途（如細菌性肺炎、腹膜炎、結膜炎、鼠疫）；香港許可證資料中未提供核准適應症文字 |
| 預測新適應症 | 多形性高黏滯症候群 (Polyclonal Hyperviscosity Syndrome) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 9 張／共 10 張） |
| 許可證數 | 10 張（有效 9 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Moxifloxacin 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Moxifloxacin錠劑屬於氟喹諾酮類抗菌劑。[…] Moxifloxacin的殺菌作用源自其抑制細菌DNA複製、轉錄、修復及重組所需的拓撲異構酶II（DNA旋轉酶）及拓撲異構酶IV。」英文原文："Moxifloxacin Tablet is a member of the fluoroquinolone class of antibacterial agents. […] The bactericidal action of moxifloxacin results from inhibition of the topoisomerase II (DNA gyrase) and topoisomerase IV required for bacterial DNA replication, transcription, repair, and recombination."（[DailyMed: Moxifloxacin (moxifloxacin hydrochloride) prescribing information, Kesin Pharma Corportation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6d3ff1-e853-a3d8-e063-6394a90a18f5)，版本日期 2026-11-06；查閱日期 2026-11-19）。就一般藥理知識而言，Moxifloxacin 屬氟喹諾酮類抗菌藥，作用於細菌 DNA 旋轉酶與拓樸異構酶 IV。

多形性高黏滯症候群是免疫球蛋白過多造成血液黏滯度上升，並非感染性疾病。**目前沒有可辨識的合理機轉連結**，高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據，因此此預測可信度低。

### 其他預測候選一覽

同一批預測中的其他疾病同樣缺乏支持：

| 排名 | 預測疾病 | TxGNN 分數 | 證據等級 | 說明 |
|------|---------|-----------|---------|------|
| 2 | 高澱粉酶血症 | 0.9998 | L5 | 無機轉連結，無試驗或文獻 |
| 3 | 先天性無白蛋白血症 | 0.9997 | L5 | 僅有 1 篇與療效無關的病例報告（低血糖），不直接支持治療用途 |
| 4 | 血型不合 | 0.9996 | L5 | 無機轉連結 |
| 5 | 癌前血液系統疾病 | 0.9995 | L5 | 無機轉連結 |
| 6 | 單株免疫球蛋白病變 | 0.9995 | L5 | 僅有感染併發症的病例報告與不相關試驗 |
| 7 | 伴隨後天性周邊神經病變的血液疾病 | 0.9994 | L5 | 與已知安全性（周邊神經病變警語）相抵觸 |
| 8 | 先天性血液疾病 | 0.9991 | L5 | 僅有間接的感染預防試驗 |
| 9 | 造血及淋巴系統腫瘤 | 0.9967 | L5 | 無直接抗腫瘤證據 |

> 說明：第 3、6、8 項雖有少量相關文獻或試驗，但均未直接研究 Moxifloxacin 對該疾病本身的療效，依規則一律評為 L5。

---

## 臨床試驗證據

目前無相關臨床試驗登記（針對首位預測的多形性高黏滯症候群）。

---

## 文獻證據

目前無相關文獻（針對首位預測的多形性高黏滯症候群）。

---

<!-- review:begin hk-lt-20261225-moxifloxacin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Moxifloxacin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00656747](https://clinicaltrials.gov/study/NCT00656747) | Moxifloxacin Versus Amoxicillin Clavulanic Acid in Treatment of Acute Exacerbation of Chronic Bronchitis | Phase 4 | Completed | 1372 | Hong Kong · Kowloon | 2008-03 – 2010-12 |
| [NCT00769171](https://clinicaltrials.gov/study/NCT00769171) | Dragon Study (the Safety and Efficacy for Treatment of Patients With Complicated Intra Abdominal Infections) | Phase 3 | Completed | 364 | Hong Kong · Shatin | 2005-10 – 2007-01 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-moxifloxacin-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65835 | RIVOMOXI TABLETS 400MG | 單一成分 | I & C (HONG KONG) LIMITED | 有效 |
| HK-68207 | MOXIFORCE EYE DROPS 0.5% W/V | 單一成分 | JULIUS CHEN & COMPANY (HK) LIMITED | 有效 |
| HK-65455 | MOXIFLOXACIN TABLETS 400MG | 單一成分 | CHEMILLENNIUM INTERNATIONAL (HK) LIMITED | 有效 |
| HK-53158 | VIGAMOX OPHTHALMIC SOLUTION 0.5% | 單一成分 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 有效 |
| HK-46950 | AVELOX TAB 400MG | 單一成分 | BAYER HEALTHCARE LIMITED | 有效 |

上表列出其中 5 張（共 10 張）。

<!-- licenses:end -->

香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，上表僅列其中部分。其餘包括口服錠劑、靜脈注射劑與多款眼藥水。

<!-- review:begin hk-lic-20261124-moxifloxacin-1 -->

> **查核更正（2026-11-24）**：原文為「本藥共有 10 張有效許可證（皆為單一成分），上表僅列前 5 張。」。依衞生署藥劑製品註冊名單（2026-11-23）：HK-60892（MOXICIN EYE DROPS 0.5%）已不在現行名單。現行張數與有效張數見快速總覽。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk）](https://www.drugoffice.gov.hk/eps/do/en/doc/DrugList.xml)。

<!-- review:end hk-lic-20261124-moxifloxacin-1 -->

---

<!-- review:begin hk-lf-20261225-moxifloxacin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Moxifloxacin 在資料中有 10 項註冊，其中 9 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | moxifloxacin (as hydrochloride) | 9 |
| 註冊證持有商 | NOVARTIS PHARMACEUTICALS (HK) LIMITED | 2 |
| 註冊證持有商 | BAYER HEALTHCARE LIMITED | 2 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 1 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 1 |
| 註冊證持有商 | CHEMILLENNIUM INTERNATIONAL (HK) LIMITED | 1 |
| 註冊證持有商 | 其餘 2 項 | 2 |
| 製劑類別 | 單一成分 | 9 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 9 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-moxifloxacin-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關聯（非仿單內容）**：長 QT 症候群、尖端扭轉型心室頻脈、癲癇、肝硬化、低血鉀、肌腱炎、周邊神經病變、困難梭狀芽孢桿菌結腸炎、重症肌無力、藥物性肝損傷、心肌缺血、冠狀動脈疾病等。
- **藥物交互作用**：共查得 100 筆，以下為部分範例。
  - 嚴重（Major）：Hydrocortisone、Dexamethasone、Betamethasone、Triamcinolone（皮質類固醇，與肌腱損傷風險相關）、Bupropion、Chlorpropamide
  - 中度（Moderate）：Acarbose、Metformin、Pioglitazone、Famotidine、Loperamide、Acetylsalicylic acid、鈣鹽類等（多與血糖異常或吸收相關）

仿單的警語與禁忌資料尚未取得，詳細資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 首位預測缺乏任何臨床試驗與文獻，也沒有合理的作用機轉；高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。
- 部分預測（如周邊神經病變相關血液疾病）與已知安全性風險相抵觸，不建議推進。

**若要推進需要：**
- 取得 DrugBank 作用機轉資料與香港仿單的警語、禁忌內容
- 重新評估預測，優先考慮有生物學合理性的疾病
- 若仍要探討特定疾病，需先有直接研究該疾病的臨床或前臨床證據

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Moxifloxacin (moxifloxacin hydrochloride) prescribing information, Kesin Pharma Corportation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6d3ff1-e853-a3d8-e063-6394a90a18f5) |
| 2026-11-24 | 「本藥共有 10 張有效許可證（皆為單一成分），上表僅列前 5 張。」→「香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml，data.gov.hk）](https://www.drugoffice.gov.hk/eps/do/en/doc/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 9 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

