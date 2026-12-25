---
layout: default
title: Piroxicam
parent: 僅模型預測 (L5)
nav_order: 707
evidence_level: L5
indication_count: 10
monitor_inn: "PIROXICAM"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "pseudoachondroplasia", "WHIM syndrome", "rheumatoid nodulosis", "juvenile idiopathic arthritis"]
last_modified_at: 2026-11-24
description: "Piroxicam：預測新適應症為眼缺損小眼症－肢根型骨發育不良症候群 (colobomatous microphthalmia-rhizomelic dysplasia syndrome)（證據等級 L5）。原適應症：類風濕性關節炎、骨關節炎"
---

# Piroxicam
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

## Piroxicam：從類風濕性關節炎到眼缺損小眼症－肢根型骨發育不良症候群
{: .text-alpha }

## 一句話總結

Piroxicam 是一種非類固醇消炎止痛藥（NSAID），在知識圖譜中記錄的原適應症為類風濕性關節炎與骨關節炎。
TxGNN 模型的首位預測為罕見的骨骼發育異常症候群，但這些預測缺乏任何證據。本報告改以有實際文獻的第 10 名預測 **幼年特發性關節炎 (Juvenile Idiopathic Arthritis, JIA)** 為重點評估。目前有 **0 個臨床試驗**登記，以及 **11 篇文獻**（其中直接研究 piroxicam 於兒童關節炎者有數篇，但多為 1986–1991 年的舊研究）。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 類風濕性關節炎、骨關節炎（來自知識圖譜的關聯記錄；香港許可證資料未載明核准適應症文字） |
| 預測新適應症 | 幼年特發性關節炎 (Juvenile Idiopathic Arthritis)（第 10 名預測；第 1 名為 colobomatous microphthalmia-rhizomelic dysplasia syndrome，無任何證據） |
| TxGNN 預測分數 | 0.9993（第 1 名預測為 1.0000） |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 52 張／共 53 張） |
| 許可證數 | 53 張（有效 52 張） |
| 建議決策 | Hold（JIA 為研究問題，需進一步驗證） |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Piroxicam 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Piroxicam具有止痛、抗發炎及解熱特性。Piroxicam膠囊的作用機轉與其他NSAIDs相同，尚未完全明瞭，但涉及抑制環氧合酶（COX-1及COX-2）。」英文原文："Piroxicam has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of Piroxicam Capsules, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)."（[DailyMed: piroxicam prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41425352-2a59-43ef-bccc-f8cc69e72be4)，版本日期 2026-09-29；查閱日期 2026-11-19）。根據藥理學常識，piroxicam 屬於 COX-1/COX-2 抑制劑，透過減少前列腺素合成來降低發炎與疼痛。這與其在類風濕性關節炎、骨關節炎的作用方向一致。

幼年特發性關節炎同為發炎性關節疾病，關節腫痛的病理過程同樣涉及前列腺素，因此 NSAID 機轉上可能適用。已有針對兒童的 piroxicam 研究，包括與 naproxen 的比較試驗與藥物動力學研究。

需注意：幾項系統性回顧與網絡統合分析（2021、2024）比較了 JIA 的各種 NSAID，但僅憑標題與摘要無法確認 piroxicam 是否納入及其表現。

另外，其餘 TxGNN 高分預測（如短指症、肢中發育不良、假性軟骨發育不全、WHIM 症候群等）皆為遺傳性罕見疾病，與 COX 抑制並無可辨識的機轉關聯，分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病間相似性，而非生物學證據，且無臨床試驗與文獻支持，證據等級皆為 L5。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [38680254](https://pubmed.ncbi.nlm.nih.gov/38680254/) | 2024 | 系統性回顧／網絡統合分析 | World J Clin Cases | 比較不同 NSAID 用於 JIA，piroxicam 是否納入未能確認 |
| [33632948](https://pubmed.ncbi.nlm.nih.gov/33632948/) | 2021 | 系統性回顧／網絡統合分析 | Indian Pediatrics | 比較九種 NSAID 於 JIA 的療效與安全性，piroxicam 是否納入未能確認 |
| [3510686](https://pubmed.ncbi.nlm.nih.gov/3510686/) | 1986 | 多中心雙盲交叉比較 | Br J Rheumatol | 47 名 5–16 歲兒童，piroxicam 與 naproxen 無顯著差異 |
| [2957205](https://pubmed.ncbi.nlm.nih.gov/2957205/) | 1987 | 臨床研究（可能為開放標示） | Eur J Rheumatol Inflamm | 26 名患者隨機接受 piroxicam 或 naproxen，疼痛與腫脹關節數顯著減少 |
| [1782984](https://pubmed.ncbi.nlm.nih.gov/1782984/) | 1991 | 藥物動力學研究 | Eur J Clin Pharmacol | 10 名兒童每日一次給藥，平均半衰期約 32.6 小時 |
| [9890680](https://pubmed.ncbi.nlm.nih.gov/9890680/) | 1998 | 回顧（兒童毒性） | Clin Rheumatol | 描述兒童風濕科病人抗風濕與消炎藥的長期毒性 |
| [2185374](https://pubmed.ncbi.nlm.nih.gov/2185374/) | 1990 | 藥物治療概述 | Kinderarztliche Praxis | 介紹幼年慢性關節炎藥物治療，含 piroxicam |

<!-- review:begin hk-lt-20261225-piroxicam-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Piroxicam 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT06727734](https://clinicaltrials.gov/study/NCT06727734) | Levonorgestrel-piroxicam Versus Ulipristal Acetate for Emergency Contraception | Phase 3 | Recruiting | 980 | The Family Planning Association of Hong Kong | 2025-01-18 – 2027-10 |
| [NCT03614494](https://clinicaltrials.gov/study/NCT03614494) | Piroxicam and Levonorgestrel Co-treatment for Emergency Contraception | Phase 2/3 | Completed | 860 | Queen Mary Hospital · The Family Planning Association of Hong Kong | 2018-08-20 – 2022-10-05 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-piroxicam-1 -->

## 香港上市資訊

下表為資料中列出的主要許可證（含本藥成分的許可證皆為單一成分；張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表），資料未載明核准適應症文字與劑型：

<!-- review:begin hk-lic-20261117-piroxicam-1 -->

> **查核更正（2026-11-24）**：原文為「下表為資料中列出的主要許可證（共至少 20 張，清單可能不完整），資料未載明核准適應症文字與劑型：」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-piroxicam-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-44672 | PIROXICAM CAP 20MG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-61587 | PIROXICAM TABLETS 10MG (PT NOVELL PHARMACEUTICAL LABORATORIES) | 單一成分 | HEALTHCARE PHARMASCIENCE LIMITED | 有效 |
| HK-37734 | ROSIDEN INJ 20MG/ML | 單一成分 | JULIUS CHEN & COMPANY (HK) LIMITED | 有效 |
| HK-66650 | PIRADEN GEL 0.5% W/W | 單一成分 | DELTAPHARM LIMITED | 有效 |
| HK-35197 | APO-PIROXICAM CAP 10MG | 單一成分 | HIND WING CO LTD | 有效 |

上表列出其中 5 張（共 53 張）。

<!-- licenses:end -->

上表所列許可證皆為單一成分製劑，狀態見表中「狀態」欄。

<!-- review:begin hk-wording-20261124-piroxicam-1 -->

> **查核更正（2026-11-24）**：原文為「所有已列許可證皆為單一成分製劑、狀態有效。」。措辭調整：原句講的是上表列出的許可證（確實都是單一成分、現行註冊），不是本藥全部許可證；本藥全部張數與有效張數見快速總覽。依據：[HkTxGNN 許可證事實層（衞生署藥劑製品註冊名單 DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-wording-20261124-piroxicam-1 -->

<!-- review:begin hk-lf-20261225-piroxicam-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Piroxicam 在資料中有 53 項註冊，其中 52 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | piroxicam | 52 |
| 註冊證持有商 | WELLDONE PHARMACEUTICALS LIMITED | 8 |
| 註冊證持有商 | WILSON TRADING COMPANY LIMITED | 6 |
| 註冊證持有商 | HITPHARM PHARMACEUTICAL CO LTD | 5 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 4 |
| 註冊證持有商 | CHRISTO PHARM LTD | 3 |
| 註冊證持有商 | 其餘 18 項 | 26 |
| 製劑類別 | 單一成分 | 52 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 52 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-piroxicam-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單內容）：高血壓、腎臟疾病、肝臟疾病、充血性心衰竭、急性肝衰竭、肝炎、凝血疾病、中風／腦血管疾病、心肌梗塞、心血管疾病、活動性消化性潰瘍、貧血、血栓性疾病、藥物性肝損傷等。
- **藥物交互作用**（共 100 筆，列出部分）：
  - 中度：阿斯匹靈、類固醇（hydrocortisone、dexamethasone、betamethasone、triamcinolone、budesonide）、metformin、glimepiride、chlorpropamide、aprepitant、mesalazine、balsalazide 等
  - 輕度：famotidine、ranitidine、cimetidine、linaclotide

其他安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 首位 TxGNN 預測及其他罕見遺傳疾病預測皆無證據與機轉依據。JIA 雖有數項兒童研究，但多為 1980–90 年代、設計有限，且無登記中的臨床試驗，療效尚未被現代證據確立。
- 目前僅屬研究問題，不宜視為已確立的新適應症。

**若要推進需要：**
- 確認 2021、2024 年網絡統合分析是否納入 piroxicam 及其相對療效
- 取得香港仿單的核准適應症、警語與禁忌，以及兒童用藥資訊
- 補充作用機轉資料
- 評估兒童族群的安全性（心血管、腸胃、腎臟風險）與劑量
- 規劃現代設計的比較研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「下表為資料中列出的主要許可證（共至少 20 張，清單可能不完整），資料未載明核准」→「下表為資料中列出的主要許可證（含本藥成分的許可證皆為單一成分」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: piroxicam prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41425352-2a59-43ef-bccc-f8cc69e72be4) |
| 2026-11-24 | 「所有已列許可證皆為單一成分製劑、狀態有效。」→「上表所列許可證皆為單一成分製劑，狀態見表中「狀態」欄。」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [HkTxGNN 許可證事實層（衞生署藥劑製品註冊名單 DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 52 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

