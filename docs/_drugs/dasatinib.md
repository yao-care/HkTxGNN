---
layout: default
title: Dasatinib
parent: 高證據等級 (L1-L2)
nav_order: 248
evidence_level: L2
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "DASATINIB"
predicted_indications: ["Ewing sarcoma", "liposarcoma", "fibromatosis, gingival", "dermatofibrosarcoma protuberans", "ovarian myxoid liposarcoma", "ganglioneuroblastoma (disease)", "vertebral anomalies and variable endocrine and T-cell dysfunction", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung"]
description: "Dasatinib：預測新適應症為尤文氏肉瘤 (Ewing sarcoma)（證據等級 L2）。香港藥劑製品註冊：23 張（有效 21 張）"
---

# Dasatinib
{: .fs-9 }

證據等級: **L2** | 預測適應症: **9** 個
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

## Dasatinib: 尤文氏肉瘤 (Ewing sarcoma)
{: .text-alpha }

## 一句話總結

Dasatinib 是一種口服多標靶酪胺酸激酶抑制劑，原本用於 BCR-ABL1 陽性的慢性骨髓性白血病（含急性母細胞期）。
TxGNN 模型預測它可能對**尤文氏肉瘤 (Ewing sarcoma)** 有效，目前有 **2 個臨床試驗**和 **10 篇文獻**與此方向相關。但證據以前臨床研究為主，已有的 2 期試驗顯示單藥在此亞型並未成功。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 尤文氏肉瘤 (Ewing sarcoma) |
| TxGNN 預測分數 | 0.9990 |
| 證據等級 | L2（依資料彙整的評等；但該等級主要來自一項非尤文氏肉瘤專屬的 2 期試驗，實際證據偏弱，詳見下文） |
| 香港上市 | 上市中（有效許可證 21 張／共 23 張） |
| 許可證數 | 23 張（有效 21 張） |
| 建議決策 | Hold（列為研究性問題） |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Dasatinib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Dasatinib在奈莫耳濃度下可抑制下列激酶：BCR-ABL、SRC家族（SRC、LCK、YES、FYN）、c-KIT、EPHA2及PDGFRβ。根據模型研究，預測dasatinib可與ABL激酶的多種構形結合。」英文原文："Dasatinib, at nanomolar concentrations, inhibits the following kinases: BCR-ABL, SRC family (SRC, LCK, YES, FYN), c-KIT, EPHA2, and PDGFRβ. Based on modeling studies, dasatinib is predicted to bind to multiple conformations of the ABL kinase."（[DailyMed: Sprycel (dasatinib) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4764f37b-c9e6-4ede-bcc2-8a03b7c521df)，版本日期 2026-10-16；查閱日期 2026-11-19）。不過依文獻，dasatinib 是 BCR-ABL 與 SRC 家族激酶的抑制劑，同時也抑制 KIT 與 PDGFR。

尤文氏肉瘤是好發於青少年與年輕成人的骨與軟組織腫瘤。多項前臨床研究顯示，Src/FAK 訊號參與尤文氏肉瘤細胞的侵襲、遷移與 invadopodia 形成（PMID 18202781、27566104、31521948、35655525）。因此，以 SRC 抑制劑阻斷這條路徑在機轉上說得通。

但要注意：一項針對晚期肉瘤的 2 期研究顯示，dasatinib 單藥在尤文氏肉瘤與橫紋肌肉瘤亞型**未能成功**（見 PMID 35655525 的回顧）。因此較合理的方向是合併療法，而非單藥。

---

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00788125](https://clinicaltrials.gov/study/NCT00788125) | Phase 1/2 | 已終止 | 7 | 兒童病人使用 dasatinib 合併 ifosfamide、carboplatin、etoposide；僅收 7 人即終止，提供的安全性或療效資訊極少 |
| [NCT00464620](https://clinicaltrials.gov/study/NCT00464620) | Phase 2 | 完成 | 366 | dasatinib 單藥用於晚期肉瘤，評估反應率與 6 個月無惡化存活率；非尤文氏肉瘤專屬，未提供亞型層級的結果 |

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [42804591](https://pubmed.ncbi.nlm.nih.gov/42804591/) | 2026 | 描述性病例系列 | J Pediatr Hematol Oncol | 以 RIST 方案（rapamycin、irinotecan、dasatinib、temozolomide）治療復發性尤文氏肉瘤的單中心經驗 |
| [35655525](https://pubmed.ncbi.nlm.nih.gov/35655525/) | 2022 | Review | Sarcoma | 探討 FAK-Src 複合體作為標靶；指出 dasatinib 單藥在尤文氏肉瘤與橫紋肌肉瘤的 2 期研究中失敗 |
| [26170970](https://pubmed.ncbi.nlm.nih.gov/26170970/) | 2015 | Review | Oncol Lett | Src 訊號在肉瘤中的角色，並討論其作為藥物標靶的可行性 |
| [18202781](https://pubmed.ncbi.nlm.nih.gov/18202781/) | 2008 | 前臨床（體外） | Oncol Rep | dasatinib 抑制神經母細胞瘤與尤文氏肉瘤細胞株的增殖與遷移 |
| [17363602](https://pubmed.ncbi.nlm.nih.gov/17363602/) | 2007 | 前臨床（體外） | Cancer Res | dasatinib 抑制多種肉瘤細胞株的遷移與侵襲，並誘導依賴 SRC 的骨肉瘤細胞凋亡 |
| [27566104](https://pubmed.ncbi.nlm.nih.gov/27566104/) | 2016 | 前臨床（體外） | Neoplasia | 微環境壓力透過 Src 促進尤文氏肉瘤的侵襲與細胞遷移 |
| [31521948](https://pubmed.ncbi.nlm.nih.gov/31521948/) | 2019 | 前臨床（體外） | Neoplasia | Tenascin C 與 Src 協同促進尤文氏肉瘤 invadopodia 形成 |

---

<!-- review:begin hk-lt-20261225-dasatinib-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Dasatinib 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT06855810](https://clinicaltrials.gov/study/NCT06855810) | Newly-diagnosed Pediatric T-cell ALL Protocol | Phase 2/3 | Recruiting | 610 | Hong Kong Children's Hospital | 2025-03-11 – 2031-06 |
| [NCT07493408](https://clinicaltrials.gov/study/NCT07493408) | Asciminib & Standard-of-Care Integration in Maintenance Therapy for POST Allogeneic Stem Cell Transplant (Allo-HSCT) of Patient With Ph+ B-ALL or Blas… | Phase 2 | Not Yet Recruiting | 45 | The University of Hong Kong | 2026-03-30 – 2037-12-31 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-dasatinib-1 -->

## 香港上市資訊

香港含本藥成分的 dasatinib 許可證皆為單一成分，其中 HK-64479、HK-64480 已註銷；張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表。以下列出 5 張主要許可證（資料中未收錄劑型與核准適應症文字）：

<!-- review:begin hk-lic-20261117-dasatinib-1 -->

> **查核更正（2026-11-24）**：原文為「香港共有 20 張有效的單一成分 dasatinib 許可證，無已註銷者。」。已更正：HK-64479、HK-64480 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 已更正：衞生署藥物辦公室註冊藥劑製品名單（2026-11-13 版）另有 HK-69074、HK-69075、HK-69076 屬於本藥的現行註冊（2026-03 版名單之後新增），原本沒有收進本頁資料（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-dasatinib-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-55803 | SPRYCEL TAB 70MG | 單一成分 | BRISTOL-MYERS SQUIBB PHARMA (HK) LTD | 有效 |
| HK-55804 | SPRYCEL TAB 50MG | 單一成分 | BRISTOL-MYERS SQUIBB PHARMA (HK) LTD | 有效 |
| HK-55805 | SPRYCEL TAB 20MG | 單一成分 | BRISTOL-MYERS SQUIBB PHARMA (HK) LTD | 有效 |
| HK-66653 | DASATINIB SANDOZ TABLETS 20MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-67501 | DASATINIB TEVA TABLETS 20MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |

上表列出其中 5 張（共 23 張）。

<!-- licenses:end -->

其餘許可證包括 Apo-Dasatinib（Hind Wing）、Stada、Teva、Sandoz、Scigen（DCH Auriga）與 Jindun 的學名藥，規格涵蓋 20 mg、50 mg、70 mg。

---

<!-- review:begin hk-lf-20261225-dasatinib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Dasatinib 在資料中有 23 項註冊，其中 21 項仍在現行名單，2 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | dasatinib | 21 |
| 註冊證持有商 | DCH AURIGA (HONG KONG) LIMITED - HEALTHCARE DIVISION | 6 |
| 註冊證持有商 | HIND WING CO LTD | 3 |
| 註冊證持有商 | BRISTOL-MYERS SQUIBB PHARMA (HK) LTD | 3 |
| 註冊證持有商 | STADA PHARMACEUTICALS (ASIA) LIMITED | 3 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 3 |
| 註冊證持有商 | 其餘 1 項 | 3 |
| 製劑類別 | 單一成分 | 21 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 21 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-dasatinib-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（多標靶酪胺酸激酶抑制劑） |
| 骨髓抑制風險 | 資料中未提供詳細數據；知識圖譜顯示血小板減少、嗜中性白血球減少、顆粒球缺乏症、貧血為列入禁忌的相關疾病，需特別留意 |
| 致吐性分級 | 請參考原廠仿單 |
| 監測項目 | 建議監測全血球計數（CBC）、肝功能、心電圖（QT 間期）與體液滯留徵象 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

---

## 安全性考量

- **知識圖譜標示的禁忌相關疾病**（來自藥物與疾病關聯資料，非仿單原文）：長 QT 症候群（含家族性）、尖端扭轉型心室頻脈、肝病、膽囊疾病、血小板減少、嗜中性白血球減少、顆粒球缺乏症、貧血、充血性心衰竭、心肌梗塞、冠狀動脈血栓、血色素病變、活動性消化性潰瘍、腦內出血、心包積液。
- **藥物交互作用**：共查得 100 筆，以下為主要項目。
  - **重大 (Major)**：famotidine、ranitidine、cimetidine、rabeprazole、omeprazole（降低胃酸的藥物可能降低 dasatinib 吸收）；dexamethasone；acetylsalicylic acid；clarithromycin
  - **中度 (Moderate)**：hydrocortisone、budesonide、loperamide、aprepitant、bisacodyl、magnesium oxide、aluminum hydroxide、calcium carbonate、saxagliptin 等

香港仿單的警語與禁忌尚未取得，詳細內容請參考原廠仿單。

---

## 結論與下一步

**決策：Hold（列為研究性問題）**

**理由：**
- 尤文氏肉瘤的證據主要為前臨床研究，唯一的肉瘤 2 期試驗並非尤文氏專屬，且文獻指出單藥在此亞型失敗。TxGNN 分數很高（0.9990），但不足以支持臨床推進。
- 較新穎的方向是 KIT 驅動疾病，如核心結合因子急性骨髓性白血病（CBF-AML）的 3 期研究（PMID 41490515）。

**若要推進需要：**
- 取得 RIST 等合併方案的前瞻性臨床數據，並確認尤文氏肉瘤亞型的療效
- 取得 dasatinib 的作用機轉資料與香港仿單的警語與禁忌
- 針對心血管（QT 延長、心衰竭、心包積液）與血液學風險擬定監測計畫，特別是兒童與青年族群
- 評估與抑酸劑、CYP3A4 抑制劑等重大交互作用的管理方式
- 若想尋找更有利的新適應症，可另行評估 CBF-AML（KIT 突變）方向

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「香港共有 20 張有效的單一成分 dasatinib 許可證，無已註銷者。」→「香港含本藥成分的 dasatinib 許可證皆為單一成分，其」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Sprycel (dasatinib) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4764f37b-c9e6-4ede-bcc2-8a03b7c521df) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 21 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

