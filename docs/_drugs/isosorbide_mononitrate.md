---
layout: default
title: Isosorbide Mononitrate
parent: 僅模型預測 (L5)
nav_order: 490
evidence_level: L5
indication_count: 10
monitor_inn: "ISOSORBIDE MONONITRATE"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "alopecia", "isolated genetic hair shaft abnormality", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "pulmonary arterial hypertension"]
last_modified_at: 2026-11-24
description: "Isosorbide Mononitrate：預測新適應症為毛髮過多症（證據等級 L5）。原適應症：本報告所整理的資料中，香港許可證未載明核准適應症文字"
---

# Isosorbide Mononitrate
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

## Isosorbide Mononitrate：從香港已登記用途到毛髮過多症
{: .text-alpha }

## 一句話總結

Isosorbide Mononitrate（單硝酸異山梨醇）是一種一氧化氮（NO）供體，屬於硝酸酯類血管擴張劑。
TxGNN 模型預測它可能對**毛髮過多 (Hypertrichosis)** 有效，但這個預測目前**沒有任何臨床試驗或文獻支持**，屬於純模型預測。
在本報告所列的預測項目中，證據相對最多的是肺動脈高壓，也僅有間接文獻。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本報告所整理的資料中，香港許可證未載明核准適應症文字 |
| 預測新適應症 | 毛髮過多 (Hypertrichosis) |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 9 張／共 9 張） |
| 許可證數 | 9 張（有效 9 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Isosorbide Mononitrate 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Isosorbide mononitrate緩釋錠為ISMN的口服緩釋劑型，ISMN為isosorbide dinitrate的主要活性代謝物；dinitrate的大部分臨床活性可歸因於mononitrate。ISMN及一般所有有機硝酸鹽的主要藥理作用為鬆弛血管平滑肌，使周邊動脈及靜脈擴張，尤以後者為甚。」英文原文："Isosorbide mononitrate extended-release tablet are an oral extended-release formulation of ISMN, the major active metabolite of isosorbide dinitrate; most of the clinical activity of the dinitrate is attributable to the mononitrate. The principal pharmacological action of ISMN and all organic nitrates in general is relaxation of vascular smooth muscle, producing dilatation of peripheral arteries and veins, especially the latter."（[DailyMed: isosorbide mononitrate prescribing information, Golden State Medical Supply, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=86be0e85-5337-bee4-e053-2a91aa0a8158)，版本日期 2026-11-10；查閱日期 2026-11-19）。一般已知 Isosorbide Mononitrate 會釋放一氧化氮，活化可溶性鳥苷酸環化酶（sGC）並提高 cGMP，造成血管擴張。

對毛髮過多而言，目前看不出明確的機轉連結。有人推測血管擴張可能增加皮膚或毛囊的血流，類似 minoxidil 的作用，但硝酸酯類並無已確立的毛髮生長效果。TxGNN 的高分（deep learning 模型給出的分數）來自 TxGNN 模型（deep learning），可能反映模型學到的相關疾病之間的相似性，並非生物學或臨床證據。

其他排名靠前的預測（如先天性毛髮過多症、禿髮、圓禿等）同樣沒有證據支持。這些疾病多屬遺傳或自體免疫性質，NO 供體不太可能改變其病理機轉。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

作為參考，排名第 10 的預測「肺動脈高壓」有 2 篇間接文獻，但都不是直接研究 Isosorbide Mononitrate 治療該病：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [16422873](https://pubmed.ncbi.nlm.nih.gov/16422873/) | 2005 | 臨床血流動力學研究 | The Journal of Sexual Medicine | 在冠心病合併勃起功能障礙的男性中，探討 sildenafil 與 Isosorbide Mononitrate 的血流動力學效應（非肺動脈高壓族群） |
| [29705351](https://pubmed.ncbi.nlm.nih.gov/29705351/) | 2018 | 前臨床動物研究 | Life Sciences | 在野百合鹼誘發的肺高壓大鼠中研究 sGC 刺激，未使用 Isosorbide Mononitrate |

<!-- review:begin hk-lt-20261225-isosorbide_mononitrate-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Isosorbide Mononitrate 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02649998](https://clinicaltrials.gov/study/NCT02649998) | Short-term Efficacy of Furosemide, Isosorbide Dinitrate and Their Combination in ADHF | N/A | Withdrawn | 0 | Prince of Wales Hospital | 2017-01 – 2022-06 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-isosorbide_mononitrate-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-58861 | COXINE TAB 20MG | 單一成分 | SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED | 有效 |
| HK-32612 | IMDUR DURULES TAB 60MG | 單一成分 | TOPRIDGE PHARMA LIMITED | 有效 |
| HK-44654 | SORBIMON TAB 20MG | 單一成分 | APT PHARMA LIMITED | 有效 |
| HK-44510 | IMDEX CR TAB 60MG | 單一成分 | PHARMALINK HEALTHCARE LTD | 有效 |
| HK-58841 | COXINE SR TAB 40MG | 單一成分 | SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED | 有效 |

上表列出其中 5 張（共 9 張）。

<!-- licenses:end -->

上表僅列出部分許可證，其餘包括 HK-58860、HK-56654、HK-68630 等，皆為單一成分製劑。

<!-- review:begin hk-lic-20261201s-isosorbide_mononitrate-1 -->

> **查核更正（2026-12-01）**：原文為「以上僅列出 8 張許可證中的 5 張，其餘 3 張為 HK-58860、HK-56654、HK-68630，皆為單一成分製劑且狀態有效。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-isosorbide_mononitrate-1 -->

<!-- review:begin hk-lf-20261225-isosorbide_mononitrate-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Isosorbide Mononitrate 在資料中有 9 項註冊，其中 9 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | isosorbide mononitrate | 9 |
| 註冊證持有商 | SYNMOSA BIOPHARMA (HONG KONG) COMPANY LIMITED | 3 |
| 註冊證持有商 | APT PHARMA LIMITED | 2 |
| 註冊證持有商 | TOPRIDGE PHARMA LIMITED | 1 |
| 註冊證持有商 | PHARMALINK HEALTHCARE LTD | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 註冊證持有商 | 其餘 1 項 | 1 |
| 製劑類別 | 單一成分 | 9 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 9 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-isosorbide_mononitrate-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關係**（來自知識圖譜，並非仿單內容）：低血壓、肥厚性心肌病變、心肌梗塞、冠狀動脈血栓、血紅素病變、貧血、甲狀腺功能亢進（含葛瑞夫茲氏病、甲狀腺毒症）、腦內出血。
- **藥物交互作用**：共查得 100 筆，以下為部分範例：
  - 中度：Bupropion、Morphine、Canagliflozin、Dapagliflozin、Empagliflozin、Ertugliflozin、Dronabinol、Nabilone、Opium、Rosiglitazone、Sapropterin
  - 輕度：Omeprazole

其他警語與禁忌請參考原廠仿單。另外，全身性硝酸酯可能引起頭痛與低血壓，若用於毛髮相關適應症，這會是明顯的限制。

## 結論與下一步

**決策：Hold**

**理由：**
- 所有毛髮相關預測皆無臨床試驗或文獻支持，機轉上也缺乏合理連結，證據等級為 L5，僅為模型預測。
- 全身性硝酸酯的低血壓與頭痛風險，對非心血管適應症的效益風險比不利。

**若要推進需要：**
- 補充 Isosorbide Mononitrate 的作用機轉資料與香港仿單的警語、禁忌與核准適應症內容。
- 進行文獻與機轉探索，確認 NO/cGMP 路徑是否與毛囊生物學有關，若有，再評估局部給藥的可行性。
- 若團隊想探索較有機轉依據的方向，可另行評估肺動脈高壓（目前僅有間接文獻，且尚無直接研究），需先進行前臨床或小型血流動力學研究。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: isosorbide mononitrate prescribing information, Golden State Medical Supply, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=86be0e85-5337-bee4-e053-2a91aa0a8158) |
| 2026-12-01 | 「8 張中的 5 張，其餘 3 張…狀態有效」→「上表列部分，其餘包括…等，皆單一成分」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 9 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

