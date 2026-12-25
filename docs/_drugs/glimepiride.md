---
layout: default
title: Glimepiride
parent: 僅模型預測 (L5)
nav_order: 417
evidence_level: L5
indication_count: 9
monitor_inn: "GLIMEPIRIDE"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
last_modified_at: 2026-11-24
description: "Glimepiride：預測新適應症為局部僵直肢症候群 (Focal Stiff Limb Syndrome)（證據等級 L5）。原適應症：第二型糖尿病"
---

# Glimepiride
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

## Glimepiride：從第二型糖尿病到局部僵直肢症候群
{: .text-alpha }

## 一句話總結

Glimepiride 是一種磺醯脲類（sulfonylurea）降血糖藥，知識圖譜中記錄其用於第二型糖尿病。
TxGNN 模型預測它可能對**局部僵直肢症候群 (Focal Stiff Limb Syndrome)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅為模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 第二型糖尿病（知識圖譜記錄；香港許可證資料未載明核准適應症文字） |
| 預測新適應症 | 局部僵直肢症候群 (Focal Stiff Limb Syndrome) |
| TxGNN 預測分數 | 0.9975 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 19 張／共 19 張） |
| 許可證數 | 19 張（有效 19 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Glimepiride 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Glimepiride主要透過刺激胰臟β細胞釋放胰島素而降低血糖。磺醯脲類藥物與胰臟β細胞質膜上的磺醯脲受體結合，導致ATP敏感性鉀通道關閉，從而刺激胰島素釋放。」英文原文："Glimepiride primarily lowers blood glucose by stimulating the release of insulin from pancreatic beta cells. Sulfonylureas bind to the sulfonylurea receptor in the pancreatic beta-cell plasma membrane, leading to closure of the ATP-sensitive potassium channel, thereby stimulating the release of insulin."（[DailyMed: Glimepiride 3 Mg (glimepiride) prescribing information, Lifsa Drugs LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51157849-7990-4a8b-ae50-eda1baf93cfa)，版本日期 2024-08-20；查閱日期 2026-11-19）。就一般藥理知識而言，Glimepiride 屬磺醯脲類，作用是關閉胰臟 β 細胞的 K-ATP 通道，促進胰島素分泌。

局部僵直肢症候群是一種與 GABA 神經傳導及抗 GAD（麩胺酸脫羧酶）抗體相關的自體免疫或神經性僵硬疾病。可能的間接關聯是此類疾病與糖尿病在自體免疫方面有重疊，這可能是 TxGNN 模型（深度學習）給出高分的原因，反映的是模型從相關疾病間學到的相似性，而非生物學證據。但這個推論只是推測，磺醯脲類並無已知作用於此疾病的神經機轉。

整體而言，0.9975 的高分僅是 TxGNN 模型（深度學習）的運算結果，可能反映模型從相關疾病間學到的相似性，並未獲得任何試驗或文獻佐證，不能視為療效證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

<!-- review:begin hk-lt-20261225-glimepiride-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Glimepiride 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01243424](https://clinicaltrials.gov/study/NCT01243424) | CAROLINA: Cardiovascular Outcome Study of Linagliptin Versus Glimepiride in Patients With Type 2 Diabetes | Phase 3 | Completed | 6103 | Alice Ho Miu Ling Nethersole Hospital · Prince of Wales Hospital · Queen Mary Hospital | 2010-11-11 – 2018-08-21 |
| [NCT01481116](https://clinicaltrials.gov/study/NCT01481116) | Efficacy and Safety of TAK-875 Compared to Glimepiride When Used With Metformin in Participants With Type 2 Diabetes | Phase 3 | Terminated | 2454 | Hong Kong · New Territories | 2012-01 – 2014-04 |
| [NCT00622284](https://clinicaltrials.gov/study/NCT00622284) | Efficacy and Safety of BI 1356 in Combination With Metformin in Patients With Type 2 Diabetes | Phase 3 | Completed | 1560 | 1218.20.85201 Boehringer Ingelheim Investigational Site · 1218.20.85202 Boehringer Ingelheim Investigational Site · 1218.20.85204 Boehringer Ingelheim Investigational Site | 2008-02 |
| [NCT01167881](https://clinicaltrials.gov/study/NCT01167881) | Efficacy and Safety of Empagliflozin (BI 10773) With Metformin in Patients With Type 2 Diabetes | Phase 3 | Completed | 1549 | 1245.28.85201 Boehringer Ingelheim Investigational Site · 1245.28.85207 Boehringer Ingelheim Investigational Site · 1245.28.85202 Boehringer Ingelheim Investigational Site | 2010-08 – 2015-08 |
| [NCT00838903](https://clinicaltrials.gov/study/NCT00838903) | Efficacy and Safety of Albiglutide in Treatment of Type 2 Diabetes | Phase 3 | Completed | 1049 | GSK Investigational Site | 2009-02 – 2013-04 |
| [NCT00839527](https://clinicaltrials.gov/study/NCT00839527) | A Study to Determine the Safety and Efficacy of Albiglutide in Subjects With Type 2 Diabetes | Phase 3 | Completed | 685 | GSK Investigational Site | 2009-02 – 2013-04 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 6 項，表中列出 6 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-glimepiride-1 -->

## 香港上市資訊

香港含本藥成分的許可證皆為單一成分（張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表），以下列出部分主要許可證（核准適應症文字在本次整理的資料中未載明）：

<!-- review:begin hk-lic-20261201s-glimepiride-1 -->

> **查核更正（2026-12-01）**：原文為「香港共有 19 張有效的單一成分許可證，以下列出 5 張主要許可證（核准適應症文字在本次整理的資料中未載明）：」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-glimepiride-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-42323 | AMARYL TAB 2MG | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-42325 | AMARYL TAB 4MG | 單一成分 | SANOFI HONG KONG LIMITED | 有效 |
| HK-62478 | LIMERAL TABLETS 4MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-62479 | LIMERAL TABLETS 2MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-57874 | GLIMEPIRIDE SANDOZ TAB 4MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 19 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-glimepiride-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Glimepiride 在資料中有 19 項註冊，其中 19 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | glimepiride | 19 |
| 註冊證持有商 | HIND WING CO LTD | 3 |
| 註冊證持有商 | SANOFI HONG KONG LIMITED | 2 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 2 |
| 註冊證持有商 | SYNCO (H.K.) LIMITED | 2 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 2 |
| 註冊證持有商 | 其餘 7 項 | 8 |
| 製劑類別 | 單一成分 | 19 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 19 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-glimepiride-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單內容）**：腎臟疾病、肝臟疾病、膽囊疾病、充血性心衰竭、腦下垂體功能不全（含多種先天性與後天性型態）、低促性腺素性性腺功能低下、卡爾曼氏症候群、希恩症候群、胸腺疾病、骨質疏鬆（含停經後骨質疏鬆）、感染性疾病。
- **藥物交互作用**：共查得 100 筆，以下為部分範例。
  - 中度：Phenylephrine、Acebutolol、Acetazolamide、Famotidine、Ranitidine、Acitretin、Formoterol、Pseudoephedrine、Ketorolac、Epinephrine、Ibuprofen、Ethinylestradiol、Hydrocortisone、Albiglutide、Salbutamol、Ethanol、Nitazoxanide、Hydrochlorothiazide
  - 輕微：Hydrocortisone（外用）、Alclometasone（外用）

完整警語與禁忌症請參考原廠仿單。

---

## 其他排名較前的預測（皆為 L5、Hold）

| 預測疾病 | TxGNN 分數 | 備註 |
|---------|-----------|------|
| 典型僵人症候群 | 0.9975 | 與抗 GAD65 自體免疫及第一型糖尿病共病有關，磺醯脲類無已知相關神經機轉 |
| 骨發育不良 (Opsismodysplasia) | 0.9974 | 與 INPPL1 突變及胰島素訊號有概念上的關聯，純屬假設 |
| 硫胺素反應性功能障礙症候群 | 0.9973 | 患者常併發糖尿病，即使有益也僅限血糖控制 |
| 局部性脂肪失養症（多種類型） | 0.9956–0.9962 | 僅為 TxGNN 模型學到的疾病相近性，無藥理依據 |
| 胰臟發育不全 | 0.9955 | 此病缺乏 β 細胞，Glimepiride 作用機轉上不合理；唯一檢索到的文獻（PMID 12720536）為胰島素瘤內視鏡超音波影像研究，與本藥及此疾病治療無關 |

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自 TxGNN 模型（深度學習），可能反映模型從相關疾病間學到的相似性，不是生物學證據；沒有任何直接研究該疾病的臨床試驗或文獻，證據等級為 L5。
- 磺醯脲類促進胰島素分泌的機轉與僵直肢症候群的神經免疫病理之間，沒有支持的機轉連結。

**若要推進需要：**
- 補充詳細的作用機轉資料與機轉層面的分析
- 取得香港原廠仿單的警語、禁忌症與核准適應症
- 搜尋是否有 Glimepiride 或磺醯脲類用於僵人症候群譜系疾病的病例報告或前臨床研究
- 在有任何直接證據之前，不建議進入臨床評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Glimepiride 3 Mg (glimepiride) prescribing information, Lifsa Drugs LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51157849-7990-4a8b-ae50-eda1baf93cfa) |
| 2026-12-01 | 「19 張有效單一成分，列 5 張」→「皆為單一成分」＋指向表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 19 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 6 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

