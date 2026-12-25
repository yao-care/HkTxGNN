---
layout: default
title: Meropenem
parent: 僅模型預測 (L5)
nav_order: 566
evidence_level: L5
indication_count: 7
monitor_inn: "MEROPENEM"
predicted_indications: ["bacterial arthritis", "epiglottitis", "laryngitis", "paratyphoid fever", "Lyme disease", "Ureaplasma urethritis", "gonococcal urethritis"]
last_modified_at: 2026-11-24
description: "Meropenem：預測新適應症為細菌性關節炎 (bacterial arthritis)（證據等級 L5）。香港藥劑製品註冊：18 張（有效 18 張）"
---

# Meropenem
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

## Meropenem: 細菌性關節炎 (bacterial arthritis)
{: .text-alpha }

## 一句話總結

Meropenem 是廣效型碳青黴烯類注射抗生素。
TxGNN 模型預測它可能對**細菌性關節炎 (bacterial arthritis)** 有效。
目前**沒有臨床試驗**，且檢索到的 19 篇文獻多屬間接證據（敗血症回顧、類鼻疽病例、藥動學研究、抗藥性監測），沒有直接評估 meropenem 治療細菌性關節炎的研究。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 細菌性關節炎 (bacterial arthritis) |
| TxGNN 預測分數 | 0.9992 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 18 張／共 18 張） |
| 許可證數 | 18 張（有效 18 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Meropenem 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Meropenem 是一種抗菌藥物。[…] Meropenem 的殺菌作用來自其對細胞壁合成的抑制。Meropenem 可穿透大多數革蘭氏陽性菌及革蘭氏陰性菌的細胞壁，與青黴素結合蛋白（PBP）標靶結合。」英文原文："Meropenem is an antibacterial drug. […] The bactericidal activity of meropenem results from the inhibition of cell wall synthesis. Meropenem penetrates the cell wall of most gram-positive and gram-negative bacteria to bind penicillin-binding-protein (PBP) targets."（[DailyMed: meropenem prescribing information, Civica, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b0075b72-c3cc-f844-e053-2a95a90a417f)，版本日期 2026-11-02；查閱日期 2026-11-19）。依一般藥理知識，meropenem 屬碳青黴烯類，透過結合青黴素結合蛋白（PBP）抑制細菌細胞壁合成，對多種革蘭氏陽性菌、革蘭氏陰性菌及厭氧菌有殺菌活性。

骨關節感染多由上述敏感菌引起，因此機轉上具合理性。部分病例報告顯示，meropenem 曾用於產 ESBL 肺炎克雷伯菌引起的化膿性關節炎（併用 amikacin 與關節鏡沖洗），類鼻疽相關骨關節炎病例中的菌株也對 meropenem 敏感。

不過這些都是個案或間接資料，並非針對細菌性關節炎的對照研究。因此依證據等級規則，本預測僅能列為 L5（模型預測為主）。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下表列出與關節感染較相關的文獻，優先列出回顧與世代研究。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [36804370](https://pubmed.ncbi.nlm.nih.gov/36804370/) | 2023 | Review | Int J Antimicrob Agents | 多重抗藥菌感染中傳統與新型抗生素的仿單外使用與正式建議比較 |
| [36678359](https://pubmed.ncbi.nlm.nih.gov/36678359/) | 2022 | Review | Pathogens | 類鼻疽的抗生素與噬菌體治療選項 |
| [11869242](https://pubmed.ncbi.nlm.nih.gov/11869242/) | 1997 | Review | Clin Microbiol Infect | 敗血症治療與抗生素臨床試驗的定義 |
| [35146367](https://pubmed.ncbi.nlm.nih.gov/35146367/) | 2021 | Cohort | Le Infezioni in Medicina | 骨關節類鼻疽的回溯性世代研究 |
| [39193962](https://pubmed.ncbi.nlm.nih.gov/39193962/) | 2024 | Cohort | Clin Lab | 幼童骨關節感染的病原分布與抗藥性分析 |
| [39489417](https://pubmed.ncbi.nlm.nih.gov/39489417/) | 2024 | 回溯性回顧 | Indian J Med Microbiol | 22 例肌肉骨骼類鼻疽，所有菌株對 meropenem 敏感 |
| [17433752](https://pubmed.ncbi.nlm.nih.gov/17433752/) | 2007 | Case report | Joint Bone Spine | 2 例產 ESBL 肺炎克雷伯菌化膿性關節炎，以 meropenem 加 amikacin 並配合關節鏡沖洗治療成功 |
| [39380073](https://pubmed.ncbi.nlm.nih.gov/39380073/) | 2024 | Case report | J Med Case Rep | 瀰漫性類鼻疽合併化膿性關節炎，初期被誤診 |
| [37713001](https://pubmed.ncbi.nlm.nih.gov/37713001/) | 2024 | 抗藥性監測 | Eur J Orthop Surg Traumatol | 開發中國家成人非脊椎骨科感染的經驗性抗生素選擇 |
| [33857030](https://pubmed.ncbi.nlm.nih.gov/33857030/) | 2021 | 體外研究 | J Bone Joint Surg Am | meropenem 等抗生素在骨水泥中的熱穩定性與釋放動力學 |

<!-- review:begin hk-lt-20261225-meropenem-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Meropenem 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT05393505](https://clinicaltrials.gov/study/NCT05393505) | Fast-track Blood Test for Suspected Fever by Deficiency of a Kind of White Blood Cells As Main Defense Against Infection | Phase 4 | Unknown | 344 | Queen Mary Hospital | 2022-10-24 – 2025-06-30 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-meropenem-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-65140 | MEROPENEM KABI POWDER FOR SOLUTION FOR INJECTION OR INFUSION 1G | 單一成分 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-40372 | MERONEM FOR INJ | 單一成分 | ZUELLIG PHARMA LIMITED | 有效 |
| HK-66221 | MEROGRAM 500 POWDER FOR SOLUTION FOR INJECTION/INFUSION 500MG | 單一成分 | AUROBINDO PHARMA LIMITED | 有效 |
| HK-61054 | MEROZAN POWDER FOR SOLUTION FOR INJECTION OR INFUSION 1G | 單一成分 | HIND WING CO LTD | 有效 |
| HK-68215 | VABOREM POWDER FOR CONCENTRATE FOR SOLUTION FOR INFUSION 1G/1G | 複方 | A. MENARINI HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 18 張）。

<!-- licenses:end -->

目前含本藥成分的許可證張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。以上僅列出其中 5 張。

<!-- review:begin hk-lic-20261117-meropenem-1 -->

> **查核更正（2026-11-24）**：原文為「目前共有 16 張許可證，全部有效」。已更正：衞生署藥物辦公室註冊藥劑製品名單（2026-11-13 版）另有 HK-69011、HK-69012 屬於本藥的現行註冊（2026-03 版名單之後新增），原本沒有收進本頁資料（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261117-meropenem-1 -->

<!-- review:begin hk-lf-20261225-meropenem-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Meropenem 在資料中有 18 項註冊，其中 18 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | meropenem | 17 |
| 有效成分組合（註冊名單原文） | meropenem; vaborbactam | 1 |
| 註冊證持有商 | FRESENIUS KABI HONG KONG LIMITED | 2 |
| 註冊證持有商 | JINDUN PHARMA (H.K.) LIMITED | 2 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 2 |
| 註冊證持有商 | UNITED ITALIAN CORP (HK) LTD | 2 |
| 註冊證持有商 | AUROBINDO PHARMA LIMITED | 2 |
| 註冊證持有商 | 其餘 5 項 | 8 |
| 製劑類別 | 單一成分 | 17 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 18 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-meropenem-1 -->

## 安全性考量

- **藥物交互作用**：已查得 14 項交互作用，其中屬「嚴重」等級的有 bupropion、iohexol、iopamidol。其餘多為「中度」，包括 picosulfuric acid、聚乙二醇電解質製劑、nitisinone、硫酸鈉、lindane、ethinylestradiol、alpelisib、encorafenib、mycophenolic acid、pemetrexed、teriflunomide。

其他警語與禁忌症資料請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有直接評估 meropenem 治療細菌性關節炎的臨床試驗或研究，現有文獻多為個案與間接資料，證據僅達 L5。
- meropenem 屬廣效抗生素，宜保留給多重抗藥菌感染，應考量抗生素管理原則，不宜僅憑模型預測就擴大使用。

**若要推進需要：**
- 針對細菌性關節炎的前瞻性或對照研究，並與現行標準治療比較
- 取得完整仿單中的警語與禁忌症資料
- 骨關節組織穿透性與給藥方案的藥動學資料
- 評估對抗藥性與抗生素管理的影響

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「目前共有 16 張許可證，全部有效」→「目前含本藥成分的許可證張數與有效張數見本頁快速總」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: meropenem prescribing information, Civica, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b0075b72-c3cc-f844-e053-2a95a90a417f) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 18 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

