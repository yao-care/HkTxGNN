---
layout: default
title: Articaine
parent: 僅模型預測 (L5)
nav_order: 73
drugbank_id: DB09009
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Articaine：預測新適應症為痛風 (Gout)（證據等級 L5）。原適應症：資料未載明"
monitor_inn: "Articaine"
predicted_indications: ["gout", "exostosis", "allergic asthma", "intrinsic asthma"]
---

# Articaine
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Articaine：從局部麻醉（原適應症資料缺漏）到痛風
{: .text-alpha }

## 一句話總結

Articaine 是醯胺類局部麻醉藥，在香港已有多張許可證上市，但本報告所編整的資料中沒有記載其核准適應症文字。
TxGNN 模型預測它可能對**痛風 (Gout)** 有效，預測分數很高，但目前**沒有任何臨床試驗或文獻**支持，僅屬模型推論。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 資料未載明（許可證的適應症欄位皆為空白） |
| 預測新適應症 | 痛風 (Gout) |
| TxGNN 預測分數 | 0.9958 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效 5 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Articaine 作用機轉（非官方翻譯）：「鈉離子通道 α 次單元阻斷劑」。英文原文："Sodium channel alpha subunit blocker"（[ChEMBL CHEMBL1200819 (articaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200819)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據已知的藥理分類，Articaine 是醯胺類局部麻醉藥，一般認為是透過阻斷電壓門控鈉離子通道來抑制神經傳導。

痛風的病理核心是尿酸鹽結晶沉積，以及 NLRP3 發炎體所引發的發炎反應。鈉離子通道阻斷與這兩條路徑之間，目前沒有已知的機轉關聯。

高分來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據。因此這個預測目前只能視為待驗證的假說，不宜當作療效依據。

其他預測的疾病（骨疣 exostosis、過敏性氣喘、內因性氣喘）同樣只有模型分數，也沒有可信的機轉連結。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無與痛風相關的文獻。

補充：在預測排名第 3 的過敏性氣喘下，雖檢索到 2 篇文獻，但內容都是「對局部麻醉藥過敏」的研究，並非療效證據，不能用來支持痛風預測。

---

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-58946 | SEPTANEST WITH ADRENALINE INJ 1/100,000 | 複方 | HORSELEY CO LTD | 有效 |
| HK-52816 | UBISTESIN FORTE INJ | 複方 | HENRY SCHEIN HONG KONG LIMITED | 有效 |
| HK-56807 | POSICAINE 200 INJ | 複方 | GOWIN DEVELOPMENT LIMITED | 有效 |
| HK-56808 | POSICAINE 100 INJ | 複方 | GOWIN DEVELOPMENT LIMITED | 有效 |
| HK-52817 | UBISTESIN INJ | 複方 | HENRY SCHEIN HONG KONG LIMITED | 有效 |

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-articaine-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Articaine 在資料中有 5 項註冊，其中 5 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | adrenaline (as bitartrate); articaine hydrochloride | 3 |
| 有效成分組合（註冊名單原文） | adrenaline (as hydrochloride); articaine hydrochloride | 2 |
| 註冊證持有商 | HENRY SCHEIN HONG KONG LIMITED | 2 |
| 註冊證持有商 | GOWIN DEVELOPMENT LIMITED | 2 |
| 註冊證持有商 | HORSELEY CO LTD | 1 |
| 製劑類別 | 複方 | 5 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 5 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-articaine-1 -->

## 安全性考量

- **知識圖譜中的禁忌疾病**（來自模型知識圖譜，並非仿單文字）：高血壓、腎臟疾病、肝臟疾病、膽囊疾病、糖尿病與酮酸中毒、冠狀動脈疾病、心肌梗塞、心臟傳導疾病、心臟驟停、心肌病變、閉角型青光眼、重症肌無力與神經肌肉接合處疾病、丁醯膽鹼酯酶缺乏、血紅素病變、甲狀腺機能亢進（含葛瑞夫茲氏病）、帕金森氏症等。這些可能與複方中含有的腎上腺素有關，需對照仿單確認。
- **藥物交互作用**（共 10 筆）：
  - 重大 (Major)：亞硝酸 (Nitrous acid)
  - 中度 (Moderate)：脂質體嗎啡，以及苯佐卡因、利多卡因、奧布卡因、辛可卡因、丁卡因等其他局部麻醉藥（外用或眼用）
  - 輕微 (Minor)：玻尿酸酶 (Hyaluronidase)
- **過敏風險**：檢索到的文獻提示局部麻醉藥有過敏反應的可能，使用前需評估過敏史。

其餘警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 痛風預測只有模型分數（0.9958），沒有臨床試驗、文獻，也沒有合理的機轉連結，證據等級僅 L5。
- 許可證的原適應症與作用機轉資料均缺漏，目前無法進一步評估。

**若要推進需要：**
- 取得香港衛生署的仿單，補齊核准適應症、警語與禁忌症
- 補充 DrugBank 的作用機轉資料
- 針對痛風進行機轉與前臨床研究，確認是否有任何可信的生物學連結
- 評估給藥途徑是否適合痛風治療（注射型局部麻醉藥與痛風的用藥情境差異很大）

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200819 (articaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200819) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 5 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

