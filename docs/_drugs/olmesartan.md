---
layout: default
title: Olmesartan
parent: 僅模型預測 (L5)
nav_order: 641
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
monitor_inn: "olmesartan"
predicted_indications: ["Prinzmetal angina", "hypotrichosis simplex of the scalp", "migraine disorder", "alopecia", "pulmonary hypertension", "congenital hypotrichosis milia", "diffuse alopecia areata", "migraine with brainstem aura", "kyphoscoliotic heart disease", "open-angle glaucoma"]
description: "Olmesartan：預測新適應症為Prinzmetal angina（證據等級 L5）。香港藥劑製品註冊：23 張（有效 19 張）"
---

# Olmesartan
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

## Olmesartan: Prinzmetal angina
{: .text-alpha }

## 一句話總結

Olmesartan 是一種血管收縮素 II 第一型受體（AT1）拮抗劑，香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。
TxGNN 模型的預測中，證據最完整的方向是**偏頭痛 (Migraine Disorder)**，目前有 **3 篇文獻**（無已登記的臨床試驗），證據等級為 L3。
預測分數最高的是變異型心絞痛（Prinzmetal angina，0.9984），但目前沒有任何試驗或文獻支持，僅屬模型預測。

<!-- review:begin hk-lic-20261117-olmesartan-2 -->

> **查核更正（2026-11-24）**：原文為「Olmesartan 是一種血管收縮素 II 第一型受體（AT1）拮抗劑，在香港已有 20 張有效許可證。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-olmesartan-2 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Prinzmetal angina |
| TxGNN 預測分數 | 0.9984 |
| 證據等級 | L5（偏頭痛）；變異型心絞痛僅 L5 |
| 香港上市 | 上市中（有效許可證 19 張／共 23 張） |
| 許可證數 | 23 張（有效 19 張） |
| 建議決策 | Hold（偏頭痛方向可列為研究問題，需進一步驗證） |

> 說明：預測分數最高的前兩名（變異型心絞痛、頭皮單純性毛髮稀少症）缺乏任何試驗或文獻。本報告以證據最完整的偏頭痛作為主要評估對象，並簡述其他候選。

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Olmesartan 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「血管收縮素 II 是由血管收縮素 I 經血管收縮素轉化酶 (ACE, kininase II) 催化的反應所生成。血管收縮素 II 是腎素-血管收縮素系統的主要升壓物質，其作用包括血管收縮、刺激醛固酮的合成與釋放、刺激心臟，以及腎臟對鈉的再吸收。[…] Olmesartan 藉由選擇性阻斷血管收縮素 II 與血管平滑肌中 AT 1 受體的結合，阻斷血管收縮素 II 的血管收縮作用。」英文原文："Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation and renal reabsorption of sodium. […] Olmesartan blocks the vasoconstrictor effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in vascular smooth muscle."（[DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df)，版本日期 2025-09-23；查閱日期 2026-12-01）。根據已知資訊，olmesartan 屬於 AT1 受體拮抗劑（ARB）類降血壓藥，可阻斷腎素-血管收縮素系統（RAS）。

**偏頭痛：** RAS 調控可能透過血管張力、神經性發炎與交感神經活性，降低偏頭痛發作頻率。現有文獻包括 2006 年一項在高血壓／高血壓前期病人中評估 olmesartan 預防偏頭痛的研究，以及 2019 年關於 ACE 抑制劑與 ARB 預防發作性偏頭痛的系統性回顧。不過證據多限於高血壓族群，且依標題判斷研究設計並非決定性，研究類型僅由標題推測。

**肺高壓：** 血管收縮素 II 經由 AT1 受體參與肺血管重塑與收縮。大鼠 monocrotaline 模型與慢性缺氧模型等前臨床研究支持此機轉，但尚無人體療效資料。

**其他候選：** 開角型青光眼有 RAS 存在於眼組織的合理推測，但僅有一篇與 olmesartan 無直接關聯的一般性回顧。

---

## 臨床試驗證據

**偏頭痛：** 目前無相關臨床試驗登記。

**肺高壓（參考）：**

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT04330300](https://clinicaltrials.gov/study/NCT04330300) | Phase 4 | 暫停 | 2414 | COVID-19 病人 ACEi/ARB 的繼續或停用策略；與肺高壓無直接關聯，相關性低 |

---

## 文獻證據

**偏頭痛：**

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [31515634](https://pubmed.ncbi.nlm.nih.gov/31515634/) | 2019 | 系統性回顧（由標題推斷） | Current Pain and Headache Reports | 回顧 ACEi 與 ARB 預防成人發作性偏頭痛的療效，並指出研究缺口 |
| [16618270](https://pubmed.ncbi.nlm.nih.gov/16618270/) | 2006 | 臨床研究（設計未確認） | Headache | 探討 olmesartan 對合併高血壓／高血壓前期病人偏頭痛頻率與嚴重度的影響 |
| [16942482](https://pubmed.ncbi.nlm.nih.gov/16942482/) | 2006 | 評論／信件（由標題推斷） | Headache | 討論 olmesartan、偏頭痛與血壓的關係 |

**肺高壓（前臨床，參考）：**

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [18209564](https://pubmed.ncbi.nlm.nih.gov/18209564/) | 2008 | 前臨床 | J Cardiovasc Pharmacol | 在大鼠 monocrotaline 肺高壓模型中評估 olmesartan |
| [16336959](https://pubmed.ncbi.nlm.nih.gov/16336959/) | 2005 | 前臨床 | Eur J Pharmacol | 在慢性缺氧大鼠中評估 olmesartan 對缺氧性肺高壓的作用 |
| [17089097](https://pubmed.ncbi.nlm.nih.gov/17089097/) | 2006 | 前臨床 | Naunyn-Schmiedeberg's Arch Pharmacol | olmesartan 對小鼠肺部缺氧誘發 ERK1/2 活化與促發炎訊號的影響 |

---

<!-- review:begin hk-lt-20261225-olmesartan-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Olmesartan 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01785472](https://clinicaltrials.gov/study/NCT01785472) | Efficacy and Safety of LCZ696 in Comparison to Olmesartan in Asian Patients With Essential Hypertension | Phase 3 | Completed | 1438 | Novartis Investigative Site | 2013-04 – 2014-08 |
| [NCT01615198](https://clinicaltrials.gov/study/NCT01615198) | Efficacy and Safety of LCZ696 in Comparison to Olmesartan in Elderly Patients With Essential Hypertension | Phase 3 | Completed | 588 | Novartis Investigative Site | 2012-08 – 2013-07 |
| [NCT00139698](https://clinicaltrials.gov/study/NCT00139698) | Olmesartan Alone or in Combination With Hydrochlorothiazide in Subjects With Mild to Moderate Essential Hypertension | Phase 3 | Completed | 410 | Pfizer Investigational Site | 2005-09 – 2006-07 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 3 項，表中列出 3 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-olmesartan-1 -->

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出 5 張主要許可證：

<!-- review:begin hk-lic-20261117-olmesartan-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 20 張有效單一成分許可證（本次資料未載明劑型與核准適應症），」。已更正：HK-55168、HK-55166 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-olmesartan-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-53022 | OLMETEC TAB 20MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-53023 | OLMETEC TAB 10MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-53024 | OLMETEC TAB 40MG | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-60989 | OLMESARTAN SANDOZ TAB 20MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-55166 | OLMETEC PLUS TAB 20MG/12.5MG | 複方 | PFIZER CORPORATION HONG KONG LIMITED | 已註銷 |

上表列出其中 5 張（共 23 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-olmesartan-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Olmesartan 在資料中有 23 項註冊，其中 19 項仍在現行名單，4 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | olmesartan medoxomil | 15 |
| 有效成分組合（註冊名單原文） | amlodipine (as besilate); olmesartan medoxomil | 4 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 5 |
| 註冊證持有商 | TRENTON-BOMA LTD | 3 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 3 |
| 註冊證持有商 | HANG LUNG TRADING (H.K.) CO | 2 |
| 註冊證持有商 | HEALTH ALLIANCE INTERNATIONAL CO LTD | 2 |
| 註冊證持有商 | 其餘 2 項 | 4 |
| 製劑類別 | 單一成分 | 15 |
| 製劑類別 | 複方 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 19 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-olmesartan-1 -->

## 安全性考量

- **藥物交互作用：** 資料庫共記錄 94 筆交互作用。
  - **重大（Major）：** 碳酸氫鉀、氯化鉀（高血鉀風險，需監測血鉀）。
  - **中度（Moderate）：** 氫化可的松、各類胰島素（包含人類胰島素、aspart、degludec、detemir、glargine、glulisine、lispro 等）、exenatide、eluxadoline、聚乙二醇電解質製劑等。與降血糖藥併用時應留意血糖變化。
- 另一篇個案報告提到，ARB 類藥物因抑制胎兒腎素-血管收縮素系統，於懷孕期間屬禁忌（可能造成羊水過少、腎發育不良、肺發育不全）。此為文獻背景資訊，非仿單內容。

其餘警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數最高的候選（變異型心絞痛、毛髮相關疾病）完全沒有試驗或文獻支持，屬 L5 純模型預測。
- 偏頭痛有初步文獻（L3），但多為高血壓族群、設計不明確的研究，尚無登記的臨床試驗，適合列為研究問題而非進入開發。肺高壓僅有動物資料（L4），且 ARB 在懷孕期間的風險也需納入考量。

**若要推進需要：**
- 取得香港衛生署仿單，確認核准適應症、警語與禁忌症（目前為阻斷性資料缺口）。
- 補充 olmesartan 的作用機轉資料（DrugBank）。
- 針對偏頭痛，全文審閱上述 2006 年研究與 2019 年系統性回顧，確認實際設計、樣本數與效果量。
- 設計非高血壓族群的偏頭痛預防性隨機對照試驗，或先做前導研究。
- 對肺高壓，需先有人體早期研究，並評估低血壓與腎功能風險。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 20 張有效單一成分許可證（本次資料未載明劑型與核准適應症），」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-24 | 「Olmesartan 是一種血管收縮素 II 第一型受體（AT1）拮抗劑，在香港」→「Olmesartan 是一種血管收縮素 II 第一型受體（A」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 19 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 3 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

