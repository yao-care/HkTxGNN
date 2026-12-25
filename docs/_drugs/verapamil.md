---
layout: default
title: Verapamil
parent: 僅模型預測 (L5)
nav_order: 931
drugbank_id: DB00661
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Verapamil"
predicted_indications: ["obsolete bundle branch block", "malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome", "periodic paralysis with transient compartment-like syndrome"]
description: "Verapamil：預測新適應症為Obsolete bundle branch block（證據等級 L5）。香港藥劑製品註冊：8 張（有效 7 張）"
---

# Verapamil
{: .fs-9 }

證據等級: **L5** | 預測適應症: **6** 個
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

## Verapamil: Obsolete bundle branch block
{: .text-alpha }

## 一句話總結

Verapamil 是一種鈣離子通道阻斷劑，原本用於高血壓、心房顫動、急性冠心症、變異型心絞痛及心室心搏過速等心血管疾病。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Obsolete bundle branch block |
| TxGNN 預測分數 | 0.9962 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 7 張／共 8 張） |
| 許可證數 | 8 張（有效 7 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Verapamil 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「心絞痛：verapamil hydrochloride 作為抗心絞痛藥物的確切作用機轉仍有待完全確定，但包括以下兩種機轉：1. 鬆弛並預防冠狀動脈痙攣：verapamil hydrochloride 可擴張正常及缺血區域的主要冠狀動脈及冠狀小動脈，且為冠狀動脈痙攣（無論為自發性或由 ergonovine 誘發）的強效抑制劑。」英文原文："Angina: The precise mechanism of action of verapamil hydrochloride as an antianginal agent remains to be fully determined, but includes the following two mechanisms: 1. Relaxation and prevention of coronary artery spasm: Verapamil hydrochloride dilates the main coronary arteries and coronary arterioles, both in normal and ischemic regions, and is a potent inhibitor of coronary artery spasm, whether spontaneous or ergonovine-induced."（[DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c7a54ee0-80c0-4c7e-a6a3-cb60142f860c)，版本日期 2026-10-30；查閱日期 2026-11-19）。根據已知資訊，Verapamil 屬於 L-type 鈣離子通道阻斷劑，會減慢房室結傳導並使血管擴張，其降血壓作用已在原發性高血壓中被證實。

惡性腎血管性高血壓屬於繼發性、腎素驅動的高血壓。Verapamil 的血管擴張降壓作用與其已核准的高血壓適應症有機轉上的重疊，這也是模型給出高分的可能原因。

不過，鈣離子通道阻斷劑在這類腎素驅動的情境中療效並未確立。檢索到的兩篇文獻（醛固酮／腎素比值的干擾因素、嬰兒腎肌纖維瘤）都沒有在此疾病中測試 Verapamil。

另外要注意，本次預測清單的其他項目大多缺乏支持，例如「obsolete bundle branch block」很可能只是本體論（ontology）的人為產物，而肺高壓相關預測在臨床上反而有疑慮（見下文）。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [22147655](https://pubmed.ncbi.nlm.nih.gov/22147655/) | 2012 | Review | Hormone and Metabolic Research | 探討影響醛固酮／腎素比值的因素；惡性或腎血管性高血壓可刺激腎素而造成偽陰性。未測試 Verapamil |
| [10224210](https://pubmed.ncbi.nlm.nih.gov/10224210/) | 1999 | Case report | Pediatrics | 孤立性腎肌纖維瘤病是嬰兒腎血管性高血壓的罕見原因。與 Verapamil 無直接關聯 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-01261 | ISOPTIN TAB 40 MG | 單一成分 | ABBOTT LAB LTD | 有效 |
| HK-40707 | AKILEN TAB 40MG | 單一成分 | STAR MEDICAL SUPPLIES LTD | 有效 |
| HK-33700 | ANPEC 80 TAB 80MG | 單一成分 | VIATRIS HEALTHCARE HONG KONG LIMITED | 有效 |
| HK-55703 | VERAPAMIL HYDROCHLORIDE INJ 2.5MG/ML | 單一成分 | PFIZER CORPORATION HONG KONG LIMITED | 有效 |
| HK-36259 | APO-VERAP TAB 80MG | 單一成分 | HIND WING CO LTD | 有效 |

上表列出其中 5 張（共 8 張）。

<!-- licenses:end -->

（含本藥成分的許可證皆為單方，各許可證狀態與張數見本頁快速總覽與上表；上表列出其中 5 張。）

<!-- review:begin hk-lic-20261117-verapamil-1 -->

> **查核更正（2026-12-01）**：原文為「（共 8 張有效單方許可證，」。已更正：HK-40708 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 2026-12-01 更新：拿掉寫死的許可證張數與狀態字樣，最新情況見本頁快速總覽與許可證表。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-verapamil-1 -->

<!-- review:begin hk-lf-20261225-verapamil-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Verapamil 在資料中有 8 項註冊，其中 7 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | verapamil hydrochloride | 7 |
| 註冊證持有商 | ABBOTT LAB LTD | 2 |
| 註冊證持有商 | VIATRIS HEALTHCARE HONG KONG LIMITED | 2 |
| 註冊證持有商 | STAR MEDICAL SUPPLIES LTD | 1 |
| 註冊證持有商 | PFIZER CORPORATION HONG KONG LIMITED | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 製劑類別 | 單一成分 | 7 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 7 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-verapamil-1 -->

## 安全性考量

- **禁忌症（來自知識圖譜的藥物－疾病禁忌關聯，非仿單文字）**：包含主動脈瓣狹窄、肥厚性心肌症、低血壓、房室傳導阻滯、心衰竭、心室心搏過速、重症肌無力、腎臟疾病、肝臟疾病、血管性水腫、嗜中性白血球低下及顆粒球缺乏症等。其中房室傳導阻滯與心衰竭尤其值得注意。
- **藥物交互作用**：資料庫共收錄 100 筆，以下為部分範例：
  - 重大 (Major)：Loperamide
  - 中度 (Moderate)：Clarithromycin、Cimetidine、Acetylsalicylic acid、Metformin、Bupropion、Aprepitant、Canagliflozin，以及多種類固醇（Hydrocortisone、Dexamethasone、Betamethasone、Budesonide、Triamcinolone）與鈣鹽類
  - 輕微 (Minor)：Morphine
- **預測適應症相關疑慮**：Verapamil 具負性肌力作用；用於肺高壓時，可能因減弱缺氧性肺血管收縮而惡化氣體交換，因此不建議用於缺氧或肺疾病相關的肺高壓。

仿單警語與禁忌的正式內容請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型（L5），沒有臨床試驗，兩篇文獻也未直接測試 Verapamil。惡性腎血管性高血壓有其他更成熟的標準治療。

**若要推進需要：**
- 取得 Verapamil 的作用機轉資料（MOA）與香港仿單的警語與禁忌
- 系統性檢索 Verapamil 或鈣離子通道阻斷劑用於腎血管性或惡性高血壓的臨床與觀察性研究
- 與現行標準治療（如腎素－血管張力素系統阻斷劑）比較其潛在角色
- 針對此族群（常合併腎功能受損）評估安全性與藥物交互作用

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「（共 8 張有效單方許可證，」→「（含本藥成分的許可證皆為單方，HK-40708 已註銷、其餘」 | 更正（2026-12-01 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c7a54ee0-80c0-4c7e-a6a3-cb60142f860c) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 7 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

