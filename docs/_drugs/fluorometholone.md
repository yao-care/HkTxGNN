---
layout: default
title: Fluorometholone
parent: 僅模型預測 (L5)
nav_order: 389
drugbank_id: DB00324
evidence_level: L5
indication_count: 9
monitor_inn: "FLUOROMETHOLONE"
predicted_indications: ["postinfectious vasculitis", "post-bacterial disorder", "otitis externa", "infective urethral stricture", "post-infectious syndrome", "punctate epithelial keratoconjunctivitis", "infection-related hemolytic uremic syndrome", "Chagas cardiomyopathy", "glaucomatocyclitic crisis"]
last_modified_at: 2026-11-24
description: "Fluorometholone：預測新適應症為感染後血管炎 (Postinfectious Vasculitis)（證據等級 L5）。原適應症：知識圖譜中記錄的關聯：葡萄膜炎、虹彩炎、睫狀體疾病、全葡萄膜炎、異位性／乳突性／春季結膜炎、角膜潰瘍等"
---

# Fluorometholone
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

## Fluorometholone：從眼部發炎性疾病到感染後血管炎（預測新適應症）
{: .text-alpha }

## 一句話總結

Fluorometholone 是局部眼用皮質類固醇，知識圖譜中記錄的使用範圍為葡萄膜炎、虹彩炎、過敏性結膜炎等眼部發炎性疾病。
TxGNN 模型預測它可能對**感染後血管炎 (Postinfectious Vasculitis)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜中記錄的關聯：葡萄膜炎、虹彩炎、睫狀體疾病、全葡萄膜炎、異位性／乳突性／春季結膜炎、角膜潰瘍等（香港許可證未附適應症文字，無法確認核准範圍） |
| 預測新適應症 | 感染後血管炎 (Postinfectious Vasculitis) |
| TxGNN 預測分數 | 0.9991 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 6 張） |
| 許可證數 | 6 張（有效 5 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Fluorometholone 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「皮質類固醇可抑制多種誘發因子所引起的發炎反應，並可能延遲或減緩癒合。它們可抑制與發炎相關的水腫、纖維蛋白沉積、微血管擴張、白血球遷移、微血管增生、纖維母細胞增生、膠原蛋白沉積及疤痕形成。[…] 在針對已確認對類固醇有反應者所進行的臨床研究中，fluorometholone 導致眼壓升高所需的平均時間顯著長於 dexamethasone phosphate；然而，在一小部分個體中，眼壓於一週內即出現顯著升高。」英文原文："Corticosteroids inhibit the inflammatory response to a variety of inciting agents and probably delay or slow healing. They inhibit the edema, fibrin deposition, capillary dilation, leukocyte migration, capillary proliferation, fibroblast proliferation, deposition of collagen, and scar formation associated with inflammation. […] In clinical studies of documented steroid-responders, fluorometholone demonstrated a significantly longer average time to produce a rise in intraocular pressure than dexamethasone phosphate; however, in a small percentage of individuals, a significant rise in intraocular pressure occurred within one week."（[DailyMed: Fluorometholone Ophthalmic Suspension (fluorometholone) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e7988a3b-e432-4d42-a8d2-63ca017e6a01)，版本日期 2026-08-12；查閱日期 2026-11-19）。Fluorometholone 是局部眼用皮質類固醇，藥理資料顯示其作用於糖皮質素受體（NR3C1），具抗發炎與免疫抑制效果。

從機轉上看，糖皮質素理論上可以抑制免疫媒介的血管炎。但本藥僅以眼用滴劑形式上市，全身暴露量極低，要在全身性血管炎中發揮作用的可能性很小。因此這個關聯性偏弱，預測分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，並非生物學證據，也無臨床研究佐證。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-34273 | FLUMETHOLON EYE DROPS 0.1% | 單一成分 | SANTEN PHARMACEUTICAL (HONG KONG) LIMITED | 有效 |
| HK-34274 | FLUMETHOLON EYE DROPS 0.02% | 單一成分 | SANTEN PHARMACEUTICAL (HONG KONG) LIMITED | 有效 |
| HK-54720 | TOLON EYE DROPS 0.1% | 單一成分 | LAFARGE CO., LIMITED | 有效 |
| HK-64966 | FULUSON OPHTHALMIC SOLUTION 0.1% W/V | 單一成分 | LSB (HK) LIMITED | 有效 |
| HK-19538 | FML LIQUIFILM OPHTHALMIC SUSP 0.1% | 單一成分 | ALLERGAN HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

另有 HK-45275（FLAREX OPHTHALMIC SUSP 0.1%）。許可證皆為單一成分，各許可證狀態見上表（張數見本頁快速總覽與「香港上市資訊」的許可證表）。

<!-- review:begin hk-lic-20261117-fluorometholone-1 -->

> **查核更正（2026-12-01）**：原文為「6 張許可證皆為單一成分、有效狀態。」。已更正：HK-45275 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 2026-12-01 更新：拿掉寫死的許可證張數與狀態字樣，最新情況見本頁快速總覽與許可證表。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-fluorometholone-1 -->

<!-- review:begin hk-lf-20261225-fluorometholone-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Fluorometholone 在資料中有 6 項註冊，其中 5 項仍在現行名單，1 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | fluorometholone | 5 |
| 註冊證持有商 | SANTEN PHARMACEUTICAL (HONG KONG) LIMITED | 2 |
| 註冊證持有商 | LAFARGE CO., LIMITED | 1 |
| 註冊證持有商 | LSB (HK) LIMITED | 1 |
| 註冊證持有商 | ALLERGAN HONG KONG LIMITED | 1 |
| 製劑類別 | 單一成分 | 5 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 5 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-fluorometholone-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關聯**（非仿單內容）：單純疱疹病毒角膜炎、開角型青光眼、高眼壓、眼部感染性疾病（含黴菌、病毒、眼結核）、結膜炎、糖尿病與糖尿病酮酸中毒、紫質症、G6PD 缺乏症等。
- **藥物交互作用**：共查得 12 筆，包括 Doxycycline、Salbutamol、Cyclosporine、Acetaminophen、Digoxin、Brimonidine、Cephalexin、Alendronic acid、Acyclovir、Diazepam、Fenofibrate，嚴重度分級皆為未知。另有糖皮質素受體的藥理標靶紀錄。

仿單的警語與禁忌資料未取得，詳細安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何臨床試驗或文獻直接研究此疾病，證據等級為 L5。
- 局部眼用劑型全身暴露極低，用於全身性血管炎在機轉上缺乏說服力。

**若要推進需要：**
- 取得香港仿單的警語、禁忌與核准適應症文字
- 補充作用機轉資料
- 評估是否有適合的給藥途徑（目前僅有眼用劑型）
- 找到直接針對感染後血管炎的研究證據

**附註：** 在同批預測中，**點狀上皮角膜結膜炎 (Punctate Epithelial Keratoconjunctivitis)** 在生物學上較為合理（與本藥眼表發炎的既有用途相近）。但現有 2 篇文獻僅間接討論相關疾病，並未直接測試 fluorometholone，且感染性病因使用類固醇需謹慎。可列為後續研究問題，而非目前推進對象。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「6 張許可證皆為單一成分、有效狀態。」→「許可證皆為單一成分，其中 HK-45275 已註銷、其餘有效」 | 更正（2026-12-01 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Fluorometholone Ophthalmic Suspension (fluorometholone) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e7988a3b-e432-4d42-a8d2-63ca017e6a01) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 5 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

