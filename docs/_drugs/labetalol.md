---
layout: default
title: Labetalol
parent: 僅模型預測 (L5)
nav_order: 500
drugbank_id: DB00598
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Labetalol：預測新適應症為惡性高血壓腎病變 (Malignant Hypertensive Renal Disease)（證據等級 L5）。原適應症：高血壓 (Hypertension)"
monitor_inn: "Labetalol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism"]
---

# Labetalol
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

## Labetalol：從高血壓到惡性高血壓腎病變
{: .text-alpha }

## 一句話總結

Labetalol 是兼具 α1 與非選擇性 β 腎上腺素受體阻斷作用的降血壓藥，原本用於高血壓及高血壓急症。
TxGNN 模型預測它可能對**惡性高血壓腎病變 (Malignant Hypertensive Renal Disease)** 有效，
但目前**沒有臨床試驗**，也**沒有直接支持此適應症的文獻**，證據僅來自模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 高血壓 (Hypertension) |
| 預測新適應症 | 惡性高血壓腎病變 (Malignant Hypertensive Renal Disease) |
| TxGNN 預測分數 | 0.9908 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 7 張／共 7 張） |
| 許可證數 | 7 張（有效 7 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Labetalol 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Labetalol同時具有競爭性alpha1-腎上腺素受體阻斷及競爭性beta-腎上腺素受體阻斷活性。在人體中，靜脈給藥後alpha阻斷與beta阻斷的比例估計約為1:7。」英文原文："Labetalol has both competitive alpha1-adrenergic blocking and competitive beta-adrenergic blocking activity. In man, the ratio of alpha- to beta-blockade has been estimated to be approximately 1:7 following intravenous administration."（[DailyMed: Labetalol Hcl In Dextrose (labetalol hydrochloride) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=99a715a0-4579-410c-b102-7ef6fab8db55)，版本日期 2025-12-19；查閱日期 2026-11-19）。根據已知的藥理知識，Labetalol 同時阻斷 α1 與 β 受體，可降低全身血管阻力並控制血壓，已用於高血壓及高血壓急症。

惡性高血壓腎病變是嚴重高血壓造成的標靶器官（腎臟）併發症。因此，它與原適應症的關聯主要來自「控制血壓」這個共同環節，兩者在疾病譜上相近。

不過要注意，這比較像是原適應症的延伸，而不是全新的藥物再利用機會。0.9908 的預測分數只是模型輸出，沒有任何試驗或文獻佐證，機轉推論也只是依據一般藥理學。

**其他預測適應症的簡要評估：**

- **肺部疾病／缺氧所致肺高壓**與**機轉不明的多因性肺高壓**（分數皆約 0.9908）：缺乏可信的機轉連結。Labetalol 作用於體循環阻力與心率，非選擇性 β 阻斷可能誘發支氣管痙攣、削弱心輸出儲備，也可能使右心功能惡化。高分很可能反映「高血壓」字詞的相似性，而非肺血管生物學。這兩項應視為安全性疑慮，而非治療訊號。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

針對首位預測適應症（惡性高血壓腎病變），目前無相關文獻。

以下為其他預測適應症所連結的文獻（皆未直接證實 Labetalol 的療效）：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [7242419](https://pubmed.ncbi.nlm.nih.gov/7242419/) | 1981 | 個案報告 | Med J Aust | 惡性高血壓個案，初期以 minoxidil 與 labetalol 控制血壓；用於腎血管性高血壓預測，但並非針對此疾病的研究 |
| [8487154](https://pubmed.ncbi.nlm.nih.gov/8487154/) | 1993 | 臨床比較研究 | J Perinat Med | 20 位子癇前症孕婦比較 labetalol 與 hydralazine 對新生兒適應的影響（非肺高壓） |
| [24384582](https://pubmed.ncbi.nlm.nih.gov/24384582/) | 2014 | Review | Eur J Anaesthesiol | 子癇前症的病理生理與處置策略 |
| [10862260](https://pubmed.ncbi.nlm.nih.gov/10862260/) | 2000 | Review | Presse Med | β 阻斷劑中毒，labetalol 屬較具毒性的藥物之一 |
| [1735870](https://pubmed.ncbi.nlm.nih.gov/1735870/) | 1992 | Review | J Post Anesth Nurs | 高血壓患者的術後急性高血壓 |
| [7658039](https://pubmed.ncbi.nlm.nih.gov/7658039/) | 1995 | Review | J Indian Med Assoc | 子癇 |
| [10566616](https://pubmed.ncbi.nlm.nih.gov/10566616/) | 1999 | 前臨床 | Oncol Res | 比較血管擴張藥（含 labetalol）對小鼠腫瘤 pH 的影響 |
| [19380903](https://pubmed.ncbi.nlm.nih.gov/19380903/) | 2009 | 動物研究 | Reprod Sci | 綿羊模型中 labetalol 或 pindolol 對胎盤與胎兒血流動力學的影響 |
| [23020995](https://pubmed.ncbi.nlm.nih.gov/23020995/) | 2013 | 動物研究 | Eur J Obstet Gynecol Reprod Biol | 綿羊模型中 labetalol 或 pindolol 對胎兒心臟功能的影響 |
| [26380574](https://pubmed.ncbi.nlm.nih.gov/26380574/) | 2015 | 個案系列 | J Pediatr Pharmacol Ther | 小兒陣發性交感神經過度活躍，以 morphine 處置（非 labetalol 研究） |

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-02802 | TRANDATE TAB 100MG | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-02800 | TRANDATE TAB 200MG | 單一成分 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 有效 |
| HK-57922 | TRANDATE INJ 5MG/ML (TAIWAN) | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-68126 | LABETALOL HYDROCHLORIDE SOLUTION FOR INJECTION/INFUSION 25MG/5ML | 單一成分 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 有效 |
| HK-68453 | PHARMANIAGA LABETALOL HYDROCHLORIDE SOLUTION FOR INJECTION/INFUSION 25MG/5ML | 單一成分 | HIND WING CO LTD | 有效 |

上表列出其中 5 張（共 7 張）。

<!-- licenses:end -->

香港含本藥成分的許可證均為單一成分製劑；上表未列的另有 APT-LABETALOL 錠劑 100 mg 與 200 mg（HK-54799、HK-54798）。劑型與核准適應症文字在本次整理的資料中皆缺漏。

<!-- review:begin hk-lic-20261201s-labetalol-1 -->

> **查核更正（2026-12-01）**：原文為「香港共有 7 張有效許可證，均為單一成分製劑，另有 APT-LABETALOL 錠劑 100 mg 與 200 mg（HK-54799、HK-54798）。」。已更正：原句寫死許可證張數或狀態，衞生署藥物辦公室的註冊名單每週更新，這類說法會隨之過時，因此改為不寫死張數與狀態（2026-12-01 查核）；最新張數與各許可證狀態見本頁快速總覽與「香港上市資訊」的許可證表。依據：[衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261201s-labetalol-1 -->

---

<!-- review:begin hk-lf-20261225-labetalol-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Labetalol 在資料中有 7 項註冊，其中 7 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | labetalol hydrochloride | 7 |
| 註冊證持有商 | ASPEN PHARMACARE ASIA LIMITED O/B ASPEN PHARMACARE ASIA LIMITED | 2 |
| 註冊證持有商 | JEAN-MARIE PHARMACAL CO LTD | 2 |
| 註冊證持有商 | THE INTERNATIONAL MEDICAL COMPANY LIMITED | 1 |
| 註冊證持有商 | VIATRIS HEALTHCARE HONG KONG LIMITED | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 製劑類別 | 單一成分 | 7 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 7 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-labetalol-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來源為知識圖譜的藥物－疾病關聯，非仿單原文）：包括肝衰竭、肝病、肝性腦病變、腎臟疾病、無尿、胰臟炎、膽囊疾病、糖尿病及糖尿病酮酸中毒、全身性紅斑性狼瘡、痛風、低血壓、房室傳導阻滯、肺氣腫與支氣管疾病、焦慮症等。其中房室傳導阻滯、支氣管疾病與肺氣腫，與非選擇性 β 阻斷的風險相符，也加強了對肺高壓預測的疑慮。
- **藥物交互作用**：共查得 100 筆，以下為部分重點：
  - 嚴重（Major）：Epinephrine、Dolasetron
  - 中度（Moderate）：Hydrocortisone、Dexamethasone、Betamethasone、Triamcinolone、Budesonide、Morphine、Atropine、Cimetidine、Canagliflozin、Dapagliflozin、Chlorpropamide 等
  - 輕微（Minor）：Acetylsalicylic acid、Magnesium oxide

其餘警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 4 個預測適應症均僅有模型預測（L5），沒有任何臨床試驗，也沒有直接支持的文獻。
- 惡性高血壓腎病變與原適應症高度重疊，屬原適應症的延伸；肺高壓相關預測則有 β 阻斷可能造成傷害的疑慮，不建議推進。

**若要推進需要：**
- 取得詳細的作用機轉資料（MOA）。
- 取得香港仿單的警語、禁忌與核准適應症內容。
- 針對惡性高血壓腎病變，系統性搜尋 Labetalol 的臨床與觀察性研究，確認是否已屬現行適應症範圍。
- 若要評估肺高壓方向，需先完成安全性審視（支氣管痙攣、右心功能），目前不建議進行。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Labetalol Hcl In Dextrose (labetalol hydrochloride) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=99a715a0-4579-410c-b102-7ef6fab8db55) |
| 2026-12-01 | 「7 張有效、均單一成分」→「均為單一成分」；表外品項保留 | 更正 | [衞生署藥物辦公室：藥劑製品註冊名單（DrugList.xml）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 7 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

