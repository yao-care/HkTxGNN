---
layout: default
title: Famotidine
parent: 僅模型預測 (L5)
nav_order: 363
evidence_level: L5
indication_count: 4
monitor_inn: "FAMOTIDINE"
predicted_indications: ["duodenal obstruction", "abnormality of glucagon secretion", "multiple endocrine neoplasia", "acne (disease)"]
last_modified_at: 2026-11-24
description: "Famotidine：預測新適應症為十二指腸阻塞 (duodenal obstruction)（證據等級 L5）。香港藥劑製品註冊：79 張（有效 79 張）"
---

# Famotidine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Famotidine: 十二指腸阻塞 (duodenal obstruction)
{: .text-alpha }

## 一句話總結

Famotidine 是 H2 受體拮抗劑，知識圖譜記錄的用途包括胃潰瘍、十二指腸潰瘍、胃食道逆流與 Zollinger-Ellison 症候群等胃酸相關疾病。
TxGNN 模型預測它可能對**十二指腸阻塞 (duodenal obstruction)** 有效，但目前**沒有臨床試驗**，僅有 **2 篇個案報告**，且未直接研究 famotidine 對此疾病的療效，因此證據等級為 L5。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 十二指腸阻塞 (duodenal obstruction) |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 79 張／共 79 張） |
| 許可證數 | 79 張（有效 79 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Famotidine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Famotidine是組織胺-2（H2）受體的競爭性抑制劑。Famotidine主要的臨床重要藥理活性為抑制胃液分泌。Famotidine可同時抑制胃液分泌的酸濃度及分泌量，而胃蛋白酶分泌的變化則與分泌量成正比。」英文原文："Famotidine is a competitive inhibitor of histamine-2 (H2) receptors. The primary clinically important pharmacologic activity of famotidine is inhibition of gastric secretion. Both the acid concentration and volume of gastric secretion are suppressed by famotidine, while changes in pepsin secretion are proportional to volume output."（[DailyMed: Pepcid (famotidine) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a06502d9-7903-4f37-833e-e5763d502def)，版本日期 2024-06-01；查閱日期 2026-11-19）。Famotidine 屬於 H2 受體拮抗劑，一般認為可抑制胃酸分泌。

十二指腸阻塞有時與消化性潰瘍相關，抑制胃酸或許能緩解潰瘍相關症狀。但對固定的機械性阻塞（如狹窄、腫瘤、克隆氏症造成的narrowing），抑酸藥無法解除阻塞本身。

TxGNN 的高分（0.9999）較可能來自此疾病在知識網絡中與十二指腸潰瘍相近，而非直接的臨床證據。這屬於模型推論，不能視為已被證實的療效。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [8165479](https://pubmed.ncbi.nlm.nih.gov/8165479/) | 1994 | Case report | Surgical Endoscopy | 胃空腸吻合術後的巨大邊緣潰瘍，可併發疼痛、出血、阻塞、穿孔與瘻管 |
| [9306611](https://pubmed.ncbi.nlm.nih.gov/9306611/) | 1997 | Case report | Surgery Today | 十二指腸克隆氏症造成胃出口阻塞，以手術處理 |

這兩篇皆為個案報告，並未評估 famotidine 對十二指腸阻塞的療效。

<!-- review:begin hk-lt-20261225-famotidine-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Famotidine 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01408186](https://clinicaltrials.gov/study/NCT01408186) | ASP (PPI_H2RA) Study-H2RA Versus PPI for the Prevention of Recurrent UGIB in High-risk Users of Low-dose ASA | Phase 3 | Completed | 264 | Prince of Wales Hospital | 2011-01 – 2016-11 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-famotidine-1 -->

## 香港上市資訊

下表僅列出部分許可證，香港含本藥成分的許可證皆為單一成分，張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。許可證資料中未載明劑型與核准適應症文字。

<!-- review:begin hk-lic-20261117-famotidine-1 -->

> **查核更正（2026-11-24）**：原文為「下表僅列出 5 張許可證，清單可能不完整。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；含本藥成分的許可證皆為單一成分，張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-famotidine-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-66450 | FAMOSIA TABLETS 40MG | 單一成分 | R. MANSTIEN (AUSTRALIA) LIMITED | 有效 |
| HK-47369 | ULCEDINE 40 TAB 40MG F.C. | 單一成分 | CEUTICAL TRADING COMPANY LIMITED | 有效 |
| HK-48086 | FAMOLTA TAB 20MG | 單一成分 | JEAN-MARIE PHARMACAL CO LTD | 有效 |
| HK-47874 | BALHOA TAB 40MG | 單一成分 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 有效 |
| HK-48193 | COSODINE TAB 40MG | 單一成分 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 有效 |

上表列出其中 5 張（共 79 張）。

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-famotidine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Famotidine 在資料中有 79 項註冊，其中 79 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | famotidine | 79 |
| 註冊證持有商 | UNICORN LABORATORIES O/B AMERICAN UNICORN LABORATORIES LIMITED | 13 |
| 註冊證持有商 | WELLDONE PHARMACEUTICALS LIMITED | 7 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 4 |
| 註冊證持有商 | SINO PACIFIC PHARMA COMPANY LIMITED | 4 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 3 |
| 註冊證持有商 | 其餘 32 項 | 48 |
| 製劑類別 | 單一成分 | 79 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 79 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-famotidine-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單內容）**：腎臟疾病、腎功能不全、肝臟疾病、膽囊疾病、腎結石、便秘、腹瀉、胃癌（含胃腺癌、胃惡性腫瘤）等。這些來自知識圖譜，需對照原廠仿單確認。
- **藥物交互作用**：已查詢到 100 筆交互作用紀錄，以下為部分範例：
  - 中度：Abiraterone、Acalabrutinib、Tramadol、Amiodarone、Amitriptyline、Aripiprazole、Salbutamol、Aminophylline
  - 輕度：Alendronic acid、Aluminum hydroxide

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有任何直接研究 famotidine 用於十二指腸阻塞的臨床試驗或文獻，僅有模型預測與兩篇不相關的個案報告。
- 抑酸藥無法處理機械性阻塞，臨床價值有限。

**若要推進需要：**
- 取得 famotidine 的作用機轉資料
- 取得香港衛生署核准仿單的警語與禁忌
- 界定阻塞類型（潰瘍性水腫或機械性狹窄），評估抑酸治療是否有意義
- 以文獻或前瞻性研究檢驗 H2 阻斷劑對潰瘍相關十二指腸阻塞的輔助作用

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「下表僅列出 5 張許可證，清單可能不完整。」→「下表僅列出部分許可證，香港含本藥成分的許可證皆為單一成分，張」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Pepcid (famotidine) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a06502d9-7903-4f37-833e-e5763d502def) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 79 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

