---
layout: default
title: Mupirocin
parent: 僅模型預測 (L5)
nav_order: 602
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Mupirocin"
predicted_indications: ["pleural empyema (disease)", "punctate epithelial keratoconjunctivitis"]
description: "Mupirocin：預測新適應症為Pleural empyema (disease)（證據等級 L5）。香港藥劑製品註冊：14 張（有效 14 張）"
---

# Mupirocin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Mupirocin: Pleural empyema (disease)
{: .text-alpha }

## 一句話總結

Mupirocin 是外用抗生素，原本用於膿痂疹（impetigo）及大泡性膿痂疹的治療。
TxGNN 模型的首位預測為「膿胸」，但該預測缺乏任何證據且機轉上不合理。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Pleural empyema (disease) |
| TxGNN 預測分數 | 0.9949 |
| 證據等級 | L5（SSSS：觀察性研究與回顧，無 RCT） |
| 香港上市 | 上市中（有效許可證 14 張／共 14 張） |
| 許可證數 | 14 張（有效 14 張） |
| 建議決策 | Proceed with Guardrails（僅限 SSSS，作為輔助治療） |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Mupirocin 處方資料（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Mupirocin 是一種 RNA 合成酶抑制劑類抗菌藥。[…] Mupirocin 透過可逆且專一性地與細菌異白胺酸轉移 RNA（tRNA）合成酶結合，從而抑制細菌蛋白質合成。在局部給藥所達到的濃度下，mupirocin 具殺菌作用。」英文原文："Mupirocin is an RNA synthetase inhibitor antibacterial. […] Mupirocin inhibits bacterial protein synthesis by reversibly and specifically binding to bacterial isoleucyl-transfer RNA (tRNA) synthetase. Mupirocin is bactericidal at concentrations achieved by topical administration."（[DailyMed: Pirnuo (mupirocin) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89c43f7b-1a88-45bf-a356-07518d4e7870)，版本日期 2020-03-20；查閱日期 2026-11-19）。根據已知資訊，mupirocin 可抑制細菌的異白胺酸 tRNA 合成酶，對金黃色葡萄球菌有活性。

SSSS 由會產生表皮剝脫毒素的金黃色葡萄球菌引起，與大泡性膿痂疹是同一種病原體所致、病程上相連的疾病譜系。大泡性膿痂疹是 mupirocin 的既有適應症，因此局部使用 mupirocin 作為輔助治療與去除細菌定植，在機轉上合理。

需要強調：mupirocin 只能作為**輔助**，不能取代全身性抗葡萄球菌抗生素。

**其他預測的評估：**
- **膿胸、陰道分泌物、陰道白斑、細菌性陰道病：** 僅有模型預測或間接證據。mupirocin 為外用製劑，無有意義的全身或胸腔暴露，且對厭氧菌活性有限，機轉關聯弱。
- **點狀上皮角膜結膜炎、神經營養性角膜病變、暴露性角膜炎：** 病因多為病毒、發炎或神經性問題。軟膏並非眼用設計，且 1993 年體外研究顯示對角膜上皮有毒性疑慮。
- mupirocin 本身抗黴菌活性很弱。
- **非人類動物疾病：** 為本體論的非特異分類，不屬可行動的適應症。

---

## 臨床試驗證據

目前無相關臨床試驗登記

---

## 文獻證據

以下為 SSSS 的主要文獻（依證據價值挑選）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [37404367](https://pubmed.ncbi.nlm.nih.gov/37404367/) | 2023 | 回溯性世代研究 | Clin Cosmet Investig Dermatol | 比較不同靜脈抗生素合併 2% mupirocin 軟膏治療兒童 SSSS 的療程、影響因素與費用 |
| [15482208](https://pubmed.ncbi.nlm.nih.gov/15482208/) | 2004 | Review | Expert Rev Anti Infect Ther | 嬰兒大泡性膿痂疹與 SSSS 的治療回顧 |
| [8435912](https://pubmed.ncbi.nlm.nih.gov/8435912/) | 1993 | 回顧 | Dermatol Clin | 控制葡萄球菌在皮膚疾病處置的重要性；外用 mupirocin 對膿痂疹等是重要新增選項 |
| [35901469](https://pubmed.ncbi.nlm.nih.gov/35901469/) | 2022 | 病例系列 | Adv Neonatal Care | 新生兒 SSSS 的辨識與傷口照護 |
| [42509990](https://pubmed.ncbi.nlm.nih.gov/42509990/) | 2026 | 回溯性世代研究 | Children (Basel) | 三級兒童醫院 11 年 SSSS 的流行病學、微生物與處置 |
| [31725120](https://pubmed.ncbi.nlm.nih.gov/31725120/) | 2020 | 流行病學/世代 | Pediatr Infect Dis J | 德州休士頓 ST121 菌株引起的 SSSS 病例增加 |
| [30418106](https://pubmed.ncbi.nlm.nih.gov/30418106/) | 2019 | 流行病學/分子研究 | J Med Microbiol | 新興的 ST121 clone 具 mupirocin 與 fusidic acid 抗藥性 |
| [28592549](https://pubmed.ncbi.nlm.nih.gov/28592549/) | 2017 | 回溯性研究 | J Clin Microbiol | 對 mupirocin 與 fusidic acid 抗藥的菌株，主要引起皮膚感染 |
| [16009455](https://pubmed.ncbi.nlm.nih.gov/16009455/) | 2005 | 群聚調查 | J Hosp Infect | 新生兒 SSSS 院內群聚的調查與控制 |
| [9576389](https://pubmed.ncbi.nlm.nih.gov/9576389/) | 1998 | 分子流行病學 | Pediatr Infect Dis J | 早產兒 SSSS 的分子流行病學與感染控制 |

---

<!-- review:begin hk-lt-20261225-mupirocin-1 -->

## 在香港登記的臨床試驗

下表列出 ClinicalTrials.gov 上以 Mupirocin 為介入措施、而且至少有一個試驗機構在香港的介入性臨床試驗。這張表跟本頁「臨床試驗證據」一節不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是「本藥在香港有沒有登記試驗」。試驗名稱與機構名稱照登記資料原文，沒有翻譯。試驗有登記不等於療效已經確立，也不會改變本頁的證據等級或建議。

| 登記號 | 試驗名稱 | 試驗分期 | 狀態 | 收案人數 | 香港的試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00751374](https://clinicaltrials.gov/study/NCT00751374) | Topical Gentamicin Cream Versus Alternating Gentamicin and Mupirocin Cream in Peritoneal Dialysis | Phase 4 | Unknown | 500 | Kwong Wah Hospital | 2008-09 – 2014-10 |

資料來源：ClinicalTrials.gov（篩選條件 AREA[LocationCountry]Hong Kong AND AREA[StudyType]INTERVENTIONAL），共 1 項，表中列出 1 項，依試驗分期與收案人數排序。查核日期：2026-12-25

<!-- review:end hk-lt-20261225-mupirocin-1 -->

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-28186 | BACTROBAN OINT 2% | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-33588 | BACTROBAN NASAL OINT 2% | 單一成分 | GLAXOSMITHKLINE LIMITED | 有效 |
| HK-55473 | AROCIN OINTMENT 2% | 單一成分 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL… | 有效 |
| HK-55952 | MUPRIN OINTMENT 2% | 單一成分 | TAISHO PHARMACEUTICAL (HK) LTD | 有效 |
| HK-65498 | BACTEROCIN OINTMENT 2% W/W | 單一成分 | MEYER BPC PHARMACEUTICALS LIMITED | 有效 |

上表列出其中 5 張（共 14 張）。

<!-- licenses:end -->

上表未列的許可證皆為 2% 軟膏類單一成分產品。

<!-- review:begin hk-lic-20261201s-mupirocin-1 -->

> **查核更正（2026-12-01）**：原文為「另有 9 張有效許可證，皆為 2% 軟膏類單一成分產品。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-mupirocin-1 -->

---

<!-- review:begin hk-lf-20261225-mupirocin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Mupirocin 在資料中有 14 項註冊，其中 14 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | mupirocin | 12 |
| 有效成分組合（註冊名單原文） | mupirocin (as calcium) | 2 |
| 註冊證持有商 | WILSON TRADING COMPANY LIMITED | 2 |
| 註冊證持有商 | BRIGHT FUTURE PHARMACEUTICALS FACTORY O/B BRIGHT FUTURE PHARMACEUTICAL LABORATORIES LIMITED | 2 |
| 註冊證持有商 | GLAXOSMITHKLINE LIMITED | 2 |
| 註冊證持有商 | MEYER BPC PHARMACEUTICALS LIMITED | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 註冊證持有商 | 其餘 6 項 | 6 |
| 製劑類別 | 單一成分 | 14 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 14 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-mupirocin-1 -->

## 安全性考量

- **知識圖譜中的禁忌疾病：** 皮膚炎（dermatitis；來自知識圖譜關聯，並非仿單內容）。
- **藥物交互作用：** 共查得 100 筆，但皆未標示嚴重程度（等級未知），例如 calcitriol、clotrimazole、morphine、metformin、vancomycin 等。外用製劑的臨床意義需另行評估。
- **使用於 SSSS 的注意事項：** 新生兒皮膚剝脫處可能增加吸收（聚乙二醇基質）；需注意抗藥性（文獻已報告 mupirocin 抗藥菌株）；應限制療程。

其餘警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Proceed with Guardrails（僅限 SSSS；其餘預測適應症皆為 Hold）**

**理由：**
- SSSS 與既有適應症（大泡性膿痂疹）病原體相同，且有一項 2023 年研究以 mupirocin 作為輔助治療，但證據僅為觀察性，無 RCT 與已登記試驗，只能定位為全身性抗生素的輔助。
- 其他預測多為純模型預測、機轉不合理，或有安全疑慮（如眼部使用），應暫緩。

**若要推進需要：**
- 取得香港仿單的警語、禁忌與核准適應症（目前為阻擋性資料缺口）
- 補充詳細作用機轉資料
- 設計 SSSS 輔助治療的前瞻性或對照研究，並納入新生兒的吸收與安全性監測
- 評估本地 mupirocin 抗藥性流行情形
- 確認各許可證的劑型與核准適應症

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Pirnuo (mupirocin) prescribing information, Glenmark Pharmaceuticals Inc., USA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89c43f7b-1a88-45bf-a356-07518d4e7870) |
| 2026-12-01 | 「另有 9 張有效許可證」→「上表未列的許可證」 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 14 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-12-25 | 在香港登記的臨床試驗 1 項（依試驗機構所在地從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

