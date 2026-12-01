---
layout: default
title: Sodium Fluoride
parent: 僅模型預測 (L5)
nav_order: 821
evidence_level: L5
indication_count: 7
monitor_inn: "SODIUM FLUORIDE"
predicted_indications: ["epiglottitis", "urinary tract infection (disease)", "Ureaplasma urethritis", "gonococcal urethritis", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "laryngitis"]
last_modified_at: 2026-11-24
description: "Sodium Fluoride：預測新適應症為會厭炎（證據等級 L5）。原適應症：知識圖譜記錄為維生素缺乏症"
---

# Sodium Fluoride
{: .fs-9 }

證據等級: **L5** | 預測適應症: **7** 個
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

## 氟化鈉（Sodium Fluoride）：從維生素缺乏症到會厭炎
{: .text-alpha }

## 一句話總結

氟化鈉在知識圖譜中記錄的相關用途為維生素缺乏症，在香港則出現在靜脈輸液微量元素製劑的許可證中。
TxGNN 模型預測它可能對**會厭炎 (Epiglottitis)** 有效，但目前**沒有任何臨床試驗與直接相關文獻**，僅有模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 知識圖譜記錄為維生素缺乏症（香港許可證未載明核准適應症文字） |
| 預測新適應症 | 會厭炎 |
| TxGNN 預測分數 | 0.9992 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效 3 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Sodium Fluoride 處方資料（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「由Clinpro 5000釋出的氟化物可抑制健康牙齒的去礦化，並促進已去礦化牙齒的再礦化（即修復）。刷牙期間，氟化物會被牙齒及牙菌斑吸收。」英文原文："Fluoride delivered from Clinpro 5000 inhibits the demineralization of sound teeth and enhances the remineralization (i.e., repair) of demineralized teeth. During tooth brushing, fluoride is taken up by teeth and dental plaque."（[DailyMed: Clinpro 5000 (sodium fluoride) prescribing information, Solventum US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a20d3cf0-2e1f-4191-971e-9e47936b4580)，版本日期 2024-08-01；查閱日期 2026-11-19）。氟化鈉的原適應症「維生素缺乏症」僅來自知識圖譜的關聯記錄，並非香港許可證或仿單所載的核准適應症。

會厭炎多由 b 型流感嗜血桿菌或其他細菌引起，標準處置是氣道管理與抗生素。現有資料無法支持氟化鈉在此疾病中有抗菌或其他治療作用，也無法建立機轉上的連結。0.9992 的高分來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，並非生物學證據，不能視為療效證據。

其他排名較前的預測（泌尿道感染、烏雷漿菌尿道炎、淋病性尿道炎、子宮發炎性疾病、黃色肉芽腫性腎盂腎炎、喉炎）同樣沒有臨床試驗或支持性文獻，且多為已有成熟抗生素治療的感染性疾病。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前沒有直接研究氟化鈉治療會厭炎的文獻。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-39024 | PEDITRACE CONC FOR PARENTERAL INFUSION | 複方 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-65535 | NUTRYELT CONCENTRATE FOR SOLUTION FOR INFUSION | 複方 | BAXTER HEALTHCARE LIMITED | 有效 |
| HK-64379 | ADDAVEN CONCENTRATE FOR SOLUTION FOR INFUSION | 複方 | FRESENIUS KABI HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

---

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單內容）**：腎臟病、膿輸尿管、類肉瘤病、副甲狀腺機能亢進、纖維性骨炎、高血鈣症、腎鈣質沉著症、磷代謝疾病、腎結石（含 SLC26A1 相關易感性）、急性尿酸腎病變、便秘、溶骨性骨轉移病灶、氟斑牙。

完整警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 會厭炎的預測僅來自模型分數，沒有臨床試驗與直接文獻，證據等級為 L5，也無法建立機轉連結。
- 氟化鈉的全身性安全邊際狹窄，且知識圖譜記錄多項腎臟與骨骼代謝相關禁忌關聯。

**若要推進需要：**
- 補齊氟化鈉的作用機轉資料。
- 取得香港仿單的警語與禁忌資訊，進行安全性篩選。
- 針對會厭炎進行體外抗菌或前臨床研究，確認是否有任何生物學依據。
- 與現行標準治療（氣道管理與抗生素）比較，評估是否有臨床需求。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Clinpro 5000 (sodium fluoride) prescribing information, Solventum US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a20d3cf0-2e1f-4191-971e-9e47936b4580) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

