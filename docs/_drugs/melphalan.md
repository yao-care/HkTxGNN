---
layout: default
title: Melphalan
parent: 僅模型預測 (L5)
nav_order: 560
evidence_level: L5
indication_count: 6
monitor_inn: "MELPHALAN"
predicted_indications: ["female breast carcinoma", "rectum mucinous adenocarcinoma", "colon mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma", "cervical mucinous adenocarcinoma", "endometrial mucinous adenocarcinoma"]
last_modified_at: 2026-11-24
description: "Melphalan：預測新適應症為女性乳癌 (female breast carcinoma)（證據等級 L5）。原適應症：卵巢癌"
---

# Melphalan
{: .fs-9 }

證據等級: **L5** | 預測適應症: **6** 個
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

## Melphalan：從卵巢癌到女性乳癌
{: .text-alpha }

## 一句話總結

Melphalan 是一種烷化劑類化療藥物，在知識圖譜中記錄的原適應症為卵巢癌及相關卵巢腫瘤。
TxGNN 模型預測它可能對**女性乳癌 (female breast carcinoma)** 有效，
目前有 **3 個臨床試驗**和 **20 篇文獻**與此方向相關，但多為高劑量合併幹細胞移植的早期研究或舊文獻。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 卵巢癌（知識圖譜記錄的關聯；香港許可證資料中未載明核准適應症文字） |
| 預測新適應症 | 女性乳癌 (female breast carcinoma) |
| TxGNN 預測分數 | 0.9967 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效 2 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Melphalan 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Melphalan 是一種雙氯乙胺類烷化劑。因此，其細胞毒性似乎與其和 DNA 形成股間交聯的程度有關，可能係經由結合於鳥嘌呤的 N 7 位置。」英文原文："Melphalan is an alkylating agent of the bischloroethylamine type. As a result, its cytotoxicity appears to be related to the extent of its interstrand cross-linking with DNA, probably by binding at the N 7 position of guanine."（[DailyMed: Evomela (melphalan) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69f55869-dc11-408e-8fc7-47634269a52c)，版本日期 2026-09-15；查閱日期 2026-11-19）。不過 Melphalan 屬於雙功能氮芥類烷化劑，一般認為它透過使 DNA（鳥嘌呤 N7、腺嘌呤 N3）交聯，造成 DNA 斷裂並誘發細胞凋亡。這種細胞毒性機制不具腫瘤類型特異性，因此對乳癌有作用在生物學上是合理的。

在乳癌方面，已有高劑量 Melphalan 合併自體幹細胞救援的研究，也有細胞株（MDA-MB-231）與異種移植的前臨床報告顯示抗腫瘤活性。早期還有一項隨機試驗比較 Melphalan 與 vinorelbine 用於蒽環類藥物難治性晚期乳癌。

但這些證據多來自高劑量、需移植支持的晚期患者，與現行標準乳癌治療相比，效益與風險的平衡並不清楚。骨髓抑制與續發性惡性腫瘤是重要顧慮。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00003425](https://clinicaltrials.gov/study/NCT00003425) | Phase 1/2 | 完成 | 25 | 劑量遞增 Melphalan 合併自體幹細胞支持與 amifostine 保護，用於癌症患者；僅支持可行性與毒性評估 |
| [NCT00003086](https://clinicaltrials.gov/study/NCT00003086) | Phase 1/2 | 終止 | 12 | 第 IV 期乳癌雙次序自體骨髓移植合併 Samarium-153；Melphalan 可能為高劑量療程之一，貢獻無法區分 |
| [NCT00523809](https://clinicaltrials.gov/study/NCT00523809) | Phase 2 | 終止 | 5 | 非清髓性異體移植合併 bevacizumab 用於晚期實體瘤；樣本極小，無可解讀的療效訊號 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [7595708](https://pubmed.ncbi.nlm.nih.gov/7595708/) | 1995 | 隨機試驗 | J Clin Oncol | 比較 vinorelbine 與 Melphalan 用於蒽環類難治性晚期乳癌 |
| [6991733](https://pubmed.ncbi.nlm.nih.gov/6991733/) | 1980 | 輔助化療比較 | JAMA | 第 II/III 期乳癌術後比較 Melphalan 與 CFP 方案（173 人） |
| [7042073](https://pubmed.ncbi.nlm.nih.gov/7042073/) | 1982 | 追蹤研究 | Cancer | Melphalan 單藥組早期復發率高於多藥方案 |
| [12189532](https://pubmed.ncbi.nlm.nih.gov/12189532/) | 2002 | Phase II | Bone Marrow Transplant | 轉移性乳癌序貫高劑量 paclitaxel、Melphalan 等療程合併幹細胞支持 |
| [6203662](https://pubmed.ncbi.nlm.nih.gov/6203662/) | 1984 | 單臂研究 | Cancer Chemother Pharmacol | Mitomycin C、Melphalan、methotrexate 組合用於轉移性乳癌，可評估者緩解率 40% |
| [10918405](https://pubmed.ncbi.nlm.nih.gov/10918405/) | 2000 | 單臂研究 | Bone Marrow Transplant | 高劑量 busulfan、Melphalan、thiotepa 作為高風險乳癌鞏固治療（121 人） |
| [12732881](https://pubmed.ncbi.nlm.nih.gov/12732881/) | 2003 | 回溯性研究 | Bone Marrow Transplant | 高劑量 thiotepa、Melphalan、carboplatin 加自體移植，27 位轉移性乳癌患者 |
| [9404925](https://pubmed.ncbi.nlm.nih.gov/9404925/) | 1997 | Phase I-II | Bone Marrow Transplant | 高劑量 Melphalan、mitoxantrone、carboplatin 用於晚期卵巢或乳癌 |
| [7602368](https://pubmed.ncbi.nlm.nih.gov/7602368/) | 1995 | Review | J Clin Oncol | 靜脈高劑量 Melphalan 的臨床藥理與試驗回顧 |
| [37596331](https://pubmed.ncbi.nlm.nih.gov/37596331/) | 2023 | 前臨床（體外） | Sci Rep | 薑黃素合併 Melphalan 使 MDA-MB-231 乳癌細胞週期停滯並凋亡 |

<!-- review:begin hk-lt-20261225-melphalan-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Melphalan 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03217812](https://clinicaltrials.gov/study/NCT03217812) | A Study of VELCADE (Bortezomib) Melphalan-Prednisone (VMP) Compared to Daratumumab in Combination With VMP (D-VMP), in Participants With Previously Un… | Phase 3 | Completed | 220 | Queen Mary Hospital University of Hong Kong | 2017-11-23 – 2024-03-08 |
| [NCT05477589](https://clinicaltrials.gov/study/NCT05477589) | Studying Conditioning Regimen In Pediatric Transplantation - AML , SCRIPT-AML | Phase 3 | Recruiting | 170 | Department of Pediatrics and Adolescent Medicine, Hong King Children's Hospital | 2022-06-07 – 2033-12-30 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-melphalan-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-03792 | ALKERAN TAB 2MG | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-37994 | ALKERAN FOR INJ 50MG | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-melphalan-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Melphalan 在資料中有 2 項註冊，其中 2 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | melphalan | 1 |
| 有效成分組合（註冊名單原文） | melphalan (as hydrochloride) | 1 |
| 註冊證持有商 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 2 |
| 製劑類別 | 單一成分 | 2 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 2 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-melphalan-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（氮芥類烷化劑） |
| 骨髓抑制風險 | 高（高劑量療程需幹細胞支持） |
| 致吐性分級 | 請參考原廠仿單 |
| 監測項目 | 全血球計數（CBC，含分類與血小板）、肝腎功能 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單內容）：腎臟疾病、血小板減少、貧血、白血球減少、嗜中性球低下、顆粒球缺乏症、溶血性貧血、間質性肺病、肺纖維化、藥物性肝損傷、血管炎等。
- **續發性惡性腫瘤風險**：文獻指出烷化劑（含 Melphalan）續發惡性腫瘤，尤其急性白血病的比率偏高。
- **藥物交互作用**（共 100 筆，列出部分）：
  - 中度：Amphotericin B（含脂質複合物、膽固醇硫酸鹽及脂質體劑型）
  - 輕度：Cimetidine、Levofloxacin、硫酸鋅、葡萄糖酸鋅
  - 等級未明：Lansoprazole、Dolasetron、Granisetron、Famotidine、阿斯匹靈、Pantoprazole、Morphine、Metformin、Omeprazole、Vancomycin、Prednisone、Simvastatin

仿單的警語與禁忌資料尚未取得，詳細內容請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 已有針對乳癌的臨床試驗與多篇文獻，包含一項與 vinorelbine 的隨機比較試驗，但多為早期研究、高劑量移植情境與舊文獻；Melphalan 並非現行乳癌標準治療，效益風險不明。
- 骨髓抑制與續發性惡性腫瘤風險顯著，且其他預測適應症（黏液性腺癌類）僅有模型分數，應維持 Hold。

**若要推進需要：**
- 取得香港仿單的警語、禁忌與核准適應症文字
- 補充詳細作用機轉資料
- 與現行標準乳癌療法進行效益風險比較，並系統性評估高劑量療程的長期療效
- 制定骨髓抑制與續發性惡性腫瘤的監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Evomela (melphalan) prescribing information, Acrotech Biopharma Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69f55869-dc11-408e-8fc7-47634269a52c) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 2 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

