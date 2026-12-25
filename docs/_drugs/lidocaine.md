---
layout: default
title: Lidocaine
parent: 僅模型預測 (L5)
nav_order: 530
evidence_level: L5
indication_count: 10
monitor_inn: "Lidocaine"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "papillary conjunctivitis", "rosacea conjunctivitis", "exposure keratitis", "atopic conjunctivitis", "conjunctival disorder", "nephrotic syndrome", "non-human animal disease", "tinea corporis", "sporadic idiopathic steroid-resistant nephrotic syndrome"]
last_modified_at: 2026-11-24
description: "Lidocaine：預測新適應症為點狀上皮角膜結膜炎 (Punctate Epithelial Keratoconjunctivitis)（證據等級 L5）."
---

# Lidocaine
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

## Lidocaine：從皮膚炎與神經痛等適應症到點狀上皮角結膜炎
{: .text-alpha }

## 一句話總結

Lidocaine 是常見的局部麻醉藥（鈉離子通道阻斷劑），知識圖譜中記錄的相關用途包括皮膚炎、神經痛、疥瘡、痔瘡等。
TxGNN 模型預測分數最高的新適應症為**點狀上皮角膜結膜炎 (Punctate Epithelial Keratoconjunctivitis)**，但該疾病目前**沒有任何臨床試驗或文獻**直接支持。
在整體預測清單中，證據相對較多的是**結膜疾病 (Conjunctival Disorder)**（2 個臨床試驗、20 篇文獻），但這些研究多屬眼科手術麻醉或名稱相近的頭痛症候群，並非直接研究以 Lidocaine 治療結膜疾病。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 知識圖譜記錄的相關用途 | 皮膚炎、神經痛、疥瘡、痔瘡、尿道炎、早洩、疱疹後神經痛等（來自知識圖譜，非核准適應症） |
| 預測新適應症 | 點狀上皮角膜結膜炎 (Punctate Epithelial Keratoconjunctivitis) |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 114 張／共 114 張） |
| 許可證數 | 114 張（有效 114 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Lidocaine 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Lidocaine hydrochloride透過提高心室於舒張期的電刺激閾值而發揮抗心律不整作用。在一般治療劑量下，lidocaine hydrochloride不會改變心肌收縮力、全身動脈壓或絕對不反應期。」英文原文："Lidocaine hydrochloride exerts an antiarrhythmic effect by increasing the electrical stimulation threshold of the ventricle during diastole. In usual therapeutic doses, lidocaine hydrochloride produces no change in myocardial contractility, in systemic arterial pressure, or in absolute refractory period."（[DailyMed: Lidocaine Hydrochloride And Dextrose (lidocaine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f21512ea-c7c3-4766-b976-b2c0b5616bf0)，版本日期 2026-02-20；查閱日期 2026-11-19）。根據已知資訊，Lidocaine 屬於鈉離子通道阻斷劑，常以局部眼用麻醉的形式使用，機轉上可能緩解眼表疼痛等症狀。

點狀上皮角膜結膜炎是眼表發炎性疾病，Lidocaine 的可能角色僅限於症狀緩解（減輕眼表疼痛）。然而，局部麻醉藥可能對角膜上皮產生毒性，因此是否具有疾病修飾作用缺乏支持，且可能有害。

其他排名靠前的預測（乳突狀結膜炎、酒糟性結膜炎、異位性結膜炎）同樣只有間接推論，例如透過感覺神經與神經性發炎訊號調節。異位性結膜炎有一篇前臨床研究指出神經與杯狀細胞的關聯可能促進過敏性結膜炎，提供了間接的生物學合理性，但尚無臨床試驗。

---

## 臨床試驗證據

針對首位預測（點狀上皮角膜結膜炎），目前無相關臨床試驗登記。

以下為排名第 6 的「結膜疾病」相關試驗，僅供背景參考，兩者均屬眼科手術麻醉，並非疾病治療：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT05978687](https://clinicaltrials.gov/study/NCT05978687) | Phase 4 | 完成 | 41 | 比較 Lidocaine 眼用凝膠與結膜下 Xylocaine 注射於翼狀贅片切除術的麻醉效果；屬既有麻醉用途 |
| [NCT01350024](https://clinicaltrials.gov/study/NCT01350024) | 不適用 | 完成 | 34 | 比較兩種局部麻醉方式於眼瞼下垂手術的術後疼痛；與結膜疾病相關性有限 |

---

## 文獻證據

首位預測（點狀上皮角膜結膜炎）無相關文獻。以下為其他預測疾病中較相關的文獻：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [18989343](https://pubmed.ncbi.nlm.nih.gov/18989343/) | 2009 | RCT | Eye | 比較 2% Lidocaine 凝膠與 1% Tetracaine 滴劑用於翼狀贅片手術的麻醉效果（結膜疾病） |
| [29135709](https://pubmed.ncbi.nlm.nih.gov/29135709/) | 2018 | 先導研究 | Cornea | 比較結膜下注射與 2%、5% Lidocaine 凝膠於翼狀贅片手術的麻醉效果 |
| [15799734](https://pubmed.ncbi.nlm.nih.gov/15799734/) | 2005 | 臨床研究 | Acta Ophthalmol Scand | 評估 2% Lidocaine 凝膠作為翼狀贅片手術局部麻醉劑的效果 |
| [16954710](https://pubmed.ncbi.nlm.nih.gov/16954710/) | 2006 | 臨床研究 | Ophthalmologica | 黏稠 Lidocaine 用於翼狀贅片術後疼痛控制 |
| [37819721](https://pubmed.ncbi.nlm.nih.gov/37819721/) | 2023 | 前臨床 | JCI Insight | 神經與杯狀細胞關聯透過快速抗原通過促進過敏性結膜炎（異位性結膜炎） |
| [8039024](https://pubmed.ncbi.nlm.nih.gov/8039024/) | 1994 | 人體生理實驗 | Clin Exp Allergy | 鼻腔麻醉對鼻過敏原激發後淚液功能的影響（異位性結膜炎） |
| [33361408](https://pubmed.ncbi.nlm.nih.gov/33361408/) | 2021 | 前瞻性開放標籤研究／統合分析 | J Neurol Neurosurg Psychiatry | SUNCT/SUNA 頭痛的藥物治療；名稱含「結膜充血」，並非結膜疾病 |
| [19250287](https://pubmed.ncbi.nlm.nih.gov/19250287/) | 2009 | Review | Cephalalgia | Lidocaine 的神經精神副作用回顧（安全性資訊） |

---

<!-- review:begin hk-lt-20261225-lidocaine-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Lidocaine 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03597776](https://clinicaltrials.gov/study/NCT03597776) | Intravenous Lidocaine in Total Knee Replacement | Phase 4 | Completed | 62 | Queen Mary Hospital | 2019-01-03 – 2020-09-14 |
| [NCT04397484](https://clinicaltrials.gov/study/NCT04397484) | Prospective RCT Lidocaine & Levobupivacaine on Block Dynamics After Subparaneural Popliteal Sciatic Nerve Block | Phase 4 | Recruiting | 40 | Prince of Wales Hospital | 2023-09-20 – 2027-09-30 |
| [NCT05072314](https://clinicaltrials.gov/study/NCT05072314) | Long-term Outcomes of Lidocaine Infusions for Post-Operative Pain (LOLIPOP) Trial | Phase 3 | Recruiting | 4300 | North District Hospital · Pamela Youde Nethersole Eastern Hospital · Ruttonjee Hospital | 2022-07-27 – 2029-05 |
| [NCT04773405](https://clinicaltrials.gov/study/NCT04773405) | Minimum Effective Volume for Selective Trunk Block | N/A | Completed | 25 | Department of Anaesthesia & Intensive Care, Prince of Wales Hospital | 2021-03-10 – 2021-11-17 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 4 項，表中列出 4 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-lidocaine-1 -->

## 香港上市資訊

下表列出部分許可證（含本藥成分的許可證包括單一成分與複方製劑；張數與有效張數見本頁快速總覽與「香港上市資訊」的許可證表）。資料中未提供核准適應症文字與劑型。

<!-- review:begin hk-lic-20261117-lidocaine-1 -->

> **查核更正（2026-11-24）**：原文為「下表列出部分許可證（清單可能不完整，實際許可證至少 20 張）。」。已更正：本頁資料原本只收錄部分註冊（最多 20 張），2026-11-17 依本站原本的收錄規則（成分對 DrugBank ID，單方、複方都收）對衞生署藥物辦公室註冊名單補齊本藥全部註冊；張數見本頁快速總覽與許可證表（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)。

<!-- review:end hk-lic-20261117-lidocaine-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-54965 | YOO YOUNG LIDOCAINE HYDROCHLORIDE INJ 1% | 單一成分 | HANG LUNG TRADING (H.K.) CO | 有效 |
| HK-22973 | LIGNOCAINE INJ 2% B.P. | 單一成分 | STAR MEDICAL SUPPLIES LTD | 有效 |
| HK-19619 | XYLOCAINE JELLY 2% | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-51722 | AXCEL LIGNOCAINE GEL 2%W/W | 單一成分 | KOTRA PHARMA (HONG KONG) COMPANY | 有效 |
| HK-59762 | LIDO-ANES SPRAY 10% | 單一成分 | MAIN LIFE CORP LTD | 有效 |

上表列出其中 5 張（共 114 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-lidocaine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Lidocaine 在資料中有 114 項註冊，其中 114 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | lignocaine hydrochloride | 15 |
| 有效成分組合（註冊名單原文） | lignocaine; prilocaine | 13 |
| 有效成分組合（註冊名單原文） | betamethasone valerate; lignocaine hydrochloride; phenylephrine hydrochloride | 13 |
| 有效成分組合（註冊名單原文） | ceftriaxone (as sodium); lignocaine hydrochloride | 7 |
| 有效成分組合（註冊名單原文） | lignocaine hydrochloride; triamcinolone acetonide | 7 |
| 有效成分組合（註冊名單原文） | cetrimide; lignocaine hydrochloride; triamcinolone acetonide | 6 |
| 有效成分組合（註冊名單原文） | 其餘 35 項 | 53 |
| 註冊證持有商 | EUROPHARM LAB CO LTD | 21 |
| 註冊證持有商 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 6 |
| 註冊證持有商 | MARCHING PHARMACEUTICAL LIMITED | 6 |
| 註冊證持有商 | VICKMANS LABORATORIES LTD | 6 |
| 註冊證持有商 | LAFARGE CO., LIMITED | 3 |
| 註冊證持有商 | 其餘 50 項 | 72 |
| 製劑類別 | 複方 | 93 |
| 製劑類別 | 單一成分 | 21 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 114 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-lidocaine-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（來自知識圖譜，非仿單文字）：高血壓、肝衰竭、癲癇、腎臟疾病、肝硬化、青光眼（開放角）、腎上腺皮質功能不全、甲狀腺功能低下、骨質疏鬆、精神疾病、胃炎等。
- **藥物交互作用**（共 100 筆，以下列出主要者）：
  - 重大 (Major)：Bupropion
  - 中度 (Moderate)：Aprepitant、Cimetidine、Morphine (liposomal)、Obeticholic acid、Polyethylene glycol (含電解質)、Picosulfuric acid、Sodium sulfate
  - 輕微 (Minor)：Dexamethasone、Kanamycin、Neomycin、Omeprazole、Streptomycin、Troglitazone
- **文獻提示的風險**：Lidocaine 可能造成神經精神與心臟副作用（PMID 19250287）；曾有兒童合併使用 Lidocaine、Benzocaine 與 Co-trimoxazole 而發生高鐵血紅素血症的個案報告（PMID 41995267）；腎病時 Lidocaine 血漿蛋白結合率會改變（PMID 7037263）。眼部使用則需注意局部麻醉藥對角膜上皮的潛在毒性。

仿單的警語與禁忌資料尚未取得，詳細資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 首位預測雖然 TxGNN 分數極高（0.9999），但沒有任何臨床試驗或文獻直接研究 Lidocaine 用於點狀上皮角膜結膜炎，證據等級為 L5。
- 相關眼科研究皆屬手術麻醉這類既有用途，局部麻醉藥對角膜上皮的潛在毒性，使疾病治療用途的風險大於已知效益。

**若要推進需要：**
- 取得 Lidocaine 的作用機轉資料（MOA）。
- 取得香港仿單的警語、禁忌與核准適應症文字。
- 以前臨床或小型探索性研究驗證 Lidocaine 對眼表疾病（如異位性結膜炎的感覺神經途徑）的作用，並評估角膜上皮毒性。
- 確認眼用劑型的可行性與給藥途徑。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「下表列出部分許可證（清單可能不完整，實際許可證至少 20 張）。」→「下表列出部分許可證（含本藥成分的許可證包括單一成分與複方製劑」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lidocaine Hydrochloride And Dextrose (lidocaine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f21512ea-c7c3-4766-b976-b2c0b5616bf0) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 114 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 4 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

