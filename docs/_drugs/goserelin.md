---
layout: default
title: Goserelin
parent: 高證據等級 (L1-L2)
nav_order: 426
evidence_level: L2
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "GOSERELIN"
predicted_indications: ["amenorrhea (disease)", "renal hypoplasia (disease)", "renal hypoplasia, bilateral"]
description: "Goserelin：預測新適應症為Amenorrhea (disease)（證據等級 L2）。香港藥劑製品註冊：4 張（有效 4 張）"
---

# Goserelin
{: .fs-9 }

證據等級: **L2** | 預測適應症: **3** 個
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

## Goserelin: Amenorrhea (disease)
{: .text-alpha }

## 一句話總結

Goserelin 是一種 GnRH 促效劑，原本用於子宮內膜異位症的治療。
TxGNN 模型預測它可能對**閉經 (Amenorrhea)** 有效，但目前僅有 **1 個間接相關的臨床試驗**和 **15 篇文獻**，且閉經多被視為藥物的藥理作用，而非獨立待治療的疾病，因此這個預測是否算真正的再利用仍有疑問。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Amenorrhea (disease) |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L2（上限；唯一的 Phase 3 試驗為間接證據且狀態未知，實際直接證據偏弱） |
| 香港上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效 4 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Goserelin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「ZOLADEX 是 GnRH 的合成十肽類似物。以生物可降解劑型投予時，ZOLADEX 可作為腦下垂體促性腺激素分泌的抑制劑。在動物及體外研究中，投予 goserelin 可使具荷爾蒙敏感性的二甲基苯蒽（DMBA）誘發之大鼠乳腺腫瘤及 Dunning R3327 前列腺腫瘤消退或生長受到抑制。」英文原文："ZOLADEX is a synthetic decapeptide analogue of GnRH. ZOLADEX acts as an inhibitor of pituitary gonadotropin secretion when administered in the biodegradable formulation. In animal and in vitro studies, administration of goserelin resulted in the regression or inhibition of growth of the hormonally sensitive dimethylbenzanthracene (DMBA)-induced rat mammary tumor and Dunning R3327 prostate tumor."（[DailyMed: Zoladex (goserelin) prescribing information, TerSera Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=294b168b-6e5f-4db9-bf70-d599271458b3)，版本日期 2026-03-24；查閱日期 2026-11-19）。根據藥物類別，Goserelin 是 GnRH 促效劑。持續給藥會使腦下垂體的 GnRH 受體去敏感化，抑制 LH/FSH 分泌及卵巢雌二醇生成，造成可逆的低雌激素狀態，進而導致閉經。

這個效果與它在子宮內膜異位症的作用機制相同：抑制雌激素以縮減異位內膜病灶。因此「閉經」在藥理上是可預期的結果，也是治療的副產物，並不是另一個獨立的治療標的。

文獻中，閉經大多出現在兩種脈絡：乳癌的卵巢抑制治療，以及化療相關的閉經或卵巢保護。把閉經當成一種要治療的疾病，並沒有明確支持。TxGNN 模型（深度學習）的高分可能反映模型學到的相關疾病之間的相似性，而非生物學證據，應謹慎解讀。

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT02132390](https://clinicaltrials.gov/study/NCT02132390) | Phase 3 | 未知 | 300 | 停經前荷爾蒙受體陽性乳癌患者（伴或不伴化療引起的閉經），比較輔助 toremifene 加或不加 goserelin。屬乳癌試驗，僅間接相關，無可依賴的結果 |

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [12488406](https://pubmed.ncbi.nlm.nih.gov/12488406/) | 2002 | RCT | J Clin Oncol | 停經前淋巴結陽性乳癌，比較 goserelin 與 CMF 化療作為輔助治療 |
| [14679153](https://pubmed.ncbi.nlm.nih.gov/14679153/) | 2003 | RCT | J Natl Cancer Inst | 淋巴結陰性乳癌，比較化療後接 goserelin 與單一治療 |
| [17159194](https://pubmed.ncbi.nlm.nih.gov/17159194/) | 2007 | RCT（次要分析） | J Clin Oncol | 比較化療、goserelin 及其序貫組合對閉經、熱潮紅與生活品質的影響 |
| [8513962](https://pubmed.ncbi.nlm.nih.gov/8513962/) | 1993 | RCT | Fertil Steril | 比較 goserelin 與低劑量口服避孕藥對子宮內膜異位症骨盆疼痛的療效 |
| [28472240](https://pubmed.ncbi.nlm.nih.gov/28472240/) | 2017 | 統合分析 | Ann Oncol | OPTION 試驗：化療期間使用 GnRH 促效劑是否降低早發性卵巢功能不全風險 |
| [25187267](https://pubmed.ncbi.nlm.nih.gov/25187267/) | 2015 | 世代研究 | Cancer Res Treat | 未發生化療引起閉經的 II/III 期患者，以 goserelin 卵巢切除可改善存活 |
| [26951320](https://pubmed.ncbi.nlm.nih.gov/26951320/) | 2016 | 臨床研究 | J Clin Oncol | 卵巢抑制治療期間是否需要監測雌二醇 |
| [1533675](https://pubmed.ncbi.nlm.nih.gov/1533675/) | 1992 | Review | J R Army Med Corps | 以 goserelin 等方式誘導閉經，討論於女性軍人的應用 |
| [12353820](https://pubmed.ncbi.nlm.nih.gov/12353820/) | 2002 | Review | Breast Cancer Res Treat | LHRH 促效劑在早期乳癌中可逆性卵巢抑制的效益 |
| [12734855](https://pubmed.ncbi.nlm.nih.gov/12734855/) | 2003 | Review | Br J Surg | 停經前及更年期前乳癌輔助治療的卵巢抑制方式 |

---

<!-- review:begin hk-lt-20261225-goserelin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Goserelin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT05161195](https://clinicaltrials.gov/study/NCT05161195) | Roll-over Study to Allow Continued Access to Ribociclib | Phase 4 | Active Not Recruiting | 134 | Novartis Investigative Site | 2022-07-07 – 2030-08-14 |
| [NCT02941926](https://clinicaltrials.gov/study/NCT02941926) | Study to Assess the Safety and Efficacy of Ribociclib (LEE011) in Combination With Letrozole for the Treatment of Men and Pre/Postmenopausal Women Wit… | Phase 3 | Completed | 3246 | Novartis Investigative Site | 2016-11-30 – 2022-11-09 |
| [NCT05827081](https://clinicaltrials.gov/study/NCT05827081) | Phase IIIb Study of Ribociclib + ET in Early Breast Cancer | Phase 3 | Active Not Recruiting | 1466 | Novartis Investigative Site | 2024-02-28 – 2030-09-20 |
| [NCT02278120](https://clinicaltrials.gov/study/NCT02278120) | Study of Efficacy and Safety in Premenopausal Women With Hormone Receptor Positive, HER2-negative Advanced Breast Cancer | Phase 3 | Completed | 672 | Novartis Investigative Site | 2014-11-20 – 2023-04-20 |
| [NCT02333370](https://clinicaltrials.gov/study/NCT02333370) | A Phase Ib Dose Escalation Study of the Combination of LEE011 With Letrozole and Dose Expansion of LEE011 With Hormonal Therapy for the Treatment of P… | Phase 1 | Completed | 88 | Novartis Investigative Site | 2015-02-04 – 2022-09-29 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 5 項，表中列出 5 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-goserelin-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-42691 | ZOLADEX LA DEPOT INJ 10.8MG | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |
| HK-65753 | GOSERELIN ALVOGEN IMPLANT IN A PREFILLED SYRINGE 10.8MG | 單一成分 | LOTUS PHARMACEUTICAL HK LIMITED | 有效 |
| HK-31178 | ZOLADEX DEPOT INJ 3.6MG | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |
| HK-65754 | GOSERELIN ALVOGEN IMPLANT IN A PREFILLED SYRINGE 3.6MG | 單一成分 | LOTUS PHARMACEUTICAL HK LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-goserelin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Goserelin 在資料中有 4 項註冊，其中 4 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | goserelin (as acetate) | 4 |
| 註冊證持有商 | ASTRAZENECA HONG KONG LIMITED | 2 |
| 註冊證持有商 | LOTUS PHARMACEUTICAL HK LIMITED | 2 |
| 製劑類別 | 單一成分 | 4 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 4 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-goserelin-1 -->

## 安全性考量

- **知識圖譜標示的禁忌相關疾病**（非仿單文字，僅供參考）：高血壓、高血糖、糖尿病、糖尿病酮酸中毒、高鈣血症、腎鈣質沉著症、磷代謝疾病、肥胖、單基因肥胖、泌尿道阻塞。
- **藥物交互作用**：資料庫共記錄 100 筆，已列出的項目多為中度。
  - 重度：Dolasetron
  - 中度：降血糖藥物（如 Acarbose、Metformin、Glimepiride、Chlorpropamide、Dapagliflozin、Canagliflozin、Empagliflozin、Alogliptin、Linagliptin、Saxagliptin、Albiglutide、Dulaglutide）、Clarithromycin、Famotidine、Loperamide、Palonosetron，以及 Bisacodyl 等腸道製劑

仿單的警語與禁忌資料尚未取得，完整安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 閉經是 Goserelin 抑制性腺軸的預期藥理效果，與原適應症為同一機轉，文獻也多將其視為治療的結果而非待治療的疾病。唯一的 Phase 3 試驗是乳癌試驗，狀態未知，只提供間接支持。
- 即使 TxGNN 分數很高，是否能視為有意義的再利用適應症仍有疑問。

**若要推進需要：**
- 釐清臨床上「閉經」要治療的具體情境（例如：誘導閉經以控制月經出血、化療期間卵巢保護），並重新定義適應症。
- 取得詳細的作用機轉資料（MOA）。
- 取得香港仿單的警語與禁忌資料，完成安全性篩選。
- 針對重新定義後的情境，尋找直接的 RCT 證據。

---

**附註：**排名第 2、3 的預測（腎發育不全、雙側腎發育不全）雖然分數約 0.9906，但沒有臨床試驗或文獻，機轉上也看不出關聯，分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據，證據等級為 L5，建議 Hold。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Zoladex (goserelin) prescribing information, TerSera Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=294b168b-6e5f-4db9-bf70-d599271458b3) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 4 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 5 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

