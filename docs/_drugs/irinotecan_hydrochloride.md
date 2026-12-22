---
layout: default
title: Irinotecan Hydrochloride
parent: 僅模型預測 (L5)
nav_order: 570
evidence_level: L5
indication_count: 1
drugbank_id: DB00762
monitor_inn: "Irinotecan"
predicted_indications: ["female breast carcinoma"]
last_modified_at: 2026-12-22
description: "Irinotecan Hydrochloride：預測新適應症為女性乳癌 (female breast carcinoma)（證據等級 L5）。香港藥劑製品註冊：16 張（有效 16 張）"
---

# Irinotecan Hydrochloride
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Irinotecan Hydrochloride: 女性乳癌 (female breast carcinoma)
{: .text-alpha }

## 一句話總結

Irinotecan Hydrochloride 是一種抗腫瘤藥物，香港已有多張單方注射許可證。
TxGNN 模型預測它可能對**女性乳癌 (female breast carcinoma)** 有效。
目前有 **9 個臨床試驗**（皆為早期試驗或探索性試驗）和 **20 篇文獻**與此方向相關，但尚無直接針對乳癌的後期確證性研究。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 女性乳癌 (female breast carcinoma) |
| TxGNN 預測分數 | 0.9908 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 16 張／共 16 張） |
| 許可證數 | 16 張（有效 16 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Irinotecan Hydrochloride 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Irinotecan是喜樹鹼的衍生物。喜樹鹼類藥物與拓撲異構酶I特異性相互作用；拓撲異構酶I通過誘導可逆的單鏈斷裂來釋放DNA的扭轉張力。Irinotecan及其活性代謝物SN-38與拓撲異構酶I-DNA複合物結合，阻止這些單鏈斷裂的重新連接。」英文原文："Irinotecan is a derivative of camptothecin. Camptothecins interact specifically with the enzyme topoisomerase I, which relieves torsional strain in DNA by inducing reversible single-strand breaks. Irinotecan and its active metabolite SN-38 bind to the topoisomerase I-DNA complex and prevent religation of these single-strand breaks."（[DailyMed: Camptosar (irinotecan hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e518dfc6-7e93-4fee-a66c-51e1ab71c056)，版本日期 2026-05-12；查閱日期 2026-12-22）。根據文獻摘要，irinotecan 是喜樹鹼 (camptothecin) 類藥物，抑制細胞核內的拓撲異構酶 I，在 DNA 複製的 S 期造成雙股 DNA 斷裂，進而殺死快速分裂的腫瘤細胞。其活性代謝物 SN-38 也被用作抗體藥物複合體的毒性載荷。

在乳癌領域，已有數項與 irinotecan 或 SN-38 相關的研究方向：
- Sacituzumab govitecan 以 SN-38 作為載荷，已被研究用於三陰性乳癌及 HR+/HER2- 轉移性乳癌（如 TROPiCS-02）。但這些是另一種藥物（抗體藥物複合體），不能直接視為 irinotecan 本身的療效證據。
- 臨床前資料顯示，mitomycin 可上調拓撲異構酶 I，與 irinotecan 序貫使用可能有協同作用，不過 irinotecan 單獨在乳癌的活性僅屬「邊際」。
- 脂質體 irinotecan 在 HER2 陰性乳癌合併腦轉移的 2 期研究（PHENOMENAL）已有報告，但本報告彙整的資料未提供其結果摘要。

整體而言，機轉上具合理性，但現有證據多屬早期試驗、綜述與相關藥物的研究，仍不足以支持 irinotecan 用於乳癌的療效。

## 臨床試驗證據

以下為本報告彙整資料中的相關試驗，皆為 Phase 1、Phase 2 或探索性試驗，均為合併治療或多腫瘤籃式設計。

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00004095](https://clinicaltrials.gov/study/NCT00004095) | Phase 1 | 完成 | 38 | Irinotecan 併用 gemcitabine 於不可切除或轉移性實體腫瘤的劑量研究 |
| [NCT00031681](https://clinicaltrials.gov/study/NCT00031681) | Phase 1 | 完成 | 41 | UCN-01 併用 irinotecan，後段僅收治三陰性乳癌 |
| [NCT00083148](https://clinicaltrials.gov/study/NCT00083148) | Phase 1 | 完成 | 12 | Irinotecan 後接 capecitabine 用於晚期乳癌，評估副作用與劑量 |
| [NCT05453825](https://clinicaltrials.gov/study/NCT05453825) | Phase 2 | 未知 | 180 | Navicixizumab 單用或併用 paclitaxel／irinotecan，包含三陰性乳癌組 |
| [NCT02419495](https://clinicaltrials.gov/study/NCT02419495) | Phase 1 | 終止 | 221 | Selinexor 併用多種標準化療或免疫療法於晚期惡性腫瘤 |
| [NCT03678883](https://clinicaltrials.gov/study/NCT03678883) | Phase 2 | 進行中（不再招募） | 350 | 9-ING-41（GSK-3β 抑制劑）單用或併用化療於難治性腫瘤 |
| [NCT06840886](https://clinicaltrials.gov/study/NCT06840886) | Phase 1 | 招募中 | 426 | PHST001 單用或併用抗癌療法於晚期實體腫瘤 |
| [NCT06769425](https://clinicaltrials.gov/study/NCT06769425) | Phase 1 | 招募中 | 157 | HS-10502（PARP1 抑制劑）併用治療於晚期實體腫瘤 |
| [NCT05238831](https://clinicaltrials.gov/study/NCT05238831) | Early Phase 1 | 撤回 | 0 | 精準醫療導向的適應性治療可行性試驗 |

## 文獻證據

以下文獻多為綜述，或針對 sacituzumab govitecan 等相關藥物的研究，並非直接評估 irinotecan 於乳癌。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [41371050](https://pubmed.ncbi.nlm.nih.gov/41371050/) | 2026 | Phase 2 | Eur J Cancer | 脂質體 irinotecan 用於 HER2 陰性乳癌合併腦轉移（PHENOMENAL），可穿透血腦屏障 |
| [32223649](https://pubmed.ncbi.nlm.nih.gov/32223649/) | 2020 | Phase 3 試驗設計 | Future Oncol | TROPiCS-02：sacituzumab govitecan 用於 HR+/HER2- 轉移性乳癌（相關藥物） |
| [12800602](https://pubmed.ncbi.nlm.nih.gov/12800602/) | 2003 | Review | Oncology (Williston Park) | Mitomycin 與 irinotecan 序貫使用於晚期乳癌的理論依據，單藥活性屬邊際 |
| [9726101](https://pubmed.ncbi.nlm.nih.gov/9726101/) | 1998 | Review | Oncology (Williston Park) | Irinotecan 在淋巴瘤、白血病及乳癌等多種腫瘤的廣泛抗腫瘤活性概述 |
| [25944802](https://pubmed.ncbi.nlm.nih.gov/25944802/) | 2015 | Phase 1 | Clin Cancer Res | Sacituzumab govitecan 於多種轉移性實體腫瘤的首次人體試驗（相關藥物） |
| [28558150](https://pubmed.ncbi.nlm.nih.gov/28558150/) | 2017 | 臨床研究 | Cancer | Sacituzumab govitecan 的安全性與藥動學（相關藥物） |
| [31398063](https://pubmed.ncbi.nlm.nih.gov/31398063/) | 2019 | Review | Expert Rev Anticancer Ther | Sacituzumab govitecan 用於三陰性乳癌（相關藥物） |
| [39768216](https://pubmed.ncbi.nlm.nih.gov/39768216/) | 2024 | Review | Cells | Sacituzumab govitecan 用於難治性三陰性乳癌（相關藥物） |
| [41931218](https://pubmed.ncbi.nlm.nih.gov/41931218/) | 2026 | Review | Drugs | Trastuzumab deruxtecan 與 sacituzumab govitecan 於乳癌的序貫使用藥理學探討 |
| [31208270](https://pubmed.ncbi.nlm.nih.gov/31208270/) | 2019 | Review | mAbs | 以 SN-38（irinotecan 活性代謝物）為載荷的抗 TROP-2 抗體藥物複合體 |

## 香港上市資訊

香港共有 16 張單方 irinotecan 許可證，皆為有效狀態，劑型皆為輸注用濃縮液。以下列出 5 張主要許可證，其餘請以官方登記為準。

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-42884 | CAMPTO CONC FOR INFUSION 20MG/ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-58690 | IRINOTESIN CONCENTRATE FOR INF 40MG/2ML | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-58691 | IRINOTESIN CONCENTRATE FOR INF 100MG/5ML | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-62947 | IRINOTECAN HYDROCHLORIDE CONCENTRATE FOR SOLUTION FOR INFUSION 100MG/5ML | 單一成分 | CONTROLLED MEDICATIONS LIMITED | 有效 |
| HK-62948 | IRINOTECAN HYDROCHLORIDE CONCENTRATE FOR SOLUTION FOR INFUSION 40MG/2ML | 單一成分 | CONTROLLED MEDICATIONS LIMITED | 有效 |

上表列出其中 5 張（共 16 張）。

<!-- licenses:end -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（拓撲異構酶 I 抑制劑，喜樹鹼類） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項（一般包含血液學參數及肝腎功能） |
| 處置防護 | 屬細胞毒性藥物，應依細胞毒性藥物處置規範操作 |

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有任何研究直接且確證性地評估 irinotecan 本身用於女性乳癌，現有試驗多為早期、多腫瘤或併用設計，文獻則以相關藥物（sacituzumab govitecan）及綜述為主，因此證據等級僅為 L5。
- 機轉上合理，且有脂質體 irinotecan 於 HER2 陰性乳癌腦轉移的 2 期研究，值得持續追蹤，但仍不足以支持推進。

**若要推進需要：**
- 取得 PHENOMENAL 2 期研究與 NCT00083148 等乳癌試驗的完整結果。
- 確認 irinotecan 在特定乳癌亞型（如三陰性、HER2 陰性合併腦轉移）的療效訊號。
- 補充作用機轉資料與香港仿單的警語、禁忌症。
- 針對乳癌族群設計安全性監測計畫，並評估與現行標準治療相比的定位。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Camptosar (irinotecan hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e518dfc6-7e93-4fee-a66c-51e1ab71c056) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Camptosar (irinotecan hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e518dfc6-7e93-4fee-a66c-51e1ab71c056) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

