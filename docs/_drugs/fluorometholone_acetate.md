---
layout: default
title: Fluorometholone Acetate
parent: 僅模型預測 (L5)
nav_order: 463
evidence_level: L5
indication_count: 9
drugbank_id: DB00324
monitor_inn: "Fluorometholone"
predicted_indications: ["postinfectious vasculitis", "post-bacterial disorder", "otitis externa", "infective urethral stricture", "post-infectious syndrome", "punctate epithelial keratoconjunctivitis", "infection-related hemolytic uremic syndrome", "Chagas cardiomyopathy", "glaucomatocyclitic crisis"]
last_modified_at: 2026-12-22
description: "Fluorometholone Acetate：預測新適應症為感染後血管炎 (postinfectious vasculitis)（證據等級 L5）。香港藥劑製品註冊：6 張（有效 5 張）"
---

# Fluorometholone Acetate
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

## Fluorometholone Acetate: 感染後血管炎 (postinfectious vasculitis)
{: .text-alpha }

## 一句話總結

Fluorometholone Acetate 是一種局部使用的糖皮質類固醇，具抗發炎與免疫抑制作用，目前在香港以眼用製劑形式上市。
TxGNN 模型預測它可能對**感染後血管炎 (postinfectious vasculitis)** 有效，
但目前**沒有臨床試驗，也沒有文獻**直接支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 感染後血管炎 (postinfectious vasculitis) |
| TxGNN 預測分數 | 0.9991 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 6 張） |
| 許可證數 | 6 張（有效 5 張） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Fluorometholone Acetate 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「皮質類固醇可抑制多種誘發因子所引起的發炎反應，並可能延遲或減緩癒合。它們可抑制與發炎相關的水腫、纖維蛋白沉積、微血管擴張、白血球遷移、微血管增生、纖維母細胞增生、膠原蛋白沉積及疤痕形成。[…] 在針對已確認對類固醇有反應者所進行的臨床研究中，fluorometholone 導致眼壓升高所需的平均時間顯著長於 dexamethasone phosphate；然而，在一小部分個體中，眼壓於一週內即出現顯著升高。」英文原文："Corticosteroids inhibit the inflammatory response to a variety of inciting agents and probably delay or slow healing. They inhibit the edema, fibrin deposition, capillary dilation, leukocyte migration, capillary proliferation, fibroblast proliferation, deposition of collagen, and scar formation associated with inflammation. […] In clinical studies of documented steroid-responders, fluorometholone demonstrated a significantly longer average time to produce a rise in intraocular pressure than dexamethasone phosphate; however, in a small percentage of individuals, a significant rise in intraocular pressure occurred within one week."（[DailyMed: Fluorometholone Ophthalmic Suspension (fluorometholone) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e7988a3b-e432-4d42-a8d2-63ca017e6a01)，版本日期 2026-08-12；查閱日期 2026-12-22）。根據已知資訊，Fluorometholone 是局部糖皮質類固醇，其抗發炎與免疫抑制作用理論上可調節免疫介導的血管炎。

不過，此藥為眼用製劑設計，全身暴露量極低，因此對全身性血管炎而言，機轉上的連結偏弱。目前的建議僅依據模型的高預測分數，沒有任何臨床試驗或文獻佐證。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-19538 | FML LIQUIFILM OPHTHALMIC SUSP 0.1% | 單一成分 | ALLERGAN HONG KONG LIMITED | 有效 |
| HK-34273 | FLUMETHOLON EYE DROPS 0.1% | 單一成分 | SANTEN PHARMACEUTICAL (HONG KONG) LIMITED | 有效 |
| HK-34274 | FLUMETHOLON EYE DROPS 0.02% | 單一成分 | SANTEN PHARMACEUTICAL (HONG KONG) LIMITED | 有效 |
| HK-54720 | TOLON EYE DROPS 0.1% | 單一成分 | LAFARGE CO., LIMITED | 有效 |
| HK-64966 | FULUSON OPHTHALMIC SOLUTION 0.1% W/V | 單一成分 | LSB (HK) LIMITED | 有效 |

上表列出其中 5 張（共 6 張）。

<!-- licenses:end -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
目前僅有模型預測分數，沒有任何臨床試驗或文獻直接研究感染後血管炎。此外，眼用製劑的全身暴露量極低，對全身性血管炎的機轉連結薄弱，不足以支持推進。

**若要推進需要：**
- 取得詳細的作用機轉資料（MOA）
- 取得香港仿單的警語與禁忌資料，完成安全性初步篩選
- 系統性檢索感染後血管炎與局部或全身性糖皮質類固醇相關的文獻
- 評估是否需要不同於眼用的劑型或給藥途徑，並確認其可行性

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Fluorometholone Ophthalmic Suspension (fluorometholone) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e7988a3b-e432-4d42-a8d2-63ca017e6a01) |
| 2026-12-22 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Fluorometholone Ophthalmic Suspension (fluorometholone) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e7988a3b-e432-4d42-a8d2-63ca017e6a01) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

