---
layout: default
title: Fluorouracil
parent: 僅模型預測 (L5)
nav_order: 390
evidence_level: L5
indication_count: 10
monitor_inn: "Fluorouracil"
predicted_indications: ["botryoid-type embryonal rhabdomyosarcoma of the vagina", "rhabdomyosarcoma (disease)", "parameningeal embryonal rhabdomyosarcoma", "embryonal extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "liver sarcoma", "sickle cell-beta-thalassemia disease syndrome", "sickle cell-hemoglobin c disease syndrome", "hereditary persistence of fetal hemoglobin-sickle cell disease syndrome"]
last_modified_at: 2026-11-24
description: "Fluorouracil：預測新適應症為Botryoid-type embryonal rhabdomyosarcoma of the vagina（證據等級 L5）。香港藥劑製品註冊：4 張（有效 3 張）"
---

# Fluorouracil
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

## Fluorouracil: Botryoid-type embryonal rhabdomyosarcoma of the vagina
{: .text-alpha }

## 一句話總結

Fluorouracil（5-FU）是一種抗代謝類化療藥物，知識圖譜中記錄的用途包括基底細胞癌、日光性角化症、大腸癌轉移、胰腺癌與胃癌等。
TxGNN 模型預測它可能對**橫紋肌肉瘤 (Rhabdomyosarcoma)** 有效，但目前**沒有任何臨床試驗**，文獻也僅有舊的兒童化療回顧與單一病例報告，證據偏弱，僅能視為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本地許可證資料未記載適應症 |
| 預測新適應症 | Botryoid-type embryonal rhabdomyosarcoma of the vagina |
| TxGNN 預測分數 | 0.9975 |
| 證據等級 | L5（橫紋肌肉瘤有間接文獻，但無直接研究 fluorouracil 的對照資料，見下方說明） |
| 香港上市 | 上市中（有效許可證 3 張／共 4 張） |
| 許可證數 | 4 張（有效 3 張） |
| 建議決策 | Hold |

**關於證據等級的說明：** 橫紋肌肉瘤的 4 篇文獻中，有 1 篇 2026 年病例報告（PMID 42483493）提到患者曾接受含 5-FU 的方案（cisplatin 合併 5-FU），結果疾病惡化。這屬於直接涉及該疾病的個案層級資料，但並未顯示療效，故僅列為 L4 上限，實質支持度很低。排名第 1 的亞型則為 L5。

## 為什麼這個預測合理？

根據美國 FDA 核准的 Fluorouracil 處方資料（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Fluorouracil 為一種核苷代謝抑制劑，會干擾去氧核糖核酸（DNA）的合成，並在較小程度上抑制核糖核酸（RNA）的形成；這些作用會影響快速生長的細胞，並可能導致細胞死亡。Fluorouracil 會轉換為三種主要活性代謝物：5-fluoro-2′-deoxyuridine-5′-monophosphate（FdUMP）、5-fluorouridine-5′triphosphate（FUTP）及 5-fluoro-2′-deoxyuridine-5′-triphosphate（FdUTP）。」英文原文："Fluorouracil is a nucleoside metabolic inhibitor that interferes with the synthesis of deoxyribonucleic acid (DNA) and to a lesser extent inhibits the formation of ribonucleic acid (RNA); these affect rapidly growing cells and may lead to cell death. Fluorouracil is converted to three main active metabolites: 5-fluoro-2′-deoxyuridine-5′-monophosphate (FdUMP), 5-fluorouridine-5′triphosphate (FUTP) and 5-fluoro-2′-deoxyuridine-5′-triphosphate (FdUTP)."（[DailyMed: Favlyxa (fluorouracil) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1daf714b-704c-4bcc-b6e0-6f0eb2bfe66b)，版本日期 2026-10-23；查閱日期 2026-11-19）。根據已知資訊，fluorouracil 是胸苷酸合成酶抑制劑與抗代謝藥物，可干擾 DNA/RNA 合成，對快速分裂的細胞具細胞毒性，理論上適用於增生快速的肉瘤。

原適應症（皮膚癌、消化道腫瘤）與橫紋肌肉瘤同屬惡性增生性疾病，這可能是模型給出高分的原因。

需要注意的是，橫紋肌肉瘤的標準治療以 vincristine、actinomycin D、cyclophosphamide 等為主，fluorouracil 並非核心藥物。目前唯一相關的病例報告中，含 5-FU 的方案並未控制疾病。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下為橫紋肌肉瘤相關文獻：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [42483493](https://pubmed.ncbi.nlm.nih.gov/42483493/) | 2026 | 病例報告 | Case Reports in Oncological Medicine | 19 歲舌部橫紋肌肉瘤患者，先後接受 doxorubicin＋ifosfamide、cisplatin＋5-FU 皆疾病惡化，第三線方案含 vincristine、actinomycin D 等 |
| [3884137](https://pubmed.ncbi.nlm.nih.gov/3884137/) | 1985 | 回顧 | Cancer | 兒童肉瘤輔助化療價值的回顧，橫紋肌肉瘤約占軟組織肉瘤一半 |
| [6277228](https://pubmed.ncbi.nlm.nih.gov/6277228/) | 1981 | 回顧 | Annals of the Academy of Medicine, Singapore | 化療可治癒多種癌症，包括兒童橫紋肌肉瘤，未特別針對 fluorouracil |
| [3951398](https://pubmed.ncbi.nlm.nih.gov/3951398/) | 1986 | 世代研究 | Medical and Pediatric Oncology | 兒童鼻咽未分化癌的治療經驗，與橫紋肌肉瘤關聯間接 |

其他預測疾病（肝肉瘤、肝外膽管橫紋肌肉瘤）檢索到的文獻多為大腸癌肝轉移、成本效益分析或動物研究，與預測疾病本身無直接關係，不納入證據。

## 香港上市資訊

<!-- licenses:begin -->

| 許可證號 | 品名 | 類別 | 持證商 | 狀態 |
|------|------|------|------|------|
| HK-40254 | FLUOROURACIL INJ 50MG/ML VIAL-PHARMACHEM | 單一成分 | TEVA PHARMACEUTICAL HONG KONG O/B TEVA PHARMACEUTICAL HONG KONG LIMITE… | 已註銷 |
| HK-45512 | 5-FLUOROURACIL INJ 50MG/ML (EBEWE) | 單一成分 | SANDOZ HONG KONG LIMITED | 有效 |
| HK-15219 | VERRUMAL SOLUTION EXTERNAL | 複方 | ZUELLIG PHARMA LIMITED | 有效 |

上表列出其中 3 張（共 4 張）。

<!-- licenses:end -->

上表中 HK-40254、HK-45512 為單一成分，HK-15219（VERRUMAL）為複方；各許可證狀態見上表。其中 VERRUMAL 為外用溶液，其餘為注射劑。

<!-- review:begin hk-lic-20261117-fluorouracil-1 -->

> **查核更正（2026-12-01）**：原文為「三張皆為單方製劑、狀態有效。」。已更正：HK-40254 已不列於衞生署藥物辦公室的註冊藥劑製品名單，網上藥物資料庫也查不到，已不是現行註冊（2026-11-17 核對）。 2026-12-01 更新：拿掉寫死的許可證張數與狀態字樣，最新情況見本頁快速總覽與許可證表。依據：[衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html)。

<!-- review:end hk-lic-20261117-fluorouracil-1 -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（Fluoropyrimidine 類抗代謝藥） |
| 骨髓抑制風險 | 中至高（知識圖譜記錄的禁忌關聯包括血小板低下、嗜中性白血球低下、白血球低下、顆粒性白血球缺乏） |
| 致吐性分級 | 低至中度 |
| 監測項目 | CBC（含分類）、肝腎功能、電解質；用藥前考慮 DPD 缺乏相關評估 |
| 處置防護 | 注射劑需依細胞毒性藥物處置規範操作 |

骨髓抑制與致吐性分級為依藥物類別的一般判斷，請另參考原廠仿單的警語與注意事項。

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單內容）**：腎臟疾病、肝臟疾病、膽囊疾病、血小板低下、嗜中性白血球低下、顆粒性白血球缺乏、白血球低下、腹瀉性疾病、活動性消化性潰瘍、咽炎、口腔炎、二氫嘧啶脫氫酶 (DPD) 缺乏症。
- **藥物交互作用**：共查得 100 筆，以下為較主要者：
  - 中度：Metronidazole、Tinidazole
  - 輕度：Cimetidine、Levofloxacin
  - 其餘多數（如 Omeprazole、Pantoprazole、Metformin、Morphine 等）分級未知

正式的警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高，但橫紋肌肉瘤及其亞型沒有任何臨床試驗，文獻僅有舊回顧與一例含 5-FU 方案失敗的病例報告，且標準治療並不以 fluorouracil 為核心。
- 鐮狀細胞相關疾病為慢性非惡性疾病，fluorouracil 的骨髓抑制毒性使風險效益比不佳，不建議推進。

**若要推進需要：**
- 取得 fluorouracil 作用機轉的完整資料，並釐清與橫紋肌肉瘤的機轉關聯
- 系統性檢索 fluorouracil 用於橫紋肌肉瘤的前臨床與臨床資料
- 取得香港仿單的警語、禁忌與核准適應症文字
- 與現行標準方案（VAC 類）比較，評估是否有任何合理的定位

<!-- review:begin log -->

## 查核紀錄

以下是本頁的查核紀錄：內容已對照衞生署藥物辦公室的藥劑製品註冊資料。更正只限基本事實，模型預測、證據等級與結論未有改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯）。

| 查核日期 | 項目 | 處理 | 依據 |
|------|------|------|------|
| 2026-12-01 | 「三張皆為單方製劑、狀態有效。」→「上表中 HK-40254、HK-45512 為單一成分，HK」 | 更正（2026-12-01 修訂，前版保留於紀錄） | [衞生署藥物辦公室 註冊藥劑製品名單 DrugList.xml（lastUpdate 2026-11-13）](https://www.drugoffice.gov.hk/eps/psi/DrugList.xml)；[data.gov.hk 歷史存檔：DrugList.xml 每週版本（2025-08-04～2026-11-16）](https://api.data.gov.hk/v1/historical-archive/list-file-versions?url=http%3A%2F%2Fwww.drugoffice.gov.hk%2Feps%2Fpsi%2FDrugList.xml&start=20250801&end=20261116)；[衞生署藥物辦公室 搜尋藥物資料庫（依註冊號查詢）](https://www.drugoffice.gov.hk/eps/do/en/consumer/search_drug_database.html) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國處方資料節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Favlyxa (fluorouracil) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1daf714b-704c-4bcc-b6e0-6f0eb2bfe66b) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

