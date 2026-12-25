---
layout: default
title: Clopidogrel
parent: 僅模型預測 (L5)
nav_order: 220
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "CLOPIDOGREL"
predicted_indications: ["migraine with brainstem aura", "migraine disorder", "osteoarthritis", "tendinitis", "myositis fibrosa", "idiopathic granulomatous myositis", "rheumatoid arthritis"]
description: "Clopidogrel：預測新適應症為Migraine with brainstem aura（證據等級 L5）。香港藥劑製品註冊：27 張（有效 26 張）"
---

# Clopidogrel
{: .fs-9 }

證據等級: **L5** | 預測適應症: **7** 個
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

## Clopidogrel: Migraine with brainstem aura
{: .text-alpha }

## 一句話總結

Clopidogrel（氯吡格雷）是 P2Y12 抗血小板藥物，原本用於急性冠心症、顱內栓塞及 ST 段上升型心肌梗塞。
TxGNN 模型預測它可能對**偏頭痛 (Migraine Disorder)** 有效，目前有 **6 個相關臨床試驗登記**和 **20 篇文獻**支持這個方向，其中以合併卵圓孔未閉 (PFO) 或右向左分流的偏頭痛族群證據最多。

> 說明：預測清單共 8 項，本報告以證據最充分的「偏頭痛 (migraine disorder)」為主軸。排名第 1 的是「伴腦幹先兆偏頭痛」，但證據多屬一般先兆偏頭痛，並非針對該亞型，且無臨床試驗登記。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Migraine with brainstem aura |
| TxGNN 預測分數 | 0.9944 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 26 張／共 27 張） |
| 許可證數 | 27 張（有效 26 張） |
| 建議決策 | Proceed with Guardrails |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Clopidogrel 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Clopidogrel是血小板活化及凝集的抑制劑，其作用是透過其活性代謝物不可逆地結合於血小板上P2Y 12 類ADP受體。」英文原文："Clopidogrel is an inhibitor of platelet activation and aggregation through the irreversible binding of its active metabolite to the P2Y 12 class of ADP receptors on platelets."（[DailyMed: Plavix (clopidogrel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227)，版本日期 2025-05-30；查閱日期 2026-11-19）。根據已知資訊，Clopidogrel 屬於 P2Y12 受體拮抗型抗血小板藥物，其在動脈血栓性疾病（冠心症、缺血性中風）的療效已被證實。

偏頭痛，特別是伴先兆的偏頭痛，與卵圓孔未閉 (PFO) 或其他右向左分流有關。目前的假說是血小板活化與反常栓塞（微栓子）或血小板釋放血清素，可能誘發先兆。若以 P2Y12 阻斷來降低血小板聚集，理論上可減少這些誘因。動物模型研究也顯示 P2Y12 受體參與偏頭痛相關的疼痛與微膠細胞活化。

不過需注意，現有證據主要來自合併 PFO/分流的族群，並不代表適用於所有偏頭痛患者。多項大型試驗比較的是 PFO 關閉術或抗凝血藥，並非 Clopidogrel 單獨療效。

<!-- review:begin hk-wording-20261124-clopidogrel-1 -->

> **查核更正（2026-11-24）**：原文為「並不代表對所有偏頭痛患者有效。」。措辭調整：原句的「有效」指療效，不是許可證狀態；改寫成同義說法，避免讀成「全部許可證有效」。意思不變，模型預測與證據等級不動。依據：[HkTxGNN 許可證事實層（衞生署藥劑製品註冊名單 DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-wording-20261124-clopidogrel-1 -->

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00799045](https://clinicaltrials.gov/study/NCT00799045) | Phase 4 | 完成 | 220 | CANOA：ASD 關閉術後在阿斯匹靈上加用 Clopidogrel，預防新發偏頭痛 |
| [NCT05546320](https://clinicaltrials.gov/study/NCT05546320) | Phase 2 | 完成 | 1000 | COMPETE：比較抗凝血、抗血小板與偏頭痛藥物於 PFO 偏頭痛的效果 |
| [NCT02938182](https://clinicaltrials.gov/study/NCT02938182) | Phase 4 | 狀態未知 | 50 | Clopidogrel 用於合併右向左分流偏頭痛的預防效果 |
| [NCT04946734](https://clinicaltrials.gov/study/NCT04946734) | Phase 3 | 進行中（不再招募） | 440 | SPRING：PFO 關閉術 vs 藥物治療；Clopidogrel 非受試介入（間接證據） |
| [NCT00562289](https://clinicaltrials.gov/study/NCT00562289) | Phase 3 | 完成 | 664 | CLOSE：PFO 關閉 vs 抗凝血 vs 抗血小板，預防中風復發；偏頭痛非主要終點（間接證據） |
| [NCT04100135](https://clinicaltrials.gov/study/NCT04100135) | 不適用 | 提前終止 | 7 | GORE 封堵器用於偏頭痛的器械研究，無藥物證據 |

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [42526943](https://pubmed.ncbi.nlm.nih.gov/42526943/) | 2026 | RCT | BMJ | 多中心、開放標籤、活性對照試驗，評估抗血栓治療於 PFO 偏頭痛的療效與安全性 |
| [32965476](https://pubmed.ncbi.nlm.nih.gov/32965476/) | 2021 | RCT | JAMA Cardiology | CANOA 一年結果：ASD 關閉術後 Clopidogrel 加阿斯匹靈之長期追蹤 |
| [26551304](https://pubmed.ncbi.nlm.nih.gov/26551304/) | 2015 | RCT | JAMA | CANOA 主要結果：加用 Clopidogrel 三個月與新發偏頭痛發作有關 |
| [24836213](https://pubmed.ncbi.nlm.nih.gov/24836213/) | 2014 | RCT | Cephalalgia | Clopidogrel 預防偏頭痛的先導隨機對照試驗 |
| [39989443](https://pubmed.ncbi.nlm.nih.gov/39989443/) | 2025 | 系統性回顧 | Headache | 評估抗血栓藥物於偏頭痛預防的角色 |
| [40144614](https://pubmed.ncbi.nlm.nih.gov/40144614/) | 2025 | 系統性回顧 | Indian J Thorac Cardiovasc Surg | 經導管 ASD 關閉術後新發頭痛的發生率與處置 |
| [32848048](https://pubmed.ncbi.nlm.nih.gov/32848048/) | 2020 | 世代研究 | J Investig Med | 難治性偏頭痛合併 PFO 者，加用 Clopidogrel 作為輔助預防 |
| [16103551](https://pubmed.ncbi.nlm.nih.gov/16103551/) | 2005 | 世代研究 | Heart | PFO/ASD 關閉術後使用 Clopidogrel 可減少有先兆偏頭痛 |
| [24770421](https://pubmed.ncbi.nlm.nih.gov/24770421/) | 2014 | 回顧性研究 | Cephalalgia | Clopidogrel 作為右向左分流偏頭痛患者的主要治療 |
| [34363208](https://pubmed.ncbi.nlm.nih.gov/34363208/) | 2021 | 前臨床 | Br J Pharmacol | 硝酸甘油誘發偏頭痛小鼠模型中，P2Y12 受體參與其中 |

---

<!-- review:begin hk-lt-20261225-clopidogrel-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Clopidogrel 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00153062](https://clinicaltrials.gov/study/NCT00153062) | PRoFESS - Prevention Regimen For Effectively Avoiding Second Strokes | Phase 4 | Completed | 20332 | 9.159.2713 Boehringer Ingelheim Investigational Site · 9.159.2714 Boehringer Ingelheim Investigational Site | 2003-08 |
| [NCT00130039](https://clinicaltrials.gov/study/NCT00130039) | Trial of Cilostazol in Symptomatic Intracranial Arterial Stenosis II | Phase 4 | Completed | 457 | Prince of Wales Hospital · Queen Mary Hospital | 2005-08 – 2009-01 |
| [NCT01994941](https://clinicaltrials.gov/study/NCT01994941) | Genotype Guided Versus Conventional Approach in Selection of Oral P2Y12 Receptor Blocker in Chinese Patients Suffering From Acute Coronary Syndrome | Phase 4 | Completed | 133 | Department of Medicine, the University of Hong Kong, Queen Mary Hospital, Hospital Authority | 2013-08 – 2015-08 |
| [NCT00391872](https://clinicaltrials.gov/study/NCT00391872) | A Comparison of Ticagrelor (AZD6140) and Clopidogrel in Patients With Acute Coronary Syndrome | Phase 3 | Completed | 18624 | Research Site | 2006-10 – 2009-03 |
| [NCT00050817](https://clinicaltrials.gov/study/NCT00050817) | Clopidogrel for High Atherothrombotic Risk and Ischemic Stabilization, Management and Avoidance (CHARISMA) | Phase 3 | Completed | 15603 | Sanofi-aventis Administrative Office | 2002-10 – 2005-08 |
| [NCT00249873](https://clinicaltrials.gov/study/NCT00249873) | Atrial Fibrillation Clopidogrel Trial With Irbesartan for Prevention of Vascular Events (ACTIVE A) | Phase 3 | Completed | 7554 | Sanofi-Aventis Administrative Office | 2003-06 – 2009-03 |
| [NCT00243178](https://clinicaltrials.gov/study/NCT00243178) | Atrial Fibrillation Clopidogrel Trial With Irbesartan for Prevention of Vascular Events (ACTIVE W) | Phase 3 | Terminated | 6706 | Sanofi-Aventis Administrative Office | 2003-07 – 2005-09 |
| [NCT02164864](https://clinicaltrials.gov/study/NCT02164864) | Evaluation of Dual Therapy With Dabigatran vs. Triple Therapy With Warfarin in Patients With AF That Undergo a PCI With Stenting (REDUAL-PCI) | Phase 3 | Completed | 2725 | Prince of Wales Hosp, Dept of Med & Therapeutics · Princess Margaret Hospital · Queen Elizabeth Hospital，另有 1 間 | 2014-07-22 – 2017-06-05 |
| [NCT00396877](https://clinicaltrials.gov/study/NCT00396877) | Efficacy And Safety Of Clopidogrel In Neonates /Infants With Systemic To Pulmonary Artery Shunt Palliation | Phase 3 | Completed | 906 | Sanofi-Aventis Administrative Office | 2006-11 – 2010-02 |
| [NCT03766581](https://clinicaltrials.gov/study/NCT03766581) | A Study on BMS-986177 for the Prevention of a Stroke in Patients Receiving Aspirin and Clopidogrel | Phase 2 | Completed | 2366 | Local Institution | 2019-01-27 – 2022-03-31 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 10 項，表中列出 10 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-clopidogrel-1 -->

## 香港上市資訊

香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表，以下列出部分主要許可證（許可證資料中未載明劑型與核准適應症文字）：

<!-- review:begin hk-lic-20261117-clopidogrel-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 20 張有效許可證，以下列出 5 張主要許可證」。已更正：HK-60493 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證包括單一成分與複方製劑，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-clopidogrel-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-43787 | PLAVIX TAB 75MG | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-57453 | PLAVIX TAB 300MG | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-58540 | CLOPIDOGREL SANDOZ TAB 75MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-56147 | APO-CLOPIDOGREL TAB 75MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-57069 | CLOPIVID TAB 75MG | 單一成分 | HOVID LIMITED | 有效 |

上表列出其中 5 張（共 27 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-clopidogrel-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Clopidogrel 在資料中有 27 項註冊，其中 26 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | clopidogrel (as bisulfate) | 24 |
| 有效成分組合（註冊名單原文） | aspirin; clopidogrel (as bisulfate) | 1 |
| 有效成分組合（註冊名單原文） | clopidogrel (as napadisilate) | 1 |
| 註冊證持有商 | SANOFI HONG KONG LIMITED | 3 |
| 註冊證持有商 | TRENTON-BOMA LTD | 2 |
| 註冊證持有商 | CHARIOT PHARMA LIMITED | 1 |
| 註冊證持有商 | DELTAPHARM LIMITED | 1 |
| 註冊證持有商 | VIEWBEST HOLDINGS LIMITED | 1 |
| 註冊證持有商 | 其餘 18 項 | 18 |
| 製劑類別 | 單一成分 | 25 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 26 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-clopidogrel-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**：急性肝衰竭、肝炎、凝血疾病、外傷／損傷、血栓性血小板減少性紫斑症、活動性消化性潰瘍、顱內出血。（此為知識圖譜關聯，非仿單原文。）
- **藥物交互作用**：資料庫共記錄 100 項，主要包括：
  - **重大 (Major)**：Omeprazole、Esomeprazole、Rabeprazole（質子幫浦抑制劑，可能影響 Clopidogrel 活化）、Pioglitazone、Loperamide、Repaglinide
  - **中度 (Moderate)**：Acetylsalicylic acid（阿斯匹靈，出血風險）、Morphine、Bupropion、Cimetidine、Clarithromycin、Lansoprazole、Pantoprazole 等
- **文獻提示的風險**：與 NSAID 併用可能增加出血（含顱內出血）風險，且有 Clopidogrel 相關炎症性關節炎的個案報告。

其餘警語與禁忌的仿單資料尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 偏頭痛（特別是合併 PFO/右向左分流者）已有隨機對照試驗（CANOA、先導 RCT、COMPETE、BMJ 2026 試驗）與系統性回顧，證據等級為 L2，但尚未確立 Clopidogrel 單獨使用的穩定療效。
- 這是抗血栓藥用於偏頭痛的預防，使用族群需限縮，並須權衡出血風險。

**若要推進需要：**
- 取得 COMPETE／BMJ 2026 試驗的完整結果，確認 Clopidogrel 單獨的療效與安全性訊號
- 取得香港仿單的警語、禁忌與核准適應症
- 補充 DrugBank 作用機轉資料
- 界定目標族群（如合併 PFO 的難治性有先兆偏頭痛），並建立出血風險與 PPI/NSAID 交互作用的監測計畫

**其他預測適應症（暫不建議推進，Hold）：**
- **伴腦幹先兆偏頭痛**（L3）：證據針對一般有先兆偏頭痛，無該亞型的試驗，建議視為研究問題。
- **骨關節炎**（L4）：僅有的觀察性研究顯示 Ticagrelor 風險較低，Clopidogrel 是對照藥，無支持證據。
- **類風濕性關節炎**（L4）：文獻多為 Clopidogrel 相關關節炎與內皮功能惡化的個案，提示可能有害。
- **肌腱炎、纖維性肌炎、特發性肉芽腫性肌炎、骨關節炎易感性**（L5）：僅有模型預測，缺乏有意義的臨床或機轉證據。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 20 張有效許可證，以下列出 5 張主要許可證」→「香港含本藥成分的許可證包括單一成分與複方製劑，張數與有效張數」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Plavix (clopidogrel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de8b0b67-eb25-4684-83b5-7ad785314227) |
| 2026-11-24 | 措辭調整（意思不變） | 更正 | [HkTxGNN 許可證事實層（衞生署藥劑製品註冊名單 DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 26 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 10 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

