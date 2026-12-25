---
layout: default
title: Maraviroc
parent: 僅模型預測 (L5)
nav_order: 553
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Maraviroc：預測新適應症為多發性內分泌腫瘤 (Multiple Endocrine Neoplasia)（證據等級 L5）。原適應症：資料未收錄"
monitor_inn: "Maraviroc"
predicted_indications: ["multiple endocrine neoplasia", "acne (disease)", "primary cutaneous T-cell lymphoma", "pediatric systemic lupus erythematosus", "primary cutaneous T-cell non-Hodgkin lymphoma", "primary cutaneous B-cell lymphoma", "candidiasis", "complement component 4a deficiency", "cytomegalovirus infection", "HER2 positive breast carcinoma"]
---

# Maraviroc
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

## Maraviroc：從 HIV 感染到多發性內分泌腫瘤
{: .text-alpha }

## 一句話總結

Maraviroc 是 CCR5 拮抗劑，在香港以 CELSENTRI 錠劑 150mg 取得許可上市。本次資料中未收錄核准適應症文字。
TxGNN 模型預測它可能對**多發性內分泌腫瘤 (Multiple Endocrine Neoplasia)** 有效，但目前**沒有臨床試驗和文獻**支持，屬於純模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未收錄（香港許可證未載明核准適應症文字） |
| 預測新適應症 | 多發性內分泌腫瘤 (Multiple Endocrine Neoplasia) |
| TxGNN 預測分數 | 0.9982 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Maraviroc 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Maraviroc是一種HIV-1抗病毒藥物。[…] Maraviroc屬於一類稱為CCR5輔助受體拮抗劑的治療藥物。Maraviroc選擇性地與存在於細胞膜上的人類趨化激素受體CCR5結合，阻止CCR5嗜性HIV-1進入細胞所必需的HIV-1 gp120與CCR5之間的交互作用。」英文原文："Maraviroc is an HIV-1 antiviral drug. […] Maraviroc is a member of a therapeutic class called CCR5 co-receptor antagonists. Maraviroc selectively binds to the human chemokine receptor CCR5 present on the cell membrane, preventing the interaction of HIV-1 gp120 and CCR5 necessary for CCR5-tropic HIV-1 to enter cells."（[DailyMed: Selzentry (maraviroc) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3c52dddd-0457-41cd-99e0-d30d4fd00ec5)，版本日期 2023-11-10；查閱日期 2026-11-19）。已知 Maraviroc 是 CCR5 拮抗劑，透過阻斷 CCR5 受體發揮作用。

然而，多發性內分泌腫瘤主要由 MEN1 或 RET 基因驅動，目前並未確立 CCR5 在其發病機轉中的角色，因此**未發現直接的機轉關聯**。TxGNN 的高分（0.9982）僅屬計算預測，沒有任何試驗或文獻佐證，應謹慎看待。

### 其他排名較前的預測（供參考）

| 排名 | 預測疾病 | 分數 | 證據等級 | 說明 |
|------|---------|------|---------|------|
| 2 | 痤瘡 | 0.9976 | L5 | 僅為推測：CCR5 陽性 T 細胞與巨噬細胞參與發炎性皮膚浸潤，但無痤瘡相關資料 |
| 3 | 原發性皮膚 T 細胞淋巴瘤 | 0.9972 | L5 | 僅有一篇 ACKR1 趨化因子網絡的綜述，屬間接概念支持，未測試 maraviroc |
| 4 | 兒童全身性紅斑狼瘡 | 0.9971 | L5 | CCR5 表現於活化 T 細胞，有理論依據，但無研究 |
| 10 | HER2 陽性乳癌 | 0.9922 | L4 | 前臨床研究顯示自分泌 CCL5 透過 ERK 路徑介導 trastuzumab 抗藥性；CCL5 經由 CCR5 傳訊，阻斷 CCR5 是合理的研究假設 |

其中 **HER2 陽性乳癌**是機轉上最連貫的假設，列為「研究問題」；其餘多為推測或僅有間接支持。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

針對首位預測（多發性內分泌腫瘤）目前無相關文獻。

---

<!-- review:begin hk-lt-20261225-maraviroc-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Maraviroc 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT07668505](https://clinicaltrials.gov/study/NCT07668505) | Anti-inflammation Treatment for Idiopathic Inflammatory Myopathies | Phase 4 | Not Yet Recruiting | 10 | Prince of Wales Hospital | 2026-09-01 – 2029-08-31 |
| [NCT00426660](https://clinicaltrials.gov/study/NCT00426660) | Expanded Access Program for Maraviroc At Multiple Centers | Phase 3 | Completed | 1047 | Department of Medicine Queen Elizabeth Hospital | 2007-02 – 2010-06 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 2 項，表中列出 2 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-maraviroc-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-56798 | CELSENTRI TAB 150MG | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |

<!-- licenses:end -->

製造商：GlaxoSmithKline Limited；單方製劑（狀態見上表）。

<!-- review:begin hk-lic-20261201s-maraviroc-1 -->

> **查核更正（2026-12-01）**：原文為「狀態：有效（單方）。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-maraviroc-1 -->

---

<!-- review:begin hk-lf-20261225-maraviroc-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Maraviroc 在資料中有 1 項註冊，其中 1 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | maraviroc | 1 |
| 註冊證持有商 | GLAXOSMITHKLINE LIMITED | 1 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 1 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-maraviroc-1 -->

## 安全性考量

- **知識圖譜標示的潛在禁忌／風險疾病**（來自藥物－疾病關聯，非仿單內容）：肝病（含藥物性肝損傷、慢性 B 型與 C 型肝炎）、腎臟疾病（含慢性腎衰竭、末期腎病）、冠狀動脈疾病與心肌梗塞／心肌缺血、姿勢性低血壓與姿勢性直立心搏過速症候群、多系統萎縮、膽囊疾病、血紅素病變、感染性疾病。
- **藥物交互作用**：共查得 93 筆，其中重大 (Major) 交互作用包括 **Clarithromycin**。中度 (Moderate) 交互作用例如 Aprepitant、Dexamethasone、Cimetidine、Eliglustat、Naltrexone、Clotrimazole、Miconazole、Cobicistat、Deferasirox 等。

其餘警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 首位預測（多發性內分泌腫瘤）僅有模型分數，沒有試驗、文獻或機轉支持，證據等級為 L5。
- 安全性方面，肝、腎與心血管相關風險以及多項藥物交互作用需要審慎評估。

**若要推進需要：**
- 取得香港仿單的警語、禁忌與核准適應症
- 補充 Maraviroc 的作用機轉資料
- 針對 CCR5 與 MEN 的關聯進行前臨床驗證
- 若要優先探索，可考慮機轉較連貫的方向（如 HER2 陽性乳癌的 CCL5/CCR5 抗藥性假設），先進行前臨床研究

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Selzentry (maraviroc) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3c52dddd-0457-41cd-99e0-d30d4fd00ec5) |
| 2026-12-01 | 「狀態：有效（單方）。…」→「單方製劑（狀態見上表）。…」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 1 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 2 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

