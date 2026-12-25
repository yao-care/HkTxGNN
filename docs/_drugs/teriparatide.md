---
layout: default
title: Teriparatide
parent: 僅模型預測 (L5)
nav_order: 865
evidence_level: L5
indication_count: 9
monitor_inn: "TERIPARATIDE"
predicted_indications: ["duodenal ulcer (disease)", "non-syndromic esophageal malformation", "duodenal obstruction", "duodenogastric reflux", "esophageal disease", "Worth syndrome", "autosomal dominant neovascular inflammatory vitreoretinopathy", "succinyl-CoA:3-ketoacid CoA transferase deficiency", "amenorrhea (disease)"]
last_modified_at: 2026-11-24
description: "Teriparatide：預測新適應症為十二指腸潰瘍 (Duodenal Ulcer)（證據等級 L5）。原適應症：知識圖譜中記錄的關聯為停經後骨質疏鬆症、骨質疏鬆症"
---

# Teriparatide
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

## Teriparatide：從骨質疏鬆症到十二指腸潰瘍 (Duodenal Ulcer)
{: .text-alpha }

## 一句話總結

Teriparatide（PTH 1-34）是副甲狀腺素的重組片段，在知識圖譜中記錄的原適應症為停經後骨質疏鬆症與骨質疏鬆症。
TxGNN 模型對**十二指腸潰瘍 (Duodenal Ulcer)** 給出最高預測分數，但目前**沒有任何臨床試驗與文獻**直接支持這個方向，僅屬模型預測（證據等級 L5）。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜中記錄的關聯為停經後骨質疏鬆症、骨質疏鬆症（香港許可證資料中未載明核准適應症文字） |
| 預測新適應症 | 十二指腸潰瘍 (Duodenal Ulcer) |
| TxGNN 預測分數 | 0.9986 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Teriparatide 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「內源性 84 個胺基酸的副甲狀腺素（PTH）是骨骼及腎臟中鈣與磷酸鹽代謝的主要調節因子。PTH 的生理作用包括調節骨骼代謝、腎小管對鈣與磷酸鹽的再吸收，以及腸道對鈣的吸收。[…] PTH 與 teriparatide 的生物作用是透過與特定高親和力細胞表面受體結合而介導。」英文原文："Endogenous 84-amino acid parathyroid hormone (PTH) is the primary regulator of calcium and phosphate metabolism in bone and kidney. Physiological actions of PTH include regulation of bone metabolism, renal tubular reabsorption of calcium and phosphate, and intestinal calcium absorption. […] The biological actions of PTH and teriparatide are mediated through binding to specific high-affinity cell-surface receptors."（[DailyMed: Bonsity (teriparatide) prescribing information, Alvogen Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d0c89a2-3849-adf6-007d-aeca21cf417c)，版本日期 2026-08-31；查閱日期 2026-11-19）。根據藥理資料，teriparatide 是人類 PTH 1-34 肽段，作用於 PTH1 受體（PTH1R），也可結合 PTH2 受體，臨床上用於骨折高風險的骨質疏鬆症患者，促進成骨細胞介導的骨形成。

骨質疏鬆症與十二指腸潰瘍屬於不同器官系統的疾病。目前沒有已識別的合理機轉，能將 PTH1R 活化與骨合成作用連結到十二指腸黏膜潰瘍。此高分來自 TxGNN 模型（深度學習），可能反映模型在相關疾病之間學到的相似性，而非生物學證據，應審慎看待。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無針對十二指腸潰瘍的相關文獻。

<!-- review:begin hk-lt-20261225-teriparatide-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Teriparatide 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01343004](https://clinicaltrials.gov/study/NCT01343004) | Study to Evaluate the Safety and Efficacy of BA058 (Abaloparatide) for Prevention of Fracture in Postmenopausal Women | Phase 3 | Completed | 2463 | Hong Kong | 2011-04 – 2014-10 |
| [NCT01473589](https://clinicaltrials.gov/study/NCT01473589) | Effect of Teriparatide on Hip Fracture Healing | Phase 3 | Completed | 122 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2012-02 – 2013-12 |
| [NCT00471237](https://clinicaltrials.gov/study/NCT00471237) | A Phase II Study Evaluating SB-751689 in Post-Menopausal Women With Osteoporosis. | Phase 2 | Terminated | 564 | GSK Investigational Site | 2007-05-14 – 2008-12-26 |
| [NCT03770338](https://clinicaltrials.gov/study/NCT03770338) | Preoperative Teriparatide Use on Insertional Torque of Pedicle Screws for Lumbar Fusion Surgery | N/A | Active Not Recruiting | 192 | Jason Pui Yin Cheung · Duchess of Kent Children's Hospital · Queen Mary Hospital | 2019-03-01 – 2027-06-30 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-teriparatide-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-59594 | FORTEO PRE-FILLED PEN FOR INJ 20MCG/80MCL | 單一成分 | ELI LILLY ASIA, INC. | 有效 |
| HK-68098 | TERIPARATIDE TEVA SOLUTION FOR INJECTION IN PRE-FILLED PEN 20MCG/80MCL | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-teriparatide-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Teriparatide 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | teriparatide | 1 |
| 有效成分組合（註冊名單原文） | teriparatide (as acetate) | 1 |
| 註冊證持有商 | ELI LILLY ASIA, INC. | 1 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-teriparatide-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單內容）**：低血壓疾病、高鈣血症、腎鈣質沉著症、磷代謝疾病、骨肉瘤、骨 Paget 氏病、幼年型 Paget 氏病、骨軟化症、佝僂病、泌尿道結石、腎性骨營養不良、纖維性骨炎、副甲狀腺機能亢進。
- **藥物交互作用**（共 8 筆，含 2 筆藥理標靶資料）：
  - 中度：Calcitriol（外用）、Calcipotriol（外用）、Digoxin、Digitoxin
  - 輕度：Hydrochlorothiazide、Furosemide
- 相關文獻提及 teriparatide 治療期間有鈣質沉著症（calcinosis cutis）惡化的個案報告，以及骨質疏鬆症藥物的不良事件回顧（含骨肉瘤等）。

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 十二指腸潰瘍的預測僅來自模型分數，沒有臨床試驗或文獻，也找不到合理的作用機轉，屬於 L5。
- 同批預測中，閉經（amenorrhea）相關的骨密度議題雖有間接文獻脈絡，但那是針對閉經引起的骨流失，並非直接治療該疾病，且尚缺乏試驗資料。

**若要推進需要：**
- 補齊作用機轉資料，評估 PTH1R 訊號與消化道黏膜之間是否存在生物學關聯
- 取得香港仿單中的核准適應症、警語與禁忌
- 先做系統性文獻檢索與前臨床研究，確認是否有任何支持十二指腸潰瘍的證據
- 若有進一步研究，需評估已知安全性風險（如骨肉瘤相關警語、高鈣血症）是否影響使用族群

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Bonsity (teriparatide) prescribing information, Alvogen Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d0c89a2-3849-adf6-007d-aeca21cf417c) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

