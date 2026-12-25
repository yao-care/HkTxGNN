---
layout: default
title: Bacitracin
parent: 僅模型預測 (L5)
nav_order: 93
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Bacitracin：預測新適應症為點狀上皮角結膜炎 (Punctate Epithelial Keratoconjunctivitis)（證據等級 L5）。原適應症：角膜炎、角結膜炎、瞼緣結膜炎"
monitor_inn: "BACITRACIN"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "exposure keratitis", "non-human animal disease", "otitis externa", "postinfectious vasculitis", "post-bacterial disorder", "infective urethral stricture", "post-infectious syndrome", "infection-related hemolytic uremic syndrome", "Chagas cardiomyopathy"]
---

# Bacitracin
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

## Bacitracin：從角膜炎／角結膜炎到點狀上皮角結膜炎
{: .text-alpha }

## 一句話總結

Bacitracin 是一種抗生素，原本用於眼部細菌感染，包括角膜炎、角結膜炎與瞼緣結膜炎。
TxGNN 模型預測它可能對**點狀上皮角結膜炎 (Punctate Epithelial Keratoconjunctivitis)** 有效，
但目前**沒有臨床試驗與文獻**支持這個特定預測，僅屬模型推論階段。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 角膜炎、角結膜炎、瞼緣結膜炎 |
| 預測新適應症 | 點狀上皮角結膜炎 (Punctate Epithelial Keratoconjunctivitis) |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L5 |
| 香港上市 | 上市中（有效許可證 17 張／共 17 張） |
| 許可證數 | 17 張（有效 17 張） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Bacitracin 作用機轉（非官方翻譯）：「C55-異戊二烯焦磷酸（C55-isoprenyl pyrophosphate）抑制劑」。英文原文："C55-isoprenyl pyrophosphate inhibitor"（[ChEMBL CHEMBL1200558 (bacitracin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200558)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，Bacitracin 是一種作用於細菌細胞壁合成的抗生素，主要對革蘭氏陽性菌有效，並常與 neomycin、polymyxin B 組成複方外用製劑。

點狀上皮角結膜炎與 Bacitracin 已核准的眼部感染適應症在解剖位置上相近，因此模型預測具有生物學上的鄰近性。

不過，點狀上皮角結膜炎常由病毒或非感染性原因引起，抗菌藥物的助益有限。本次整理的資料中沒有針對此適應症的試驗或文獻，預測的可信度需要審慎看待。

### 其他預測適應症概覽

同一次預測中的其他候選適應症，證據同樣薄弱：

| 排名 | 預測適應症 | 證據等級 | 簡評 |
|------|-----------|---------|------|
| 2 | 暴露性角膜炎 (Exposure keratitis) | L5 | 可能作為預防繼發細菌感染，僅為機轉推論 |
| 4 | 外耳炎 (Otitis externa) | L4 | 有間接文獻，抗菌邏輯合理，但單一藥物對革蘭氏陰性菌效果有限，需靠複方 |
| 9 | 感染相關溶血性尿毒症候群 | L5 | 抗生素可能增加毒素釋放，且全身性 Bacitracin 具腎毒性，不利 |
| 10 | 恰加斯心肌病變 | L5 | Bacitracin 無抗寄生蟲活性，不適用 |

其餘（非人類動物疾病、感染後血管炎、細菌後疾患、感染性尿道狹窄、感染後症候群）多屬非特異性分類或與抗菌機轉無明確關聯，預測分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病之間學到的相似性，並非生物學證據，不應視為治療證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無針對點狀上皮角結膜炎的相關文獻。

---

## 香港上市資訊

目前於香港有含本藥成分的有效許可證（多數為與 neomycin、polymyxin B 的複方；張數見本頁快速總覽與「香港上市資訊」的許可證表），皆為外用軟膏或粉末類製劑。以下列出 5 張主要許可證（資料中未收錄劑型與核准適應症）：

<!-- review:begin hk-lic-20261117-bacitracin-1 -->

> **查核更正（2026-11-24）**：原文為「目前於香港有 13 張有效單方許可證」。已更正：衞生署藥物辦公室註冊藥劑製品名單（2026-11-13 版）另有 HK-69193、HK-69194、HK-69195、HK-69196 屬於本藥的現行註冊（2026-03 版名單之後新增），原本沒有收進本頁資料（2026-11-17 核對）。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)。

<!-- review:end hk-lic-20261117-bacitracin-1 -->

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-41340 | BACITIN OINT 500UNITS/G | 單一成分 | TRENTON-BOMA LTD | 有效 |
| HK-53647 | NEO-POLYBACIN EYE OINTMENT | 複方 | MEDEXROM LTD | 有效 |
| HK-37127 | POLYBAMYCIN OINTMENT | 複方 | JULIUS CHEN & COMPANY (HK) LIMITED | 有效 |
| HK-30056 | POLYCIN OINT | 複方 | EUROPHARM LAB CO LTD | 有效 |
| HK-68910 | FALKAN TRIPLE ANTIBIOTIC OINTMENT | 複方 | FALKAN MEDICAL LIMITED | 有效 |

上表列出其中 5 張（共 17 張）。

<!-- licenses:end -->

---

<!-- review:begin hk-lf-20261225-bacitracin-1 -->

## 香港註冊資料的事實摘要

下表由程式依本報告採用的衞生署藥劑製品註冊資料統計。Bacitracin 在資料中有 17 項註冊，其中 17 項仍在現行名單，0 項已不在名單。表中的數目只計算仍在名單的註冊；「項目」一欄照註冊名單原文，沒有改寫。

| 分類 | 項目（衞生署註冊名單原文） | 現行註冊數目 |
|------|------|------|
| 有效成分組合（註冊名單原文） | bacitracin (as zinc); neomycin (as sulfate); polymyxin B (as sulfate) | 9 |
| 有效成分組合（註冊名單原文） | bacitracin; neomycin (as sulfate); polymyxin B sulfate | 2 |
| 有效成分組合（註冊名單原文） | bacitracin (as zinc); neomycin (as sulfate); polymyxin B sulfate | 2 |
| 有效成分組合（註冊名單原文） | bacitracin | 1 |
| 有效成分組合（註冊名單原文） | bacitracin; neomycin (as sulfate) | 1 |
| 有效成分組合（註冊名單原文） | bacitracin; neomycin sulfate; polymyxin B sulfate | 1 |
| 有效成分組合（註冊名單原文） | 其餘 1 項 | 1 |
| 註冊證持有商 | WILSON TRADING COMPANY LIMITED | 5 |
| 註冊證持有商 | FALKAN MEDICAL LIMITED | 4 |
| 註冊證持有商 | TRENTON-BOMA LTD | 1 |
| 註冊證持有商 | HIND WING CO LTD | 1 |
| 註冊證持有商 | JULIUS CHEN & COMPANY (HK) LIMITED | 1 |
| 註冊證持有商 | 其餘 5 項 | 5 |
| 製劑類別 | 複方 | 16 |
| 製劑類別 | 單一成分 | 1 |

資料來源：衞生署藥物辦公室藥劑製品註冊名單（本報告採用的版本），以仍在名單的 17 項註冊統計。註冊資料每次更新，程式都會重新統計。查核日期：2026-12-25

<!-- review:end hk-lf-20261225-bacitracin-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病（非仿單文字）**：資料中列出多項與本藥相關的禁忌或需謹慎的疾病，主要包括：
  - 眼部：單純疱疹病毒角膜炎、病毒性或黴菌性眼部感染、開角型青光眼、高眼壓
  - 腎臟、肝臟與膽囊疾病
  - 神經肌肉：重症肌無力、神經肌肉接合處疾病、癲癇
  - 代謝與內分泌：糖尿病、糖尿病酮酸中毒、腎上腺皮質功能不全
  - 心臟與血管：房室傳導阻滯、周邊血管疾病
  - 其他：呼吸衰竭、皮膚萎縮、微血管擴張
  
  這些項目來自知識圖譜關聯，部分可能對應複方中的其他成分（例如類固醇），使用時須與仿單核對。
- **藥物交互作用**：共 84 筆，以下為主要項目：
  - **嚴重 (Major)**：Kanamycin、Neomycin、Streptomycin、Deferasirox，以及含碘造影劑（Diatrizoate、Iodipamide、Iodixanol、Iohexol）
  - **中度 (Moderate)**：Mesalazine、Balsalazide、Olsalazine、Sulfasalazine、Exenatide、Vancomycin、Picosulfuric acid
- 全身性使用 Bacitracin 具腎毒性，外用以外的途徑須特別謹慎。

仿單中的警語與禁忌資料尚未取得，請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高，但僅有模型預測，沒有任何臨床試驗或文獻支持點狀上皮角結膜炎這個適應症（證據等級 L5）。
- 該病常為病毒性或非感染性，抗菌藥物的預期助益有限。

**若要推進需要：**
- 取得 Bacitracin 的作用機轉資料（MOA）
- 取得香港仿單的警語、禁忌與核准適應症資料
- 進行針對點狀上皮角結膜炎的文獻與試驗檢索，並釐清病因分型（細菌性 vs. 病毒性／非感染性）
- 評估眼用劑型的可用性與給藥途徑相容性
- 若要探索其他方向，外耳炎（L4，有間接文獻）與暴露性角膜炎（預防繼發感染）可列為優先研究問題

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-11-24 | 「目前於香港有 13 張有效單方許可證」→「目前於香港有含本藥成分的有效許可證（多數為與 neomyci」 | 更正（2026-11-24 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL1200558 (bacitracin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200558) |
| 2026-12-25 | 香港註冊資料的事實摘要（以仍在名單的 17 項註冊統計） | 新增附來源段落 | [衞生署藥物辦公室：香港註冊藥劑製品](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

