---
layout: default
title: Indomethacin
parent: 僅模型預測 (L5)
nav_order: 468
evidence_level: L5
indication_count: 10
monitor_inn: "INDOMETHACIN"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "WHIM syndrome", "brachyolmia-amelogenesis imperfecta syndrome", "brachyolmia", "myosclerosis", "juvenile idiopathic arthritis", "rheumatoid factor-positive polyarticular juvenile idiopathic arthritis", "rheumatoid nodulosis"]
last_modified_at: 2026-11-24
description: "Indomethacin：預測新適應症為短指併指症候群 (brachydactyly-syndactyly syndrome)（證據等級 L5）。原適應症：本報告彙整的許可證資料未提供核准適應症文字。知識圖譜記錄的相關疾病包括滑囊炎、類風濕性關節炎、僵直性脊椎炎、痛風、骨關節炎、動脈導管未閉等"
---

# Indomethacin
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

## Indomethacin：從關節發炎類疾病到短指併指症候群
{: .text-alpha }

## 一句話總結

Indomethacin（吲哚美辛）是一種非類固醇消炎藥。知識圖譜記錄它與滑囊炎、類風濕性關節炎、僵直性脊椎炎、痛風、骨關節炎等疾病有關。TxGNN 模型預測它可能對**短指併指症候群 (brachydactyly-syndactyly syndrome)** 有效。目前**沒有任何臨床試驗或文獻**直接研究這個組合，只有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本報告彙整的許可證資料未提供核准適應症文字。知識圖譜記錄的相關疾病包括滑囊炎、類風濕性關節炎、僵直性脊椎炎、痛風、骨關節炎、動脈導管未閉等（僅為知識圖譜關聯，不等同核准適應症） |
| 預測新適應症 | 短指併指症候群 (brachydactyly-syndactyly syndrome) |
| TxGNN 預測分數 | 0.9997（全體排名第 1093） |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 55 張／共 56 張） |
| 許可證數 | 56 張（有效 55 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Indomethacin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Indomethacin具有鎮痛、抗炎及解熱特性。INDOCIN的作用機轉與其他NSAIDs相同，尚未完全明瞭，但涉及抑制環氧合酶（COX-1及COX-2）。」英文原文："Indomethacin has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of INDOCIN, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)."（[DailyMed: Indocin (indomethacin) prescribing information, Zyla Life Sciences US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73878376-1d24-423b-9f37-3666e83c95da)，版本日期 2024-12-16；查閱日期 2026-11-19）。一般而言，Indomethacin 是環氧合酶（COX-1 與 COX-2）抑制劑，透過減少前列腺素生成來發揮消炎與止痛作用，這也是它用於關節發炎類疾病的基礎。

短指併指症候群是罕見的先天性肢體發育畸形。這類疾病的成因是發育過程的基因或訊號異常，而不是前列腺素介導的發炎。消炎止痛作用沒有已知的途徑可以矯正骨骼發育缺陷，所以**目前無法建立合理的機轉連結**。

這個高分預測來自 TxGNN 模型（深度學習），分數可能反映模型從相關疾病之間學到的相似性，並非生物學證據，也沒有臨床或文獻佐證。在實際研究支持前，不宜當作有效的線索。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin hk-lt-20261225-indomethacin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Indomethacin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03713879](https://clinicaltrials.gov/study/NCT03713879) | Comparative Effectiveness Between Indomethacin and Pancreatic Stenting in the Prevention of Post ERCP Pancreatitis | Phase 3 | Recruiting | 1734 | Endoscopy Centre, Prince of Wales Hospital | 2019-03-21 – 2028-12-31 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-indomethacin-1 -->

## 香港上市資訊

本報告彙整的資料中，許可證的劑型與核准適應症欄位皆為空白，無法列出。以下為部分主要許可證，完整清單可能不止於此。

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-67282 | TOSPAN INDOMETHACIN CAPSULES 25MG | 單一成分 | WELLDONE PHARMACEUTICALS LIMITED | 有效 |
| HK-67566 | KECENTIN CAPSULES 25MG | 單一成分 | WELLDONE PHARMACEUTICALS LIMITED | 有效 |
| HK-15122 | INDOMETHACIN CAP 25MG | 單一成分 | NATIONAL PHARMACEUTICAL CO LTD | 有效 |
| HK-46461 | RHEUMAXIN CAP 50MG | 單一成分 | VICKMANS LABORATORIES LTD | 有效 |
| HK-01934 | INDOCID CAP 25MG | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |

上表列出其中 5 張（共 56 張）。

<!-- licenses:end -->

另有 INDECIN CREAM 1% W/W（HK-62726）為外用乳膏劑型。

<!-- review:begin hk-lf-20261225-indomethacin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Indomethacin 在資料中有 56 項註冊，其中 55 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | cyanocobalamin; indomethacin; magnesium trisilicate; pyridoxine hydrochloride; thiamine hydrochloride | 26 |
| 有效成分組合（註冊名單原文） | indomethacin | 18 |
| 有效成分組合（註冊名單原文） | indomethacin; pyridoxine hydrochloride | 9 |
| 有效成分組合（註冊名單原文） | indomethacin; menthol | 2 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 26 |
| 註冊證持有商 | ADVANCE PHARMACEUTICAL COMPANY LIMITED | 9 |
| 註冊證持有商 | WELLDONE PHARMACEUTICALS LIMITED | 7 |
| 註冊證持有商 | SYNCO (H.K.) LIMITED | 3 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 2 |
| 註冊證持有商 | 其餘 7 項 | 8 |
| 製劑類別 | 複方 | 37 |
| 製劑類別 | 單一成分 | 18 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 55 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-indomethacin-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（來自知識圖譜，並非仿單文字）：高血壓、癲癇、胃潰瘍、十二指腸潰瘍、活動性消化性潰瘍、腎臟疾病、肝臟疾病、血小板低下、凝血異常、氣喘、心肌梗塞、心血管疾病、潰瘍性結腸炎、發炎性腸道疾病、壞死性腸炎、腦內出血等。
- **藥物交互作用**：資料庫共有 100 筆記錄，以下為部分中度交互作用：
  - 類固醇類：Hydrocortisone、Dexamethasone、Betamethasone、Triamcinolone、Budesonide
  - 其他消炎藥：Acetylsalicylic acid、Mesalazine、Balsalazide
  - 降血糖藥：Metformin、Chlorpropamide、Glimepiride
  - 其他：Aprepitant、鉀鹽類（Potassium citrate、Potassium bicarbonate）、瀉劑類

仿單的警語與禁忌資料尚未取得，詳細安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 這個預測只有模型分數，沒有任何臨床試驗或文獻直接支持，機轉上也找不到合理的連結，證據等級為 L5。
- 疾病屬於先天性發育異常，消炎藥沒有已知的矯正作用。

**若要推進需要：**
- 找到具體的生物學假說，說明 COX 抑制如何影響此疾病的發育或病理途徑
- 取得 DrugBank 的作用機轉資料，並補齊香港仿單的警語與禁忌
- 在文獻與試驗登記庫中，針對此疾病進行直接檢索與確認

**補充：**同一份預測清單中，排名第 8 的**幼年特發性關節炎**有 19 篇文獻，以回顧和一項 1978 年的雙盲交叉試驗為主，證據較完整，也比較貼近 Indomethacin 的既有用途。若要選擇值得優先評估的方向，建議以該疾病為主要標的另行評估。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Indocin (indomethacin) prescribing information, Zyla Life Sciences US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73878376-1d24-423b-9f37-3666e83c95da) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 55 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

