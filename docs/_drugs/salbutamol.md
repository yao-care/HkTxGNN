---
layout: default
title: Salbutamol
parent: 僅模型預測 (L5)
nav_order: 797
evidence_level: L5
indication_count: 8
monitor_inn: "SALBUTAMOL"
predicted_indications: ["papillary conjunctivitis", "nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "anaphylaxis", "common cold", "atopic conjunctivitis", "anorectal stricture"]
last_modified_at: 2026-11-24
description: "Salbutamol：預測新適應症為乳突狀結膜炎 (Papillary Conjunctivitis)（證據等級 L5）。原適應症：氣喘、支氣管疾病"
---

# Salbutamol
{: .fs-9 }

證據等級: **L5** | 預測適應症: **8** 個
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

## Salbutamol：從氣喘到乳突狀結膜炎
{: .text-alpha }

## 一句話總結

Salbutamol（沙丁胺醇）是 β2 腎上腺素受體促效劑，在知識圖譜中記錄的原適應症為氣喘與支氣管疾病。
TxGNN 模型預測它可能對**乳突狀結膜炎 (Papillary Conjunctivitis)** 有效，但目前針對此疾病**沒有任何臨床試驗或文獻**，僅有模型預測支持。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 氣喘、支氣管疾病（知識圖譜記錄的關聯；本次資料中的許可證未載明核准適應症文字） |
| 預測新適應症 | 乳突狀結膜炎 (Papillary Conjunctivitis) |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 44 張／共 45 張） |
| 許可證數 | 45 張（有效 44 張） |
| 核准數 | 見上列「許可證數」（包括單一成分與複方） |
| 建議決策 | Hold |

<!-- review:begin hk-lic-20261117-salbutamol-1 -->

> **查核更正（2026-11-24）**：原文為「核准數／至少 20 張（單一成分許可證，清單可能不完整）」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-salbutamol-1 -->

## 為什麼這個預測合理？

根據美國 FDA 核准的 Salbutamol 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Albuterol sulfate 為一種 beta 2 -腎上腺素促效劑。Albuterol sulfate 的藥理作用歸因於活化呼吸道平滑肌上的 beta 2 -腎上腺素受體。活化 beta 2 -腎上腺素受體會導致腺苷酸環化酶活化，並使細胞內環-3', 5’-單磷酸腺苷（cyclic AMP）濃度增加。」英文原文："Albuterol sulfate is a beta 2 -adrenergic agonist. The pharmacologic effects of albuterol sulfate are attributable to activation of beta 2 -adrenergic receptors on airway smooth muscle. Activation of beta 2 -adrenergic receptors leads to the activation of adenylcyclase and to an increase in the intracellular concentration of cyclic-3', 5’-adenosine monophosphate (cyclic AMP)."（[DailyMed: Albuterol Sulfate Inhalation (albuterol sulfate) prescribing information, Amneal Pharmaceuticals NY LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e449282-ee58-4e36-b983-85c4e6f0864d)，版本日期 2024-12-20；查閱日期 2026-11-19）。Salbutamol 為 β2 腎上腺素受體促效劑，在氣道平滑肌鬆弛上的作用已廣為人知。就一般藥理推論，β2 促效劑可能降低肥大細胞釋放介質，因而有可能減輕過敏性眼部發炎，但這只是推測。

乳突狀結膜炎屬眼表過敏／刺激性疾病，與氣喘同屬過敏相關疾病，這是兩者之間可能的關聯。不過，局部眼用 salbutamol 並非已確立的用法，本次資料中也沒有任何試驗或文獻直接研究此疾病。

整體而言，此預測目前僅是模型輸出，尚無實證支持。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-salbutamol-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Salbutamol 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01313494](https://clinicaltrials.gov/study/NCT01313494) | A Chronic Obstructive Pulmonary Disease (COPD) Trial Investigating Roflumilast on Safety and Effectiveness in China, Hong Kong and Singapore: | Phase 3 | Completed | 626 | Hong Kong | 2011-03 – 2012-05 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-salbutamol-1 -->

## 香港上市資訊

以下為資料中列出的部分單一成分許可證（含本藥成分的許可證包括單一成分與複方製劑；張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表）。許可證資料中未載明核准適應症與劑型。

<!-- review:begin hk-lic-20261117-salbutamol-2 -->

> **查核更正（2026-11-24）**：原文為「以下為資料中列出的前 5 張單一成分許可證（總數至少 20 張，清單可能不完整）。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-salbutamol-2 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-34904 | VANTIN SYRUP 2MG/5ML | 單一成分 | CHRISTO PHARM LTD | 有效 |
| HK-02796 | VENTOLIN SOLN FOR I.V INFUSION 1MG/ML | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-30060 | ASMALIN TAB 4MG | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-53744 | AXCEL SALBUTAMOL-2 TAB 2MG | 單一成分 | KOTRA PHARMA (HONG KONG) COMPANY | 有效 |
| HK-35778 | VENTAMOL-2 TAB 2MG | 單一成分 | HOVID LIMITED | 有效 |

上表列出其中 5 張（共 45 張）。

<!-- licenses:end -->

從品名可見，市面上有口服錠劑、糖漿、吸入劑與靜脈輸注液等多種劑型，但目前沒有眼用製劑的資料。

<!-- review:begin hk-lf-20261225-salbutamol-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Salbutamol 在資料中有 45 項註冊，其中 44 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | salbutamol (as sulfate) | 43 |
| 有效成分組合（註冊名單原文） | ipratropium bromide; salbutamol (as sulfate) | 1 |
| 註冊證持有商 | GLAXOSMITHKLINE LIMITED | 4 |
| 註冊證持有商 | CHRISTO PHARM LTD | 3 |
| 註冊證持有商 | HOVID LIMITED | 3 |
| 註冊證持有商 | CONTROLLED MEDICATIONS LIMITED | 3 |
| 註冊證持有商 | KOTRA PHARMA (HONG KONG) COMPANY | 2 |
| 註冊證持有商 | 其餘 23 項 | 29 |
| 製劑類別 | 單一成分 | 43 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 44 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-salbutamol-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單內容）：高血壓、長 QT 症候群、癲癇、低鉀血症、糖尿病與糖尿病酮酸中毒、良性前列腺肥大、高眼壓、閉角型青光眼、代謝性酸中毒、心臟傳導疾病、甲狀腺機能亢進、膀胱頸阻塞、心肌缺血與冠狀動脈疾病等。
- **藥物交互作用**：共查詢到 100 筆，以下為部分範例。
  - 中度：Acarbose、Isometheptene、Famotidine、Epinephrine、Albiglutide、Alogliptin、Canagliflozin、Dapagliflozin、Clarithromycin、Cisapride。
  - 輕度：Hydrocortisone、Beclomethasone、Betamethasone、Budesonide、Dexamethasone。
- 若考慮眼部使用，知識圖譜顯示高眼壓與閉角型青光眼為相關禁忌，需特別留意。
- 文獻中亦有 salbutamol 或其賦形劑（如苯二甲烴銨）引起過敏反應的案例報告。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅有模型分數支持，沒有任何針對乳突狀結膜炎的試驗或文獻，證據等級為 L5。
- 局部眼用 salbutamol 並非已確立的用法，且知識圖譜顯示其與高眼壓、閉角型青光眼有禁忌關聯。

**若要推進需要：**
- 作用機轉資料，以及眼用給藥途徑的可行性評估
- 前臨床研究（如過敏性結膜炎動物模型）
- 眼部局部安全性評估，特別是眼壓影響
- 香港許可證與仿單的核准適應症、警語與禁忌症資料

---

**補充：其他候選適應症**

資料中同時列出其他預測，供後續評估參考，但皆不宜視為強力證據。

- **過敏性休克**（L2）：有一項吸入 salbutamol 對照安慰劑的 Phase 3 RCT（[NCT05653024](https://clinicaltrials.gov/study/NCT05653024)），但針對的是食物過敏反應的腹痛，且僅收 24 人即提前終止，統計檢定力不足，不能視為強證據。Salbutamol 無法取代 epinephrine，最多作為輔助。
- **異位性結膜炎**（L4）：僅有動物前臨床研究（[PMID 3666475](https://pubmed.ncbi.nlm.nih.gov/3666475/)、[PMID 2906082](https://pubmed.ncbi.nlm.nih.gov/2906082/)），無人體試驗。
- **普通感冒**（L3）：有一篇比較蜂蜜、salbutamol 與安慰劑的隨機雙盲研究（[PMID 26859020](https://pubmed.ncbi.nlm.nih.gov/26859020/)），但設計與結果資料不足。
- **咽炎、鼻腔疾病、急性喉咽炎、肛門直腸狹窄**（L5）：無直接證據或機轉依據。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「&#124; 核准數 &#124; 至少 20 張（單一成分許可證，清單可能不完整） &#124;」→「&#124; 核准數 &#124; 見上列「許可證數」（包括單一成分與複方） &#124;」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-24 | 「以下為資料中列出的前 5 張單一成分許可證（總數至少 20 張，清單可能不完整）」→「以下為資料中列出的部分單一成分許可證（含本藥成分的許可證包括」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Albuterol Sulfate Inhalation (albuterol sulfate) prescribing information, Amneal Pharmaceuticals NY LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e449282-ee58-4e36-b983-85c4e6f0864d) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 44 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

