---
layout: default
title: Tamoxifen
parent: 僅模型預測 (L5)
nav_order: 848
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Tamoxifen"
predicted_indications: ["mammary Paget disease", "Ehrlich tumor carcinoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
description: "Tamoxifen：預測新適應症為Mammary Paget disease（證據等級 L5）。香港藥劑製品註冊：14 張（有效 14 張）"
---

# Tamoxifen
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Tamoxifen: Mammary Paget disease
{: .text-alpha }

## 一句話總結

Tamoxifen 是選擇性雌激素受體調節劑，原本用於治療女性乳癌（包括浸潤性乳管癌）。
目前有 **30 餘個相關臨床試驗**（含多個已完成的 Phase 3 RCT）和 **20 篇文獻**（含多篇 RCT）支持這個方向。

> 說明：TxGNN 預測的排名第 1 適應症為乳腺佩吉特氏病 (mammary Paget disease)，但其證據僅為間接（1 個關聯性低的試驗與個案報告，證據等級 L4，決策為 Hold）。因此本報告改以證據最充分的乳腺原位癌為主軸，並在結論附上其他預測適應症的比較。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Mammary Paget disease |
| TxGNN 預測分數 | 0.9969 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 14 張／共 14 張） |
| 許可證數 | 14 張（有效 14 張） |
| 建議決策 | Proceed with Guardrails |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Tamoxifen 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Tamoxifen 是一種雌激素促效劑／拮抗劑。Tamoxifen 與雌激素競爭結合雌激素受體，可導致乳房組織中依賴雌激素受體訊息傳遞的生長減少。Tamoxifen 已對異種移植於小鼠體內的人類乳癌細胞株顯示抗腫瘤活性。」英文原文："Tamoxifen is an estrogen agonist/antagonist. Tamoxifen competes with estrogen for binding to the estrogen receptor, which can result in a decrease in estrogen receptor signaling-dependent growth in breast tissue. Tamoxifen has demonstrated antitumor activity against human breast cancer cell lines xenografted in mice."（[DailyMed: Soltamox (tamoxifen citrate) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6ff055-590c-41e6-9530-1fdf04cdbd02)，版本日期 2021-11-29；查閱日期 2026-11-19）。根據已知資訊，Tamoxifen 是選擇性雌激素受體調節劑（SERM），在乳腺組織中拮抗雌激素受體（ER）訊號，這是它治療荷爾蒙受體陽性乳癌的既有機轉。

乳腺原位癌（DCIS）是浸潤性乳癌的前驅病變，與原適應症同屬乳腺上皮腫瘤。在荷爾蒙受體陽性的 DCIS 中，阻斷雌激素訊號可降低同側及對側的復發風險。因此這個預測較接近乳癌範疇內的延伸，而非全新疾病的重新定位。

---

## 臨床試驗證據

以下列出與 tamoxifen 最相關的試驗（共 10 個，依相關性與完成度挑選）：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT06982313](https://clinicaltrials.gov/study/NCT06982313) | N/A | 完成 | 1545 | TAM-01 低劑量 tamoxifen（5 mg/日）長期追蹤與三項研究合併分析，用於 DCIS／高風險病變 |
| [NCT01357772](https://clinicaltrials.gov/study/NCT01357772) | Phase 3 | 進行中（不再招募） | 500 | 安慰劑對照，低劑量 tamoxifen 用於乳腺上皮內腫瘤的長期追蹤 |
| [NCT00072462](https://clinicaltrials.gov/study/NCT00072462) | Phase 3 | 完成 | 2980 | IBIS-II DCIS：tamoxifen 對比 anastrozole 用於 DCIS 術後 |
| [NCT00053898](https://clinicaltrials.gov/study/NCT00053898) | Phase 3 | 完成 | 3104 | Anastrozole 對比 tamoxifen，用於接受腫瘤切除加放療的 DCIS 停經後患者 |
| [NCT00003857](https://clinicaltrials.gov/study/NCT00003857) | Phase 3 | 完成 | 636 | 低風險 DCIS：放療對比觀察（可搭配 tamoxifen） |
| [NCT04046159](https://clinicaltrials.gov/study/NCT04046159) | Phase 3 | 未知 | 810 | 低風險 ER 陽性 DCIS：放療對比低劑量 tamoxifen（非劣效性） |
| [NCT00952731](https://clinicaltrials.gov/study/NCT00952731) | Phase 2 | 完成 | 27 | 經皮 4-羥基 tamoxifen 對比口服 tamoxifen，用於術前 DCIS |
| [NCT02993159](https://clinicaltrials.gov/study/NCT02993159) | Phase 2 | 完成 | 100 | 口服 tamoxifen 對比經皮 4-羥基 tamoxifen，用於術前 DCIS |
| [NCT05941520](https://clinicaltrials.gov/study/NCT05941520) | Phase 2 | 招募中 | 80 | Acolbifene 對比低劑量 tamoxifen（5 mg），用於停經前高風險女性 |
| [NCT00290745](https://clinicaltrials.gov/study/NCT00290745) | Phase 1/2 | 完成 | 79 | Tamoxifen 或 letrozole 作為 DCIS 的初始荷爾蒙治療 |

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [36917758](https://pubmed.ncbi.nlm.nih.gov/36917758/) | 2023 | RCT | J Clin Oncol | TAM-01 十年追蹤：低劑量 tamoxifen 用於乳腺非浸潤性腫瘤，預防復發 |
| [30973790](https://pubmed.ncbi.nlm.nih.gov/30973790/) | 2019 | RCT | J Clin Oncol | 低劑量 tamoxifen 預防乳腺上皮內腫瘤的局部與對側復發（安慰劑對照） |
| [9747868](https://pubmed.ncbi.nlm.nih.gov/9747868/) | 1998 | RCT | J Natl Cancer Inst | NSABP P-1：tamoxifen 用於預防乳癌 |
| [21398619](https://pubmed.ncbi.nlm.nih.gov/21398619/) | 2011 | RCT | J Natl Cancer Inst | NSABP B-17 與 B-24 兩項 DCIS 試驗中，侵襲性同側乳房腫瘤復發的長期結果 |
| [25605856](https://pubmed.ncbi.nlm.nih.gov/25605856/) | 2015 | RCT | J Clin Oncol | RTOG 9804：良好風險 DCIS 放療對比觀察 |
| [34406870](https://pubmed.ncbi.nlm.nih.gov/34406870/) | 2021 | RCT | J Clin Oncol | NRG/RTOG 9804 長期報告，以同側乳房復發為主要結果 |
| [20071685](https://pubmed.ncbi.nlm.nih.gov/20071685/) | 2010 | 系統性回顧 | J Natl Cancer Inst | DCIS 發生率、治療與預後的系統性回顧 |
| [25023044](https://pubmed.ncbi.nlm.nih.gov/25023044/) | 2014 | 系統性回顧／統合分析 | Breast | Cochrane：DCIS 術後使用 tamoxifen 的統合分析 |
| [23076938](https://pubmed.ncbi.nlm.nih.gov/23076938/) | 2012 | 系統性回顧 | Cochrane Database Syst Rev | DCIS 術後 tamoxifen 是否帶來獲益 |
| [26555555](https://pubmed.ncbi.nlm.nih.gov/26555555/) | 2015 | 系統性回顧／統合分析 | BMC Cancer | DCIS 不同治療的長期局部復發與乳癌死亡率 |

---

<!-- review:begin hk-lt-20261225-tamoxifen-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Tamoxifen 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT05161195](https://clinicaltrials.gov/study/NCT05161195) | Roll-over Study to Allow Continued Access to Ribociclib | Phase 4 | Active Not Recruiting | 134 | Novartis Investigative Site | 2022-07-07 – 2030-08-14 |
| [NCT05514054](https://clinicaltrials.gov/study/NCT05514054) | A Study of Imlunestrant Versus Standard Endocrine Therapy in Participants With Early Breast Cancer | Phase 3 | Active Not Recruiting | 8000 | Queen Mary Hospital | 2022-10-04 – 2032-03 |
| [NCT00038467](https://clinicaltrials.gov/study/NCT00038467) | Randomized Trial Of Exemestane Versus Continued Tamoxifen In Postmenopausal Women With Early Breast Cancer | Phase 3 | Completed | 4740 | Pfizer Investigational Site | 1998-02 – 2013-03 |
| [NCT06492616](https://clinicaltrials.gov/study/NCT06492616) | A Study of Elacestrant Versus Standard Endocrine Therapy in Women and Men With ER+,HER2-, Early Breast Cancer With High Risk of Recurrence | Phase 3 | Active Not Recruiting | 4556 | Hong Kong Sanatorium & Hospital (HKSH) · Pamela Youde Nethersole Eastern Hospital · Queen Mary Hospital - Clinical Oncology，另有 1 間 | 2024-09-27 – 2032-10 |
| [NCT04852887](https://clinicaltrials.gov/study/NCT04852887) | De-Escalation of Breast Radiation Trial for Hormone Sensitive, HER-2 Negative, Oncotype Recurrence Score Less Than or Equal to 18 Breast Cancer (DEBRA… | Phase 3 | Recruiting | 1670 | Pamela Youde Nethersole Eastern Hospital | 2021-06-23 – 2041-07 |
| [NCT02278120](https://clinicaltrials.gov/study/NCT02278120) | Study of Efficacy and Safety in Premenopausal Women With Hormone Receptor Positive, HER2-negative Advanced Breast Cancer | Phase 3 | Completed | 672 | Novartis Investigative Site | 2014-11-20 – 2023-04-20 |
| [NCT00003424](https://clinicaltrials.gov/study/NCT00003424) | Tamoxifen in Treating Patients With Primary Liver Cancer | Phase 3 | Completed | 300 | Prince of Wales Hospital | 1997-04 – 2009-08 |
| [NCT02333370](https://clinicaltrials.gov/study/NCT02333370) | A Phase Ib Dose Escalation Study of the Combination of LEE011 With Letrozole and Dose Expansion of LEE011 With Hormonal Therapy for the Treatment of P… | Phase 1 | Completed | 88 | Novartis Investigative Site | 2015-02-04 – 2022-09-29 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 8 項，表中列出 8 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-tamoxifen-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-19529 | NOLVADEX-D TAB 20MG | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |
| HK-36024 | TAMOXIFEN TAB 20MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-29460 | TAMOPLEX TAB 20MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-64015 | TAMOXIFEN SANDOZ TABLETS 20MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-65772 | ZYMOPLEX TABLETS 20MG | 單一成分 | LSB (HK) LIMITED | 有效 |

上表列出其中 5 張（共 14 張）。

<!-- licenses:end -->

香港含本藥成分的許可證皆為單方製劑（張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表），規格含 10 mg 與 20 mg。

<!-- review:begin hk-lic-20261201s-tamoxifen-1 -->

> **查核更正（2026-12-01）**：原文為「香港共有 14 張有效單方許可證（皆為有效，無已註銷），規格含 10 mg 與 20 mg。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-tamoxifen-1 -->

---

<!-- review:begin hk-lf-20261225-tamoxifen-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Tamoxifen 在資料中有 14 項註冊，其中 14 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | tamoxifen (as citrate) | 14 |
| 註冊證持有商 | SANDOZ HONG KONG LIMITED | 4 |
| 註冊證持有商 | LSB (HK) LIMITED | 2 |
| 註冊證持有商 | JACOBSON MARKETING LIMITED | 2 |
| 註冊證持有商 | STAR MEDICAL SUPPLIES LTD | 1 |
| 註冊證持有商 | ASTRAZENECA HONG KONG LIMITED | 1 |
| 註冊證持有商 | 其餘 4 項 | 4 |
| 製劑類別 | 單一成分 | 14 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 14 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-tamoxifen-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 荷爾蒙／標靶類（SERM），非傳統細胞毒性化療藥物 |
| 骨髓抑制風險 | 低；知識圖譜顯示血小板低下與白血球低下為禁忌相關疾病，用藥期間仍需監測 |
| 致吐性分級 | 低 |
| 監測項目 | CBC（含血小板、白血球）、肝功能、血鈣；婦科症狀與子宮內膜監測 |
| 處置防護 | 請參考原廠仿單的處置規範 |

---

## 安全性考量

- **知識圖譜標示的禁忌相關疾病**（非仿單文字）：血小板低下、高血鈣、腎鈣質沉著症、磷代謝疾病、中風及腦血管疾病、腦梗塞、肺栓塞、白血球低下、視覺障礙、失明。
- **藥物交互作用**：共查得 100 筆。主要（Major）交互作用包括 bupropion、lorcaserin、cimetidine、dolasetron、eliglustat、cisapride、dexfenfluramine、fenfluramine；中度包括 famotidine、loperamide、aprepitant、dexamethasone、clarithromycin、granisetron、levofloxacin 等。

香港仿單的警語與禁忌資料尚未取得，詳細內容請參考原廠仿單。

---

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 乳腺原位癌有多個已完成的 Phase 3 RCT 與長期追蹤（TAM-01、IBIS-II、NSABP B-24 等）支持 tamoxifen，證據等級 L1。
- 此適應症屬乳癌範疇的延伸，而非全新疾病（tamoxifen 在香港的註冊情況見本頁快速總覽與許可證表）。

<!-- review:begin hk-lic-20261201s-tamoxifen-2 -->

> **查核更正（2026-12-01）**：原文為「此適應症屬乳癌範疇的延伸，而非全新疾病，且 tamoxifen 在香港已有 14 張有效許可證。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-tamoxifen-2 -->

**若要推進需要：**
- 取得香港仿單的警語與禁忌資料，完成安全性篩選（目前為阻斷性資料缺口）。
- 補齊作用機轉（MOA）資料。
- 限定使用於 ER 陽性疾病；評估血栓栓塞與子宮內膜癌風險；考慮低劑量方案（5 mg/日）以改善耐受性。
- 用藥前評估 CYP2D6 與藥物交互作用，特別是上列 Major 交互作用藥物。

**其他預測適應症比較：**

| 預測適應症 | 證據等級 | 決策 | 備註 |
|-----------|---------|------|------|
| 乳腺佩吉特氏病 (mammary Paget disease) | L5 | Hold | 僅有個案報告與外科系列，效益為間接 |
| 雌激素受體陽性乳癌 | L1 | Proceed with Guardrails | 實質為原適應症（on-label） |
| 侵襲性管狀乳癌 | L4 | Hold | 屬已核准 ER 陽性乳癌的亞型，無專屬試驗 |
| 荷爾蒙抗性乳癌 | L3 | Research Question | 僅有小型試驗，僅支持組合策略的假說 |
| 基底樣乳癌 | L5 | Hold | 多為 ER 陰性，機轉不符 |
| Ehrlich 腫瘤癌 | L5 | Hold | 小鼠模型，非人類適應症 |

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Soltamox (tamoxifen citrate) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6ff055-590c-41e6-9530-1fdf04cdbd02) |
| 2026-12-01 | 「14 張有效單方（皆有效、無註銷）」→「皆為單方」＋指向表；規格保留 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-01 | 「已有 14 張有效許可證」→「有註冊藥劑製品（見快速總覽與表）」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 14 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 8 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

