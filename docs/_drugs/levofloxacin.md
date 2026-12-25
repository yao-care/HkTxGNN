---
layout: default
title: Levofloxacin
parent: 僅模型預測 (L5)
nav_order: 527
evidence_level: L5
indication_count: 9
monitor_inn: "LEVOFLOXACIN"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "congenital hematological disorder"]
last_modified_at: 2026-11-24
description: "Levofloxacin：預測新適應症為點狀上皮角膜結膜炎 (Punctate Epithelial Keratoconjunctivitis)（證據等級 L5）。原適應症：知識圖譜記錄的關係：細菌性肺炎、結膜炎、鼻竇炎、腎盂腎炎、炭疽等細菌感染"
---

# Levofloxacin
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

## Levofloxacin：從細菌感染到點狀上皮角膜結膜炎
{: .text-alpha }

## 一句話總結

Levofloxacin 是氟喹諾酮類抗菌藥物，知識圖譜中記錄的原適應症包含肺炎、鼻竇炎、結膜炎、腎盂腎炎、炭疽等細菌感染。
TxGNN 模型預測它可能對**點狀上皮角膜結膜炎 (Punctate Epithelial Keratoconjunctivitis)** 有效，但目前**沒有臨床試驗**，僅有 **1 篇**間接相關文獻，且該文獻並不支持此預測，證據等級為 L5。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜記錄的關係：細菌性肺炎、結膜炎、鼻竇炎、腎盂腎炎、炭疽等細菌感染（香港許可證資料未提供適應症文字） |
| 預測新適應症 | 點狀上皮角膜結膜炎 (Punctate Epithelial Keratoconjunctivitis) |
| TxGNN 預測分數 | 0.9992 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 53 張／共 54 張） |
| 許可證數 | 54 張（有效 53 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Levofloxacin 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Levofloxacin屬於氟喹諾酮類抗菌藥物。[…] Levofloxacin是消旋體ofloxacin（一種喹諾酮類抗微生物藥物）的L-異構體。Ofloxacin的抗菌活性主要來自L-異構體。Levofloxacin及其他氟喹諾酮類抗微生物藥物的作用機轉涉及抑制細菌拓撲異構酶IV及DNA旋轉酶（兩者均為第II型拓撲異構酶），這些酵素為DNA複製、轉錄、修復及重組所必需。」英文原文："Levofloxacin is a member of the fluoroquinolone class of antibacterial agents. […] Levofloxacin is the L-isomer of the racemate, ofloxacin, a quinolone antimicrobial agent. The antibacterial activity of ofloxacin resides primarily in the L-isomer. The mechanism of action of levofloxacin and other fluoroquinolone antimicrobials involves inhibition of bacterial topoisomerase IV and DNA gyrase (both of which are type II topoisomerases), enzymes required for DNA replication, transcription, repair and recombination."（[DailyMed: levofloxacin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814450ae-439e-4a5d-8c60-9b21b6f14be5)，版本日期 2026-11-05；查閱日期 2026-11-19）。一般而言，Levofloxacin 屬於氟喹諾酮類抗菌藥，作用於細菌的 DNA 旋轉酶與拓樸異構酶 IV。香港另有 Levofloxacin 眼用製劑登記（品名含 CRAVIT OPHTHALMIC SOLUTION、LEVOCLE EYE DROPS、LEVOCIN EYE DROPS），因此對眼表面細菌感染的使用有合理基礎。

知識圖譜中記錄的原適應症包含結膜炎，TxGNN 的高分很可能來自與此疾病的相似性。不過，點狀上皮角膜結膜炎不一定由細菌引起，目前也沒有資料顯示 Levofloxacin 對此疾病有效。

唯一檢索到的文獻是微孢子蟲角膜結膜炎的群聚事件報告。微孢子蟲並非氟喹諾酮的作用對象，因此這篇文獻無法支持此預測。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [30055152](https://pubmed.ncbi.nlm.nih.gov/30055152/) | 2018 | 群聚事件報告 | American Journal of Ophthalmology | 台灣游泳池水污染造成微孢子蟲角膜結膜炎群聚；與 Levofloxacin 療效無直接關聯 |

<!-- review:begin hk-lt-20261225-levofloxacin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Levofloxacin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT05393505](https://clinicaltrials.gov/study/NCT05393505) | Fast-track Blood Test for Suspected Fever by Deficiency of a Kind of White Blood Cells As Main Defense Against Infection | Phase 4 | Unknown | 344 | Queen Mary Hospital | 2022-10-24 – 2025-06-30 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-levofloxacin-1 -->

## 香港上市資訊

以下為已列出的主要許可證（含本藥成分的許可證包括單一成分與複方製劑；張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表；資料中未提供核准適應症與劑型文字）：

<!-- review:begin hk-lic-20261117-levofloxacin-1 -->

> **查核更正（2026-11-24）**：原文為「以下為已列出的主要許可證（總數至少 20 張，清單可能不完整；資料中未提供核准適應症與劑型文字）：」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-levofloxacin-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-51495 | CRAVIT TAB 250MG | 單一成分 | DAIICHI SANKYO HONG KONG LIMITED | 有效 |
| HK-64805 | CRAVIT OPHTHALMIC SOLUTION 1.5%W/V | 單一成分 | SANTEN PHARMACEUTICAL (HONG KONG) LIMITED | 有效 |
| HK-65005 | LEVOFLOXACIN KABI SOLUTION FOR INFUSION 500MG/100ML | 單一成分 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-65995 | LEVOCLE EYE DROPS 0.5% W/V | 單一成分 | HEALTH ALLIANCE INTERNATIONAL CO LTD | 有效 |
| HK-58278 | LEVOCIN EYE DROPS 0.5% | 單一成分 | LAFARGE CO., LIMITED | 有效 |

上表列出其中 5 張（共 54 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-levofloxacin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Levofloxacin 在資料中有 54 項註冊，其中 53 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | levofloxacin | 51 |
| 有效成分組合（註冊名單原文） | levofloxacin (as hemihydrate) | 2 |
| 註冊證持有商 | HONG KONG MEDICAL SUPPLIES LTD | 5 |
| 註冊證持有商 | LAFARGE CO., LIMITED | 4 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 3 |
| 註冊證持有商 | MEDILINE (HONG KONG) COMPANY LIMITED | 3 |
| 註冊證持有商 | HANG LUNG TRADING (H.K.) CO | 3 |
| 註冊證持有商 | 其餘 24 項 | 35 |
| 製劑類別 | 單一成分 | 53 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 53 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-levofloxacin-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關係**（非仿單文字）：長 QT 症候群、尖端扭轉型心律不整、癲癇、肝臟疾病、肌腱炎、周邊神經病變、重症肌無力、糖尿病、腎功能不全、困難梭狀芽孢桿菌結腸炎、血小板減少、白血球減少、橫紋肌溶解、冠狀動脈疾病等。
- **藥物交互作用**：資料庫共記錄 100 筆，其中較重要的有：
  - 重度：Tramadol、Hydrocortisone
  - 中度：Abiraterone、Acarbose、Famotidine、Formoterol、Ketorolac、Adenosine、Ibuprofen、Metformin、Pioglitazone 等
- 此外，預測清單中的「與周邊神經病變相關的血液疾病」一項，與氟喹諾酮已知的周邊神經病變風險相衝突。

仿單警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有臨床試驗，唯一的文獻是微孢子蟲感染事件報告，並不支持 Levofloxacin 對此疾病有效，證據等級為 L5。
- 高預測分數很可能只反映與已知結膜炎適應症的相似性。

**若要推進需要：**
- 釐清目標疾病的致病原（細菌性或非細菌性），確認抗菌藥物是否有作用對象。
- 檢索眼科領域針對 Levofloxacin 眼用製劑的臨床研究及香港眼用製劑的核准適應症。
- 取得原廠仿單的警語與禁忌症，以及作用機轉資料。

---

### 補充：其他預測適應症中值得注意的項目

- **單株免疫球蛋白病變 (Monoclonal Gammopathy)**：有 TEAMM 第 3 期隨機試驗（PMID 31668592）及多篇相關文獻，但研究對象為新診斷的有症狀骨髓瘤，而非單株免疫球蛋白病變本身，且機轉為預防感染而非治療疾病。依規則，由於沒有研究直接針對該疾病，證據等級應視為 L5，建議列為研究問題。
- 其餘預測項目（高黏稠度症候群、高澱粉酶血症、先天性無白蛋白血症等）均無證據及合理機轉，應列為 Hold。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「以下為已列出的主要許可證（總數至少 20 張，清單可能不完整；資料中未提供核准適」→「以下為已列出的主要許可證（含本藥成分的許可證包括單一成分與複」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: levofloxacin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814450ae-439e-4a5d-8c60-9b21b6f14be5) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 53 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

