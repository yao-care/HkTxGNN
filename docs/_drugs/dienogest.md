---
layout: default
title: Dienogest
parent: 僅模型預測 (L5)
nav_order: 275
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Dienogest：預測新適應症為閉經 (Amenorrhea)（證據等級 L5）。原適應症：香港許可證資料未提供適應症文字（文獻顯示臨床上用於子宮內膜異位症）"
monitor_inn: "DIENOGEST"
predicted_indications: ["amenorrhea (disease)", "primary ovarian failure", "breast fibrocystic disease", "isolated growth hormone deficiency", "symptomatic form of fragile X syndrome in female carrier", "blepharophimosis-epicanthus inversus-ptosis", "hypogonadotropic hypogonadism with or without anosmia", "partial trisomy/tetrasomy of the short arm of chromosome 5", "blepharophimosis-epicanthus inversus-ptosis due to 3q23 rearrangement syndrome", "partial trisomy/tetrasomy of the short arm of chromosome 18"]
---

# Dienogest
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

## Dienogest：從子宮內膜異位症相關用途到閉經
{: .text-alpha }

## 一句話總結

Dienogest 是一種第四代黃體素類藥物；香港的註冊張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表。
TxGNN 模型預測它可能對**閉經 (Amenorrhea)** 有效，但目前**沒有臨床試驗**，僅有 **7 篇相關文獻**，且多為間接證據，只能視為研究假說。

<!-- review:begin hk-lic-20261201s-dienogest-1 -->

> **查核更正（2026-12-01）**：原文為「Dienogest 是一種第四代黃體素類藥物，在香港已有 5 張有效許可證。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-dienogest-1 -->

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證資料未提供適應症文字（文獻顯示臨床上用於子宮內膜異位症） |
| 預測新適應症 | 閉經 (Amenorrhea) |
| TxGNN 預測分數 | 0.9971 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Dienogest 作用機轉（非官方翻譯）：「不明」。英文原文："Unknown"（[ChEMBL CHEMBL1201864 (dienogest): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201864)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，Dienogest 是 19-去甲睪固酮衍生的黃體素，具有強效黃體素活性與抗排卵作用，並會抑制內源性雌二醇。

文獻指出，閉經是 Dienogest 治療子宮內膜異位症時常見的藥物效應，所以兩者的關聯主要是「副作用或藥效表現」，而不是治療標的。

從機轉上看，這個預測的合理性有限。閉經常與低雌激素狀態有關，而 Dienogest 會進一步降低雌激素，可能使情況惡化。只有在雌激素充足的續發性閉經中，黃體素誘發的撤退性出血才可能有作用，但目前沒有直接證據支持。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [39090694](https://pubmed.ncbi.nlm.nih.gov/39090694/) | 2024 | 系統性回顧/統合分析 | BMC Pharmacol Toxicol | 整理 Dienogest 的不良反應與發生率，用於子宮內膜異位症與子宮腺肌症 |
| [29161960](https://pubmed.ncbi.nlm.nih.gov/29161960/) | 2018 | 回溯性世代研究 | Reprod Sci | 514 位卵巢子宮內膜瘤女性長期使用 Dienogest 2 mg，評估療效、安全性與復發率 |
| [34405378](https://pubmed.ncbi.nlm.nih.gov/34405378/) | 2022 | Review | Rev Endocr Metab Disord | 子宮內膜異位症的荷爾蒙治療與內分泌背景 |
| [41329046](https://pubmed.ncbi.nlm.nih.gov/41329046/) | 2026 | 藥理/機轉研究 | Eur J Contracept Reprod Health Care | 2 mg Dienogest 有高抑制率，支持其用於子宮內膜異位症 |
| [40543564](https://pubmed.ncbi.nlm.nih.gov/40543564/) | 2025 | Review | J Pediatr Adolesc Gynecol | 苗勒氏管異常的進階影像視覺化與手術規劃 |
| [34918698](https://pubmed.ncbi.nlm.nih.gov/34918698/) | 2021 | 病例報告 | Medicine | 多囊卵巢症候群患者的卵巢顆粒細胞瘤 |
| [42438810](https://pubmed.ncbi.nlm.nih.gov/42438810/) | 2026 | 病例報告 | JCEM Case Rep | 服用 Dienogest 後雌激素變化，使原發性副甲狀腺機能亢進顯現 |

以上文獻多數談的是 Dienogest 用於子宮內膜異位症，沒有直接證明它能治療閉經。

---

<!-- review:begin hk-lt-20261225-dienogest-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Dienogest 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02385448](https://clinicaltrials.gov/study/NCT02385448) | Comparing the Use of Dienogest and Combined Oral Contraceptive Pills (Microgynon) to Reduce the Risk of Recurrence of Endometriotic Cyst After Conserv… | Phase 4 | Unknown | 144 | Queen Mary Hospital | 2015-02 – 2019-02 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-dienogest-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-60781 | VISANNE TAB 2MG | 單一成分 | BAYER HEALTHCARE LIMITED | 有效 |
| HK-68772 | ENDOSAFE TABLETS 2MG | 單一成分 | LOTUS PHARMACEUTICAL HK LIMITED | 有效 |
| HK-67958 | DIENOGEST TEVA TABLETS 2MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-68699 | DIENOPIL TABLETS 2MG | 單一成分 | DKSH HONG KONG LIMITED | 有效 |
| HK-59784 | QLAIRA TAB | 複方 | BAYER HEALTHCARE LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-dienogest-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Dienogest 在資料中有 5 項註冊，其中 5 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | dienogest | 4 |
| 有效成分組合（註冊名單原文） | dienogest; estradiol valerate; lactose | 1 |
| 註冊證持有商 | BAYER HEALTHCARE LIMITED | 2 |
| 註冊證持有商 | LOTUS PHARMACEUTICAL HK LIMITED | 1 |
| 註冊證持有商 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITED | 1 |
| 註冊證持有商 | DKSH HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 4 |
| 製劑類別 | 複方 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 5 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-dienogest-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自 TxGNN 知識圖譜，並非仿單文字）：高血壓、癲癇、焦慮與神經症、紫質症、腎臟疾病、肝臟與膽囊疾病、甲狀腺功能低下、系統性紅斑狼瘡、氣喘、糖尿病（含酮酸中毒）、高三酸甘油脂血症、高鈣血症與腎鈣化、女性乳癌、血栓性靜脈炎等。
- **藥物交互作用**：共 37 筆紀錄，已列出的 20 筆中包括多項高風險（Major）交互作用，如 Sugammadex、Griseofulvin、Bexarotene、Brigatinib、Dabrafenib、Encorafenib。另有多項中度（Moderate）交互作用，如 Linaclotide、Metreleptin、Prucalopride、Adalimumab、Anakinra 等。
- **其他提醒**：文獻中的病例報告提到，Dienogest 改變雌激素狀態後，可能影響鈣代謝。

完整警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 雖然 TxGNN 分數很高，但沒有任何臨床試驗，文獻也只有間接證據。閉經本身是 Dienogest 的藥效表現，用它來治療閉經在機轉上有疑慮，還可能加重低雌激素狀態。

**若要推進需要：**
- 取得香港衛生署核准適應症與仿單的警語、禁忌資料
- 補齊詳細的作用機轉資料
- 釐清目標族群（例如雌激素充足的續發性閉經），並做直接的文獻或機轉評估
- 評估低雌激素風險（如骨質流失）與前述禁忌疾病、藥物交互作用的影響
- 若仍有價值，先設計小規模探索性研究，再考慮進一步開發

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL1201864 (dienogest): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201864) |
| 2026-12-01 | 「已有 5 張有效許可證」→ 指向快速總覽與許可證表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 5 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

