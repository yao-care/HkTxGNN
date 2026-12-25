---
layout: default
title: Gefitinib
parent: 僅模型預測 (L5)
nav_order: 410
evidence_level: L5
indication_count: 9
monitor_inn: "GEFITINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "lung benign neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome", "lung germ cell tumor", "pulmonary sulcus neoplasm", "junctional epidermolysis bullosa"]
last_modified_at: 2026-11-24
description: "Gefitinib：預測新適應症為牙齦纖維瘤病 (Fibromatosis, Gingival)（證據等級 L5）。原適應症：非小細胞肺癌、肺癌"
---

# Gefitinib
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

## Gefitinib：從非小細胞肺癌到牙齦纖維瘤病
{: .text-alpha }

## 一句話總結

Gefitinib 是一種 EGFR 酪胺酸激酶抑制劑，知識圖譜記錄其原適應症為非小細胞肺癌與肺癌。
TxGNN 模型預測它可能對 **牙齦纖維瘤病 (Fibromatosis, Gingival)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅屬模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 非小細胞肺癌、肺癌（知識圖譜記錄；本報告彙整的香港許可證資料未載明核准適應症文字） |
| 預測新適應症 | 牙齦纖維瘤病 (Fibromatosis, Gingival) |
| TxGNN 預測分數 | 0.9989 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 11 張／共 11 張） |
| 許可證數 | 11 張（有效 11 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Gefitinib 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「表皮生長因子受體（EGFR）表現於正常細胞與癌細胞的細胞表面，並在細胞生長與增生的過程中扮演一定角色。NSCLC 細胞內的某些 EGFR 活化突變（外顯子 19 缺失或外顯子 21 點突變 L858R）已被確認有助於促進腫瘤細胞生長、阻斷細胞凋亡、增加血管新生因子的產生，以及促進轉移過程。[…] Gefitinib 可逆性地抑制野生型及某些活化突變型 EGFR 的激酶活性，防止與該受體相關之酪胺酸殘基的自體磷酸化，從而抑制進一步的下游訊息傳遞，並阻斷 EGFR 依賴性的增生。」英文原文："The epidermal growth factor receptor (EGFR) is expressed on the cell surface of both normal and cancer cells and plays a role in the processes of cell growth and proliferation. Some EGFR activating mutations (exon 19 deletion or exon 21 point mutation L858R) within NSCLC cells have been identified as contributing to the promotion of tumor cell growth, blocking of apoptosis, increasing the production of angiogenic factors and facilitating the processes of metastasis. […] Gefitinib reversibly inhibits the kinase activity of wild-type and certain activating mutations of EGFR, preventing autophosphorylation of tyrosine residues associated with the receptor, thereby inhibiting further downstream signaling and blocking EGFR-dependent proliferation."（[DailyMed: Iressa (gefitinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=827d60e8-7e07-41b7-c28b-49ef1c4a5a41)，版本日期 2023-02-28；查閱日期 2026-11-19）。根據已知資訊，gefitinib 是 EGFR 酪胺酸激酶抑制劑，在肺癌（尤其是帶有 EGFR 突變者）中的用途已有大量文獻討論，機轉上可能透過 EGFR/ErbB 訊號影響纖維母細胞增生，這是一個合理但**尚未被驗證**的假說。

牙齦纖維瘤病是牙齦結締組織過度增生的疾病。目前沒有資料顯示 EGFR 抑制可改善此病，TxGNN 的高分（0.9989）來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，不是生物學證據，不能視為臨床證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

<!-- review:begin hk-lt-20261225-gefitinib-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Gefitinib 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00076388](https://clinicaltrials.gov/study/NCT00076388) | Iressa Versus Docetaxel (Taxotere) | Phase 3 | Completed | 1440 | Research Site | 2004-02 – 2007-10 |
| [NCT00322452](https://clinicaltrials.gov/study/NCT00322452) | First Line IRESSA™ Versus Carboplatin/Paclitaxel in Asia | Phase 3 | Completed | 1329 | Research Site | 2006-03 – 2010-06 |
| [NCT02411448](https://clinicaltrials.gov/study/NCT02411448) | A Study of Ramucirumab (LY3009806) in Combination With Erlotinib in Previously Untreated Participants With EGFR Mutation-Positive Metastatic NSCLC (RE… | Phase 3 | Active Not Recruiting | 545 | Queen Mary Hospital · Queen Elizabeth Hospital | 2015-05-06 – 2026-12 |
| [NCT01774721](https://clinicaltrials.gov/study/NCT01774721) | ARCHER1050: A Study of Dacomitinib vs. Gefitinib in 1st-Line Treatment Of Advanced NSCLC. | Phase 3 | Completed | 452 | Hong Kong · Shatin | 2013-05-09 – 2022-01-27 |
| [NCT01544179](https://clinicaltrials.gov/study/NCT01544179) | A Study of IRESSA Treatment Beyond Progression in Addition to Chemotherapy Versus Chemotherapy Alone | Phase 3 | Completed | 265 | Research Site | 2012-03-15 – 2019-11-20 |
| [NCT01017874](https://clinicaltrials.gov/study/NCT01017874) | A Study of Alimta/Cisplatin/Gefitinib for Asian Non-smoking Participants With Non Small Cell Lung Cancer | Phase 3 | Completed | 236 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2009-11 – 2014-10 |
| [NCT01466660](https://clinicaltrials.gov/study/NCT01466660) | LUX-Lung 7: A Phase IIb Trial of Afatinib(BIBW2992) Versus Gefitinib for the Treatment of 1st Line EGFR Mutation Positive Adenocarcinoma of the Lung | Phase 2 | Completed | 319 | Queen Mary Hospital · Prince of Wales Hospital | 2011-12-13 – 2019-04-12 |
| [NCT01039948](https://clinicaltrials.gov/study/NCT01039948) | A Phase 1b/2 Study in Asian Subjects With Non-Small Cell Lung Cancer | Phase 1/2 | Completed | 203 | Investigational Site 1 | 2009-12 – 2013-08 |
| [NCT00228488](https://clinicaltrials.gov/study/NCT00228488) | Effect of Iressa With/Without Concurrent Chemoradiotherapy on Tumor Gene Expression Profiles in Patients With Advanced Non-Nasopharyngeal Head and Nec… | Phase 2 | Completed | 60 | Hong Kong | 2004-06 – 2005-12 |
| [NCT03333343](https://clinicaltrials.gov/study/NCT03333343) | Study of EGF816 in Combination With Selected Targeted Agents in EGFR-mutant NSCLC | Phase 1 | Active Not Recruiting | 105 | Novartis Investigative Site | 2018-01-29 – 2027-07-12 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 10 項，表中列出 10 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-gefitinib-1 -->

## 香港上市資訊

香港含本藥成分的許可證皆為單方 gefitinib 製劑（品名皆標示 250 mg 錠劑；張數與狀態見本頁快速總覽與「香港上市資訊」的許可證表），本次彙整資料未載明劑型與核准適應症文字。

<!-- review:begin hk-lic-20261201s-gefitinib-1 -->

> **查核更正（2026-12-01）**：原文為「香港共有 11 張有效的單方 gefitinib 許可證（250 mg 錠劑），本次彙整資料未載明劑型與核准適應症文字。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-gefitinib-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-51753 | IRESSA TAB 250MG | 單一成分 | ASTRAZENECA HONG KONG LIMITED | 有效 |
| HK-66380 | VEIASU TABLETS 250MG | 單一成分 | LOTUS PHARMACEUTICAL HK LIMITED | 有效 |
| HK-66418 | GERITSA TABLETS 250MG | 單一成分 | JACOBSON MARKETING LIMITED | 有效 |
| HK-66918 | APO-GEFITINIB TABLETS 250MG | 單一成分 | HIND WING CO LTD | 有效 |
| HK-66963 | GEFITINIB SANDOZ TABLETS 250MG | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 11 張）。

<!-- licenses:end -->

（另有 6 張許可證未在此列出。）

---

<!-- review:begin hk-lf-20261225-gefitinib-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Gefitinib 在資料中有 11 項註冊，其中 11 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | gefitinib | 11 |
| 註冊證持有商 | LOTUS PHARMACEUTICAL HK LIMITED | 1 |
| 註冊證持有商 | I & C (HONG KONG) LIMITED | 1 |
| 註冊證持有商 | CHEMILL PHARMA LIMITED | 1 |
| 註冊證持有商 | STADA PHARMACEUTICALS (ASIA) LIMITED | 1 |
| 註冊證持有商 | SB PHARMA LIMITED | 1 |
| 註冊證持有商 | 其餘 6 項 | 6 |
| 製劑類別 | 單一成分 | 11 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 11 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-gefitinib-1 -->

## 細胞毒性

gefitinib 屬標靶藥物（EGFR 酪胺酸激酶抑制劑），並非傳統細胞毒性化療藥物。

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（EGFR-TKI） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 肝功能（文獻有嚴重肝毒性報告）、肺部症狀（間質性肺病風險） |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

---

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單文字）**：肝病、膽囊疾病、間質性肺病、肺纖維化、發炎後肺纖維化。
- **藥物交互作用**：共查得 100 筆，以下為中等等級的主要項目：
  - 胃酸抑制劑：famotidine、ranitidine、cimetidine、nizatidine，以及 omeprazole、esomeprazole、pantoprazole、lansoprazole、rabeprazole、dexlansoprazole 等氫離子幫浦抑制劑
  - 其他：clarithromycin、aprepitant、dexamethasone、naltrexone、miconazole、clotrimazole、troglitazone
- **相關文獻提示的風險**：間質性肺病、急性肺炎、嚴重肝毒性、皮膚毒性、QT 延長，其中皮膚毒性對皮膚脆弱類疾病需特別留意。

其他警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 針對牙齦纖維瘤病，沒有任何臨床試驗或文獻，證據等級為 L5，僅有模型預測。
- gefitinib 有間質性肺病與肝毒性等嚴重風險，在缺乏療效證據下不宜推進。

**若要推進需要：**
- 補充 EGFR/ErbB 訊號與牙齦纖維母細胞增生關聯的機轉研究
- 取得 gefitinib 的作用機轉資料與香港仿單的警語、禁忌
- 先以細胞或動物模型做概念驗證，再評估是否有必要進入臨床研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Iressa (gefitinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=827d60e8-7e07-41b7-c28b-49ef1c4a5a41) |
| 2026-12-01 | 「11 張有效單方（250 mg 錠劑）」→「皆為單方（品名 250 mg 錠劑）」＋指向表 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 11 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 10 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

