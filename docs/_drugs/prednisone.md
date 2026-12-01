---
layout: default
title: Prednisone
parent: 高證據等級 (L1-L2)
nav_order: 728
evidence_level: L2
indication_count: 9
monitor_inn: "PREDNISONE"
predicted_indications: ["alopecia areata", "alopecia mucinosa", "telogen effluvium", "Quinquaud's folliculitis decalvans", "alopecia antibody deficiency", "hereditary hypotrichosis with recurrent skin vesicles", "alopecia-intellectual disability-hypergonadotropic hypogonadism syndrome", "atrichia with papular lesions", "prolapse of lacrimal gland"]
last_modified_at: 2026-11-24
description: "Prednisone：預測新適應症為圓形禿 (Alopecia Areata)（證據等級 L2）。原適應症：香港許可證未載明核准適應症"
---

# Prednisone
{: .fs-9 }

證據等級: **L2** | 預測適應症: **9** 個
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

## Prednisone：從自體免疫疾病與腎上腺功能不全到圓形禿（斑禿）
{: .text-alpha }

## 一句話總結

Prednisone 是一種全身性糖皮質激素，在知識圖譜中記錄的相關用途包括自體免疫疾病、急性淋巴性白血病、腎上腺皮質功能不全、克隆氏症等。
TxGNN 模型預測它可能對**圓形禿 (Alopecia Areata)** 有效，
目前有 **1 篇與本藥直接相關的隨機對照試驗（prednisone 低劑量併用 methotrexate）**、數篇早期臨床研究與病例系列支持這個方向，但沒有已登記的臨床試驗。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 香港許可證未載明核准適應症；知識圖譜中記錄的相關用途包括自體免疫疾病、急性淋巴性白血病、腎上腺皮質功能不全、克隆氏症 |
| 預測新適應症 | 圓形禿 (Alopecia Areata) |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L2 |
| 香港上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效 1 張） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Prednisone 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「天然存在的皮質類固醇（hydrocortisone 及 cortisone）亦具有滯鹽特性，用於腎上腺皮質功能不全狀態的替代治療。其合成類似物（例如 prednisone）主要因其強效抗發炎作用而用於多種器官系統的疾病。」英文原文："Naturally occurring corticosteroids (hydrocortisone and cortisone), which also have salt-retaining properties, are used as replacement therapy in adrenocortical deficiency states. Their synthetic analogs, such as prednisone, are primarily used for their potent anti-inflammatory effects in disorders of many organ systems."（[DailyMed: Prednisone Delayed Release (prednisone) prescribing information, Dr. Reddys Laboratories Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=01bdc479-1f1f-af94-837c-12e7e861321a)，版本日期 2026-09-23；查閱日期 2026-11-19）。Prednisone 屬於全身性糖皮質激素，具有抑制免疫與抗發炎的作用。

圓形禿是 T 細胞媒介的自體免疫疾病，毛囊的免疫豁免狀態遭到破壞。Prednisone 能抑制 T 細胞活化與促發炎細胞激素的訊號，因此在機轉上與降低毛囊周圍發炎相符。而此預測分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，並非生物學證據。

不過，全身性類固醇停藥後容易復發，長期使用也有累積毒性。臨床上較可行的策略是脈衝或低劑量療法，並搭配節省類固醇的藥物（如 methotrexate、JAK 抑制劑）。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [36884234](https://pubmed.ncbi.nlm.nih.gov/36884234/) | 2023 | RCT | JAMA Dermatology | 兩階段雙盲試驗，比較 methotrexate 單用與 methotrexate 併用低劑量 prednisone，用於全禿或普禿患者 |
| [1444500](https://pubmed.ncbi.nlm.nih.gov/1444500/) | 1992 | 對照試驗 | Archives of Dermatology | 32 位患者接受 6 週 prednisone 減量療程，後續隨機使用 2% 外用 minoxidil 或基質對照 |
| [1444509](https://pubmed.ncbi.nlm.nih.gov/1444509/) | 1992 | Review | Archives of Dermatology | 回顧圓形禿療法的療效、安全性與機轉，各研究設計差異大，難以直接比較 |
| [20804894](https://pubmed.ncbi.nlm.nih.gov/20804894/) | 2010 | 世代研究 | Ann Dermatol Venereol | 評估每月一次口服 prednisone 脈衝療法的療效與安全性 |
| [791152](https://pubmed.ncbi.nlm.nih.gov/791152/) | 1976 | 世代研究 | Archives of Dermatology | 18 位隔日服用 prednisone 的患者追蹤，初期有反應但長期效益不大，且副作用多 |
| [37467740](https://pubmed.ncbi.nlm.nih.gov/37467740/) | 2023 | 病例系列 | Clin Exp Dermatol | 8 例極嚴重圓形禿，baricitinib 併用低劑量類固醇後明顯改善 |
| [41958306](https://pubmed.ncbi.nlm.nih.gov/41958306/) | 2026 | 病例系列 | JEADV | baricitinib 併用低劑量 prednisone 治療極嚴重圓形禿的回溯性病例系列 |
| [8996277](https://pubmed.ncbi.nlm.nih.gov/8996277/) | 1997 | 臨床研究 | J Am Acad Dermatol | 全身性 cyclosporine 併用低劑量 prednisone 治療慢性嚴重圓形禿 |

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-36262 | APO-PREDNISONE TAB 5MG | 單一成分 | HIND WING CO LTD | 有效 |

<!-- licenses:end -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯**（非仿單內容）：高血壓、癲癇、高血糖、充血性心衰竭、麻疹、單純疱疹病毒角膜炎、尿素循環障礙（如 CPS I 缺乏症、瓜胺酸血症、高精胺酸血症），以及腦下垂體功能低下與相關生長激素缺乏症等。
- **藥物交互作用**：資料庫共記錄 100 筆，列出的項目中屬重大（Major）者為 adalimumab；多數為中度（Moderate），例如 zidovudine、isotretinoin、acarbose、ibuprofen、ketorolac、nifedipine、ethinylestradiol 等；formoterol、salbutamol 為輕度。
- **臨床文獻提及的風險**：早期研究指出長期使用後出現痤瘡、肥胖、水晶體混濁、輕度高血壓等類固醇相關副作用，且停藥後易復發。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 有 1 篇隨機對照試驗直接涉及 prednisone 用於嚴重圓形禿（但為併用 methotrexate 的設計），另有多項早期研究支持短期療效，但長期效益有限且副作用明確。
- 香港許可證未載明適應症，圓形禿屬於標籤外使用，需有防護措施。

**若要推進需要：**
- 取得原廠仿單的警語、禁忌與核准適應症資料，並補齊作用機轉資料
- 訂定脈衝或低劑量方案，並設計復發與類固醇累積毒性（血壓、血糖、骨密度、眼壓與感染）的監測計畫
- 評估與 methotrexate 或 JAK 抑制劑併用的策略，並檢視與該類藥物的交互作用
- 以圓形禿為對象的前瞻性對照試驗，以確認單用 prednisone 的療效

---

### 其他預測項目（供參考）

| 預測疾病 | TxGNN 分數 | 證據等級 | 建議 |
|---------|-----------|---------|------|
| 黏蛋白性禿髮 (Alopecia Mucinosa) | 0.9999 | L5 | Hold（僅有個案報告，療效不一致） |
| 休止期落髮 (Telogen Effluvium) | 0.9999 | L5 | Hold |
| 禿髮性毛囊炎 (Folliculitis Decalvans) | 0.9999 | L5 | Hold |

其餘預測（如禿髮抗體缺乏、遺傳性稀毛症等罕見疾病）僅有模型分數或間接文獻，無直接證據支持，建議暫緩。

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）；模型預測、證據等級與結論都沒有改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Prednisone Delayed Release (prednisone) prescribing information, Dr. Reddys Laboratories Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=01bdc479-1f1f-af94-837c-12e7e861321a) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

