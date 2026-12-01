---
layout: default
title: Paclitaxel
parent: 僅模型預測 (L5)
nav_order: 656
evidence_level: L5
indication_count: 2
monitor_inn: "PACLITAXEL"
predicted_indications: ["parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
last_modified_at: 2026-11-24
description: "Paclitaxel：預測新適應症為副腦膜胚胎型橫紋肌肉瘤 (parameningeal embryonal rhabdomyosarcoma)（證據等級 L5）。香港藥劑製品註冊：20 張（有效 19 張）"
---

# Paclitaxel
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

## Paclitaxel: 副腦膜胚胎型橫紋肌肉瘤 (parameningeal embryonal rhabdomyosarcoma)
{: .text-alpha }

## 一句話總結

Paclitaxel（紫杉醇）在知識圖譜中記錄的已知用途包括卵巢癌及其多種亞型，另有高血壓、開角型青光眼等紀錄。
TxGNN 模型預測它可能對**副腦膜胚胎型橫紋肌肉瘤 (Parameningeal Embryonal Rhabdomyosarcoma)** 有效。
目前本報告彙整的資料中**沒有任何臨床試驗或文獻**直接支持這個方向，證據僅來自模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | 副腦膜胚胎型橫紋肌肉瘤 (parameningeal embryonal rhabdomyosarcoma) |
| TxGNN 預測分數 | 0.9973 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 19 張／共 20 張） |
| 許可證數 | 20 張（有效 19 張） |
| 建議決策 | Hold |

另一個排名第 2 的預測是「陰道葡萄狀型胚胎型橫紋肌肉瘤」（分數 0.9973），同樣沒有任何臨床試驗或文獻支持，證據等級亦為 L5，建議決策為 Hold。

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Paclitaxel 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Paclitaxel 蛋白結合微粒注射用懸浮劑（白蛋白結合型）是一種微管抑制劑，可促進微管蛋白二聚體組裝成微管，並透過防止解聚合作用而使微管穩定。此穩定作用導致微管網絡正常的動態重組受到抑制，而此動態重組對細胞的重要間期及有絲分裂功能不可或缺。」英文原文："Paclitaxel protein-bound particles for injectable suspension (albumin-bound) is a microtubule inhibitor that promotes the assembly of microtubules from tubulin dimers and stabilizes microtubules by preventing depolymerization. This stability results in the inhibition of the normal dynamic reorganization of the microtubule network that is essential for vital interphase and mitotic cellular functions."（[DailyMed: Paclitaxel Protein-Bound Particles For Injectable Suspension (Albumin-Bound) (paclitaxel) prescribing information, NorthStar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e9d5093-fbfc-470a-8520-811c46a8870c)，版本日期 2025-09-17；查閱日期 2026-11-19）。根據一般藥理知識（非本報告所彙整資料所證實），paclitaxel 是微管穩定型的紫杉烷類藥物，會使細胞停滯於 G2/M 期並誘發細胞凋亡，對快速增殖的腫瘤細胞具有作用。

橫紋肌肉瘤是增殖活躍的兒童軟組織肉瘤，從機轉上看，微管穩定劑有可能影響這類腫瘤。不過，這只是依一般藥理所做的推論，並非來自本報告資料的證據。

此外，兩個預測的分數非常接近（約 0.9973），顯示模型可能是在「橫紋肌肉瘤」這個疾病類別層級做預測，而非針對副腦膜亞型的特異生物學。在沒有試驗或文獻佐證前，這個關聯仍屬假說。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

## 香港上市資訊

各許可證的核准適應症文字與劑型在資料中皆為空白。

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-68100 | PACLITAXEL ADVAGEN CONCENTRATE FOR SOLUTION FOR INFUSION 300MG/50ML | 單一成分 | ADVAGEN (H.K.) LIMITED | 有效 |
| HK-68817 | PAZENIR POWDER FOR DISPERSION FOR INFUSION 100MG | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 有效 |
| HK-60886 | PACLITAXEL CONCENTRATE FOR SOLUTION FOR INFUSION 100MG/16.7ML | 單一成分 | FRESENIUS KABI HONG KONG LIMITED | 有效 |
| HK-62459 | ABRAXANE POWDER FOR INJECTABLE SUSPENSION 100MG | 單一成分 | BRISTOL-MYERS SQUIBB PHARMA (HK) LTD | 有效 |
| HK-37867 | TAXOL INJ 6MG/ML | 單一成分 | DKSH HONG KONG LIMITED | 有效 |

上表列出其中 5 張（共 20 張）。

<!-- licenses:end -->

---

## 細胞毒性

Paclitaxel 屬於抗腫瘤藥物。

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（紫杉烷類、微管穩定劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項（知識圖譜另記錄與嗜中性白血球低下、血小板低下、貧血相關的禁忌關聯） |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 一般應監測血球計數（CBC）、肝腎功能；詳細項目請參考原廠仿單 |
| 處置防護 | 請依細胞毒性藥物處置規範操作，詳細要求請參考原廠仿單 |

---

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（來自知識圖譜，並非仿單內容）：焦慮症、神經症、心境惡劣障礙、腎臟疾病、肝臟疾病、膽囊疾病、血小板低下、嗜中性白血球低下、顆粒球缺乏症、貧血、氣喘、乾癬、糖尿病、糖尿病酮酸中毒、低血壓、周邊神經病變、心肌梗塞、冠狀動脈血栓、血紅素病變、高膽紅素血症（含 Gilbert 症候群）、心臟驟停等。
- **藥物交互作用**：資料庫共查得 100 筆，以下為部分摘錄。
  - 中度：Aprepitant、Cimetidine、Clarithromycin、Clotrimazole、Dexamethasone、Eliglustat、Metronidazole、Miconazole、Rolapitant、Rosuvastatin、Simvastatin、Tinidazole、Troglitazone
  - 輕度：Ascorbic acid、Levofloxacin
  - 等級未知：Glimepiride、Doxycycline、Morphine、Metformin、Omeprazole

香港仿單的警語與禁忌尚未取得，詳細安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 雖然 TxGNN 分數很高（0.9973），但沒有任何臨床試驗或文獻直接研究此疾病，證據等級為 L5，僅屬模型預測。
- 香港仿單的警語與禁忌尚未取得，安全性評估無法進入下一階段。

**若要推進需要：**
- 檢索 ClinicalTrials.gov 與 PubMed，確認 paclitaxel 用於橫紋肌肉瘤（特別是副腦膜亞型）是否已有試驗或研究
- 取得香港衛生署核准的仿單（警語、禁忌症、核准適應症）
- 補充 paclitaxel 的作用機轉資料（如 DrugBank）
- 評估兒童族群的劑量與安全性，並與現行橫紋肌肉瘤標準化療方案比較

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Paclitaxel Protein-Bound Particles For Injectable Suspension (Albumin-Bound) (paclitaxel) prescribing information, NorthStar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e9d5093-fbfc-470a-8520-811c46a8870c) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

