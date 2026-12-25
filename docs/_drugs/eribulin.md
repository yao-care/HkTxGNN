---
layout: default
title: Eribulin
parent: 僅模型預測 (L5)
nav_order: 335
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "ERIBULIN"
predicted_indications: ["autosomal recessive familial Mediterranean fever", "dermatofibrosarcoma protuberans", "pleural mesothelioma", "malignant peritoneal mesothelioma", "pleural adenomatoid tumor", "pleural biphasic mesothelioma", "fibroblastic neoplasm", "pleural epithelioid mesothelioma", "heart fibrosarcoma"]
description: "Eribulin：預測新適應症為Autosomal recessive familial Mediterranean fever（證據等級 L5）。香港藥劑製品註冊：3 張（有效 3 張）"
---

# Eribulin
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

## Eribulin: Autosomal recessive familial Mediterranean fever
{: .text-alpha }

## 一句話總結

Eribulin 是一種微管動力學抑制劑，原本用於脂肪肉瘤治療。
TxGNN 模型的預測排名第一為**自體隱性家族性地中海熱**，但該預測完全沒有臨床證據支持。
本報告以證據最完整的**纖維母細胞腫瘤 (Fibroblastic Neoplasm)** 為主要評估對象，目前有 **1 個臨床試驗**和 **8 篇文獻**，其中多數為前臨床研究。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Autosomal recessive familial Mediterranean fever |
| TxGNN 預測分數 | 0.9982 |
| 證據等級 | L5（此判定依據報告內的候選分級，見下方說明） |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Proceed with Guardrails（僅限纖維母細胞腫瘤／孤立性纖維性腫瘤方向的研究性推進） |

**說明：** 納入的 Phase 2 試驗人數少（16 人），結果數據未提供，嚴格依本報告的等級規則（需已完成的 Phase 2/3 RCT）可能偏高，保守看待應視為 L2 至 L4 之間。其餘 9 個預測中，7 個為 L5 或 L4 且皆為 Hold。

## 為什麼這個預測合理？

根據美國 FDA 核准的 Eribulin 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Eribulin 抑制微管的生長期，而不影響其縮短期，並將微管蛋白隔離成無功能的聚集體。Eribulin 經由以微管蛋白為基礎的抗有絲分裂機轉發揮作用，導致 G 2 /M 細胞週期阻斷、有絲分裂紡錘體破壞，並在長時間有絲分裂阻斷後，最終導致細胞凋亡性死亡。」英文原文："Eribulin inhibits the growth phase of microtubules without affecting the shortening phase and sequesters tubulin into nonproductive aggregates. Eribulin exerts its effects via a tubulin-based antimitotic mechanism leading to G 2 /M cell-cycle block, disruption of mitotic spindles, and, ultimately, apoptotic cell death after prolonged mitotic blockage."（[DailyMed: Halaven (eribulin mesylate) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=31ce4750-ded5-4a0b-95e9-f229fa6bc822)，版本日期 2025-11-07；查閱日期 2026-11-19）。根據已知資訊，Eribulin 是微管動力學抑制劑，屬於抗有絲分裂的細胞毒性藥物，已被證實可用於晚期脂肪肉瘤，並在其他軟組織肉瘤中顯示活性。

纖維母細胞腫瘤（包括孤立性纖維性腫瘤、纖維肉瘤）與脂肪肉瘤同屬軟組織肉瘤／間質腫瘤，在組織學類別上有關聯。已完成的 Phase 2 試驗 ERASING（NCT03840772）在晚期孤立性纖維性腫瘤中測試 Eribulin。前臨床研究也顯示 Eribulin 對纖維肉瘤細胞株（HT1080）有活性，並探討了抗藥性機制，以及與重組甲硫胺酸酶（rMETase）的協同作用。

需注意的限制：試驗規模小，結果未提供；前臨床資料僅為體外或異種移植模型；單臂設計為推測，資料中並未確認。

**其他預測新適應症（皆無直接證據）：**

| 預測疾病 | 分數 | 等級 | 備註 |
|---|---|---|---|
| 家族性地中海熱 | 0.9982 | L5 | 與秋水仙素同為微管相關，但 Eribulin 毒性大（嗜中性白血球減少、神經病變），不適合長期用於自體發炎疾病 |
| 隆突性皮膚纖維肉瘤 | 0.9966 | L4 | 僅有一般軟組織肉瘤化療綜述，主要以手術與 imatinib 治療 |
| 胸膜間皮瘤 | 0.9951 | L5 | 抗有絲分裂藥物（如 vinorelbine）有部分活性，無 Eribulin 資料 |
| 惡性腹膜間皮瘤 | 0.9947 | L5 | 同上，且罕見 |
| 卵巢黏液樣脂肪肉瘤 | 0.9947 | L4 | 由已核准的脂肪肉瘤適應症外推，無部位特異性資料 |
| 胸膜腺瘤樣瘤 | 0.9946 | L5 | 多為良性，不宜全身性化療 |
| 胸膜雙相型間皮瘤 | 0.9937 | L5 | 肉瘤樣成分理論上可能有反應 |
| 胸膜上皮樣間皮瘤 | 0.9935 | L5 | 僅為模型預測 |
| 心臟纖維肉瘤 | 0.9935 | L4 | 極罕見，僅間接外推 |

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT03840772](https://clinicaltrials.gov/study/NCT03840772) | Phase 2 | 已完成 | 16 | ERASING 研究：Eribulin 用於晚期孤立性纖維性腫瘤；2019-07 開始，2024-09 完成；結果數據未提供 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [38136399](https://pubmed.ncbi.nlm.nih.gov/38136399/) | 2023 | Review | Cancers | 腦膜外孤立性纖維性腫瘤的診斷與治療回顧 |
| [28284173](https://pubmed.ncbi.nlm.nih.gov/28284173/) | 2017 | 前臨床（異種移植） | Eur J Cancer | 病人來源的孤立性纖維性腫瘤異種移植模型顯示，trabectedin 或 Eribulin 可能有效 |
| [38423656](https://pubmed.ncbi.nlm.nih.gov/38423656/) | 2024 | 前臨床（體外） | Anticancer Res | rMETase 與 Eribulin 對纖維肉瘤細胞有顯著協同作用，對正常纖維母細胞則無 |
| [39197933](https://pubmed.ncbi.nlm.nih.gov/39197933/) | 2024 | 前臨床（體外） | Anticancer Res | rMETase 使高度抗藥的 HT1080 纖維肉瘤細胞對 Eribulin 的效力提高 16 倍 |
| [40295012](https://pubmed.ncbi.nlm.nih.gov/40295012/) | 2025 | 前臨床（體外／裸鼠） | In Vivo | 超抗藥的 HT1080 細胞惡性度更高，但 Eribulin 合併甲硫胺酸限制在裸鼠中有協同抑制效果 |
| [39625530](https://pubmed.ncbi.nlm.nih.gov/39625530/) | 2024 | 前臨床（細胞株建立） | Human Cell | 建立黏液纖維肉瘤細胞株 SMU-MFS，供新療法研發 |
| [34383271](https://pubmed.ncbi.nlm.nih.gov/34383271/) | 2021 | 前臨床（細胞株建立） | Human Cell | 建立黏液纖維肉瘤細胞株 NCC-MFS4-C1 |
| [35906852](https://pubmed.ncbi.nlm.nih.gov/35906852/) | 2023 | 病例報告 | Genes Chromosomes Cancer | 惡性周邊神經鞘瘤使用 entrectinib 的反應，與 Eribulin 無直接關係，相關性低 |

另有隆突性皮膚纖維肉瘤方向的綜述 [27434055](https://pubmed.ncbi.nlm.nih.gov/27434055/)（2016，Cancer，軟組織肉瘤化療），未提供 DFSP 特異性 Eribulin 數據。

<!-- review:begin hk-lt-20261225-eribulin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Eribulin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01454934](https://clinicaltrials.gov/study/NCT01454934) | A Randomized, Open-label, Multicenter, Phase 3 Study to Compare the Efficacy and Safety of Eribulin With Treatment of Physician's Choice in Subjects W… | Phase 3 | Completed | 540 | Hong Kong | 2011-12-09 – 2016-05-02 |
| [NCT01104155](https://clinicaltrials.gov/study/NCT01104155) | Eribulin Mesylate in Combination With Intermittent Erlotinib in Patients With Previously Treated, Advanced Non-Small Cell Lung Cancer | Phase 2 | Completed | 123 | Hong Kong | 2010-02-22 – 2017-01-18 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-eribulin-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-61632 | HALAVEN SOLUTION FOR INJECTION 0.88MG/2ML | 單一成分 | EISAI (HONG KONG) COMPANY LIMITED | 有效 |
| HK-65349 | HALAVEN SOLUTION FOR INJECTION 0.88MG/2ML | 單一成分 | EISAI (HONG KONG) COMPANY LIMITED | 有效 |
| HK-68262 | EBUNAT SOLUTION FOR INJECTION 0.88MG/2ML | 單一成分 | I & C (HONG KONG) LIMITED | 有效 |

<!-- licenses:end -->

<!-- review:begin hk-lf-20261225-eribulin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Eribulin 在資料中有 3 項註冊，其中 3 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | eribulin (as mesilate) | 3 |
| 註冊證持有商 | EISAI (HONG KONG) COMPANY LIMITED | 2 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 1 |
| 製劑類別 | 單一成分 | 3 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 3 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-eribulin-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（微管動力學抑制劑） |
| 致吐性分級 | 低至中度（依藥物類別判斷，請參考仿單） |
| 監測項目 | CBC（含分類）、肝腎功能、電解質（鉀）、心電圖（QT） |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

## 安全性考量

- **知識圖譜標示的風險疾病／狀況**（非仿單文字）：長 QT 症候群（含家族性）、血小板減少、低鉀血症、嗜中性白血球減少、顆粒球缺乏、周邊神經系統疾病與周邊神經病變、便祕。
- **藥物交互作用**：共查得 100 筆，以下為部分範例。
  - 重大 (Major)：Dolasetron、Cisapride（皆與 QT 延長風險相關）。
  - 中等 (Moderate)：Ondansetron、Palonosetron、Clarithromycin、Levofloxacin、Metronidazole、Tinidazole、Famotidine、Loperamide、Rosuvastatin、Simvastatin，以及多種瀉劑（Bisacodyl、Lactulose、Lactitol、聚乙二醇、Picosulfuric acid、Sodium sulfate、Castor oil）。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**（僅限纖維母細胞腫瘤／孤立性纖維性腫瘤方向）

**理由：**
- 纖維母細胞腫瘤有 1 個已完成的 Phase 2 試驗，並有前臨床支持，且 Eribulin 在香港已上市、在脂肪肉瘤已有基礎。但試驗僅 16 人且結果未取得，證據仍有限。
- 其餘 9 個預測缺乏直接證據，皆維持 Hold。排名第 1 的家族性地中海熱在毒性與機轉上均不合理，不建議推進。

**若要推進需要：**
- 取得 NCT03840772（ERASING）的完整結果（反應率、無惡化存活期、安全性）。
- 補齊作用機轉資料與仿單警語、禁忌症（目前缺漏，屬阻擋性資料缺口）。
- 確認香港各許可證的核准適應症文字。
- 建立血液學、神經病變與 QT 間期的監測計畫，並審視與 QT 延長藥物的併用。
- 評估是否需要更大規模或對照的研究。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Halaven (eribulin mesylate) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=31ce4750-ded5-4a0b-95e9-f229fa6bc822) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 3 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

