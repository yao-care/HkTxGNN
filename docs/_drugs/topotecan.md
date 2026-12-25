---
layout: default
title: Topotecan
parent: 僅模型預測 (L5)
nav_order: 891
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Topotecan：預測新適應症為女性乳癌 (Female Breast Carcinoma)（證據等級 L5）。原適應症：卵巢癌（含卵巢腺癌、卵巢生殖細胞腫瘤等）"
monitor_inn: "TOPOTECAN"
predicted_indications: ["female breast carcinoma", "adult germ cell tumor"]
---

# Topotecan
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Topotecan：從卵巢癌到女性乳癌
{: .text-alpha }

## 一句話總結

Topotecan 是一種拓樸異構酶 I 抑制劑，原本用於卵巢癌及相關生殖細胞腫瘤的治療。
TxGNN 模型預測它可能對**女性乳癌 (Female Breast Carcinoma)** 有效，
目前有 **3 個臨床試驗**和 **20 篇文獻**與此方向相關，但多為間接證據，topotecan 本身的療效尚未證實。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 卵巢癌（含卵巢腺癌、卵巢生殖細胞腫瘤等） |
| 預測新適應症 | 女性乳癌 (Female Breast Carcinoma) |
| TxGNN 預測分數 | 0.9992 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

> 備註：香港許可證資料中未載明核准適應症文字，上述「原適應症」並非取自許可證資料，僅供參考。

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Topotecan 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「拓撲異構酶 I 藉由誘發可逆性單股斷裂以緩解 DNA 的扭轉張力。Topotecan 與拓撲異構酶 I-DNA 複合物結合，並阻止這些單股斷裂的重新接合。Topotecan 的細胞毒性被認為是由於 DNA 合成期間所產生的雙股 DNA 損傷所致，此時複製酶與由 topotecan、拓撲異構酶 I 及 DNA 所形成的三元複合物發生交互作用。」英文原文："Topoisomerase I relieves torsional strain in DNA by inducing reversible single-strand breaks. Topotecan binds to the topoisomerase I-DNA complex and prevents re-ligation of these single-strand breaks. The cytotoxicity of topotecan is thought to be due to double-strand DNA damage produced during DNA synthesis, when replication enzymes interact with the ternary complex formed by topotecan, topoisomerase I, and DNA."（[DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579)，版本日期 2023-09-18；查閱日期 2026-11-19）。根據已知資訊，Topotecan 屬於拓樸異構酶 I 抑制劑，會造成 DNA 損傷與複製相關的細胞死亡，主要作用於快速分裂的腫瘤細胞。這個機轉在原適應症卵巢癌中已被應用。

卵巢癌與乳癌同屬婦女好發的惡性腫瘤，家族性卵巢癌與乳癌之間甚至有共同的遺傳風險（如 BRCA1/BRCA2）。前臨床研究（PMID 37987734）顯示，在 MYC 驅動的乳癌細胞中抑制 TOP1 會造成異常的 R-loop 累積而產生合成致死效應，提示三陰性乳癌等亞型可能對此類藥物敏感。

不過也有需要留意的地方：乳癌抗藥蛋白 BCRP/ABCG2 會將 topotecan 排出細胞，可能造成抗藥性。唯一與 topotecan 直接相關的乳癌臨床訊號是 1997 年的連續輸注研究（PMID 9413954），其結論為未見療效提升，因此療效仍未證實。

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00006032](https://clinicaltrials.gov/study/NCT00006032) | Phase 2 | 已終止 | 未提供 | TIME 方案（topotecan、ifosfamide/mesna、etoposide）合併自體幹細胞移植，用於轉移性乳癌；為組合療法且提前終止，無法單獨判斷 topotecan 療效 |
| [NCT02419495](https://clinicaltrials.gov/study/NCT02419495) | Phase 1 | 已終止 | 221 | Selinexor 合併多種標準化療或免疫療法（topotecan 為可能的背景藥物之一）用於晚期惡性腫瘤；重點在 selinexor 安全性，屬間接證據 |
| [NCT06840886](https://clinicaltrials.gov/study/NCT06840886) | Phase 1 | 招募中 | 426 | PHST001 用於晚期復發/難治實體腫瘤的首次人體試驗；topotecan 是否為治療組成不明確，尚無療效數據 |

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [9413954](https://pubmed.ncbi.nlm.nih.gov/9413954/) | 1997 | Phase 2 | Br J Cancer | 連續輸注 topotecan 用於晚期乳癌與非小細胞肺癌，未見療效提升 |
| [11455218](https://pubmed.ncbi.nlm.nih.gov/11455218/) | 2001 | 先導研究 | Onkologie | 評估 topotecan 作為乳癌腦轉移的主要化療 |
| [21514634](https://pubmed.ncbi.nlm.nih.gov/21514634/) | 2011 | Phase 2 | Gynecol Oncol | Lapatinib 合併 topotecan 用於鉑類難治/抗藥的卵巢及腹膜癌，嘗試阻斷 BCRP/Pgp 外排（與乳癌間接相關） |
| [9425961](https://pubmed.ncbi.nlm.nih.gov/9425961/) | 1997 | Review | Semin Oncol | 討論 topotecan 在晚期乳癌治療中的潛在角色 |
| [7910993](https://pubmed.ncbi.nlm.nih.gov/7910993/) | 1994 | Review | World J Surg | 轉移性乳癌的處置概述 |
| [9445630](https://pubmed.ncbi.nlm.nih.gov/9445630/) | 1997 | Review | Gynakol Geburtshilfliche Rundsch | 乳癌新藥治療現況與展望 |
| [25236865](https://pubmed.ncbi.nlm.nih.gov/25236865/) | 2015 | Review | AAPS J | BCRP/ABCG2 轉運蛋白可外排 topotecan，與抗藥性有關 |
| [37987734](https://pubmed.ncbi.nlm.nih.gov/37987734/) | 2023 | 前臨床/機轉 | Cancer Res | MYC 驅動癌症中抑制 TOP1 造成 R-loop 累積與合成致死 |
| [10930538](https://pubmed.ncbi.nlm.nih.gov/10930538/) | 2000 | 前臨床 | Biochem Pharmacol | topotecan 抗藥的乳癌細胞株表現 BCRP |
| [10472342](https://pubmed.ncbi.nlm.nih.gov/10472342/) | 1999 | 前臨床 | Anticancer Res | 大腸、肺、乳癌異種移植模型中比較 doxorubicin、cisplatin、irinotecan、topotecan 的療效 |

---

<!-- review:begin hk-lt-20261225-topotecan-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Topotecan 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03098030](https://clinicaltrials.gov/study/NCT03098030) | Dinutuximab and Irinotecan Versus Irinotecan to Treat Subjects With Relapsed or Refractory Small Cell Lung Cancer | Phase 2/3 | Completed | 483 | Princess Margaret Hospital · Queen Elizabeth Hospital · Queen Mary Hospital | 2017-06-01 – 2020-03-26 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-topotecan-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-60430 | TOPOTECAN ACTAVIS POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 4MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-67254 | TOPOCAN POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 4MG | 單一成分 | GOLDEN BILLION HEALTH PRODUCTS LIMITED O/B GOLDEN BILLION HEALTH PRODU… | 有效 |
| HK-68935 | HYCAMCORD CONCENTRATE FOR SOLUTION FOR INFUSION 4MG/4ML | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-topotecan-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Topotecan 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | topotecan (as hydrochloride) | 3 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 1 |
| 註冊證持有商 | GOLDEN BILLION HEALTH PRODUCTS LIMITED O/B GOLDEN BILLION HEALTH PRODUCTS LIMITED | 1 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 1 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-topotecan-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（拓樸異構酶 I 抑制劑） |
| 骨髓抑制風險 | 高（文獻指出骨髓抑制為其最主要的毒性；知識圖譜亦列出血小板減少、嗜中性白血球減少、貧血等相關禁忌關聯） |
| 致吐性分級 | 請參考原廠仿單 |
| 監測項目 | CBC（含分類與血小板）、腎功能；另需留意腹瀉與間質性肺病相關症狀 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

---

## 安全性考量

- **知識圖譜中的禁忌關聯**（非仿單文字）：血小板減少、嗜中性白血球減少、顆粒球缺乏症、貧血、大球性貧血、間質性肺病、腹瀉性疾病、腎功能不全、肺纖維化、發炎後肺纖維化。
- **藥物交互作用**：共查得 100 筆，以下列出較重要者：
  - 重大 (Major)：Deferiprone、Samarium (153Sm) lexidronam
  - 中度 (Moderate)：Eliglustat、Rolapitant、Iobenguane (I-131)、Palifermin、Strontium chloride Sr-89、Ibritumomab tiuxetan
  - 輕微 (Minor)：Levofloxacin、Caffeine
  - 另有多筆等級未明，包括 Omeprazole、Ondansetron、Dexamethasone、Morphine 等。

香港仿單的警語與禁忌資料尚未取得，詳細內容請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- TxGNN 分數很高（0.9992），機轉上也合理，但 topotecan 在乳癌的直接臨床證據薄弱：僅有的單藥研究（1997）未顯示療效提升，其餘試驗多為組合療法、已終止或與 topotecan 關聯不明。目前僅達 L3 證據等級，屬研究假說階段。
- 其骨髓抑制毒性明顯，且乳癌已有多種標準治療選項，在缺乏療效訊號下不宜貿然推進。

**若要推進需要：**
- 取得香港仿單的警語、禁忌與核准適應症資料
- 補充詳細的作用機轉資料（MOA）
- 針對特定乳癌亞型（如 MYC 驅動、三陰性乳癌）設計生物標記導向的前臨床或早期臨床驗證
- 評估 BCRP/ABCG2 抗藥性的影響，以及是否需合併外排抑制策略
- 釐清現有乳癌試驗中 topotecan 的實際角色，並收集針對乳癌族群的安全性與劑量資料

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

