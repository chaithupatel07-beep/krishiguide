# AgriAI – Agricultural Q&A Master Dataset (Phase 15)

- **Total Unique Agricultural Questions:** 315
- **Total Language Q&A Pairs (EN + TE + HI):** 945
- **Total Trilingual Follow-Up Questions:** 945
- **Verified Grounded Records:** 301 / 315
- **Flagged `needs_review`:** 14
- **Database Tables Populated:** `agricultural_qa`, `qa_followups`, `qa_document_mapping`

## Coverage by Crop
| Crop | Question Count | EN/TE/HI Pairs |
| :--- | :---: | :---: |
| Chilli | 15 | 45 |
| Cotton | 15 | 45 |
| General | 150 | 450 |
| Groundnut | 15 | 45 |
| Maize | 15 | 45 |
| Mango | 15 | 45 |
| Paddy | 15 | 45 |
| Redgram | 15 | 45 |
| Soybean | 15 | 45 |
| Sugarcane | 15 | 45 |
| Tomato | 15 | 45 |
| Wheat | 15 | 45 |

## Coverage by Category
| Category | Question Count | EN/TE/HI Pairs |
| :--- | :---: | :---: |
| Crop Diseases | 25 | 75 |
| Crop Production | 46 | 138 |
| Fertilizer Management | 37 | 111 |
| Government Schemes | 15 | 45 |
| Irrigation Advice | 28 | 84 |
| Modern Agriculture | 15 | 45 |
| Organic Farming | 18 | 54 |
| Pest Management | 26 | 78 |
| Post-Harvest Management | 32 | 96 |
| Seeds & Sowing | 17 | 51 |
| Soil Management | 20 | 60 |
| Weather & Climate | 12 | 36 |
| Weed Management | 24 | 72 |

## Complete Verified Q&A Registry Index
| ID | Crop | Category | Topic | Source PDF | Page | Status | English Question |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| `PADDY_001` | Paddy | Crop Production | Rice Varieties | `ICAR_Paddy_Rice_Cultivation_Manual.pdf` | 1 | verified | Which rice varieties are best suited for Kharif and Rabi cultivation? |
| `PADDY_002` | Paddy | Crop Production | Land Preparation | `ICAR_Paddy_Rice_Cultivation_Manual.pdf` | 2 | verified | How should the main field be prepared before transplanting paddy? |
| `PADDY_003` | Paddy | Seeds & Sowing | Seed Selection | `ICAR_Paddy_Rice_Cultivation_Manual.pdf` | 1 | verified | How do farmers select healthy heavy paddy seeds before sowing? |
| `PADDY_004` | Paddy | Seeds & Sowing | Seed Treatment | `ICAR_Seed_Treatment_Germination_Nursery_Storage.pdf` | 1 | verified | What is the recommended seed treatment protocol for paddy? |
| `PADDY_005` | Paddy | Crop Production | Nursery Preparation | `ICAR_Paddy_Rice_Cultivation_Manual.pdf` | 1 | verified | How should a paddy wet nursery be prepared and managed? |
| `PADDY_006` | Paddy | Crop Production | Transplanting | `ICAR_Paddy_Rice_Cultivation_Manual.pdf` | 1 | verified | What is the ideal seedling age and method for transplanting paddy? |
| `PADDY_007` | Paddy | Crop Production | Plant Spacing | `ICAR_Paddy_Rice_Cultivation_Manual.pdf` | 1 | verified | What is the recommended spacing and alleyway pattern in paddy cultivation? |
| `PADDY_008` | Paddy | Fertilizer Management | NPK Fertilizer Schedule | `Rice_Cultivation_Manual.pdf` | 12 | verified | What is the best fertilizer schedule for paddy using Urea, DAP, and MOP? |
| `PADDY_009` | Paddy | Fertilizer Management | Split Nitrogen Management | `Rice_Cultivation_Manual.pdf` | 12 | verified | How should nitrogen (urea) be split across paddy growth stages? |
| `PADDY_010` | Paddy | Irrigation Advice | AWD Irrigation Scheduling | `ICAR_WTC_Drip_Sprinkler_AWD_Water_Scheduling.pdf` | 1 | verified | How should irrigation be scheduled in paddy and what is AWD? |
| `PADDY_011` | Paddy | Weed Management | Paddy Weed Control | `Weed_Management_Guide.pdf` | 11 | verified | How can weeds be effectively managed in transplanted rice? |
| `PADDY_012` | Paddy | Pest Management | Rice Stem Borer IPM | `Rice_Cultivation_Manual.pdf` | 15 | verified | How can farmers identify and control Yellow Stem Borer in rice? |
| `PADDY_013` | Paddy | Pest Management | Rice Leaf Folder | `Rice_Cultivation_Manual.pdf` | 19 | verified | How do I identify and manage Leaf Folder pest in paddy? |
| `PADDY_014` | Paddy | Crop Diseases | Rice Blast Disease | `ICAR_Leaf_Yellowing_Deficiencies_and_Blights.pdf` | 1 | verified | How do farmers identify and control Rice Blast disease? |
| `PADDY_015` | Paddy | Post-Harvest Management | Paddy Harvesting & Drying | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 1 | verified | When should paddy be harvested and dried to prevent shattering and storage loss? |
| `COTTON_001` | Cotton | Crop Production | Cotton Varieties | `ICAR_Cotton_Production_Technology.pdf` | 1 | verified | What types of cotton varieties and hybrids are grown in India? |
| `COTTON_002` | Cotton | Soil Management | Cotton Suitable Soil | `Cotton_Production_Technology.pdf` | 8 | verified | Which soil type is best suited for cotton cultivation? |
| `COTTON_003` | Cotton | Seeds & Sowing | Cotton Seed Treatment | `Cotton_Production_Technology.pdf` | 21 | verified | How should cotton seeds be treated before sowing? |
| `COTTON_004` | Cotton | Crop Production | Cotton Sowing Time | `PJTSAU_Telangana_Crop_Advisory_and_Rythu_Bharosa.pdf` | 1 | needs_review | What is the best sowing window for Kharif cotton? |
| `COTTON_005` | Cotton | Crop Production | Cotton Plant Spacing | `Cotton_Production_Technology.pdf` | 8 | verified | What is the ideal plant-to-plant and row spacing for cotton? |
| `COTTON_006` | Cotton | Fertilizer Management | Cotton NPK Schedule | `Cotton_Production_Technology.pdf` | 8 | verified | How should fertilizers be applied across cotton growth stages? |
| `COTTON_007` | Cotton | Irrigation Advice | Cotton Irrigation Scheduling | `ICAR_WTC_Drip_Sprinkler_AWD_Water_Scheduling.pdf` | 1 | verified | What irrigation method and critical stages suit cotton? |
| `COTTON_008` | Cotton | Pest Management | Whitefly Control in Cotton | `NCIPM_Cotton_Chilli_Oilseed_Sucking_Pests.pdf` | 1 | verified | How can I control whiteflies in cotton without triggering resurgence? |
| `COTTON_009` | Cotton | Pest Management | Cotton Bollworm IPM | `NCIPM_Cotton_Chilli_Oilseed_Sucking_Pests.pdf` | 2 | verified | How do farmers manage Pink Bollworm and American Bollworm in cotton? |
| `COTTON_010` | Cotton | Pest Management | Thrips and Jassids | `NCIPM_Cotton_Chilli_Oilseed_Sucking_Pests.pdf` | 1 | verified | How can farmers identify and control Thrips and Jassids in cotton? |
| `COTTON_011` | Cotton | Crop Diseases | Cotton Leaf Curl | `ICAR_Wilt_RootRot_LeafCurl_and_FlowerDrop.pdf` | 2 | verified | What causes Cotton Leaf Curl Disease (CLCuD) and how is it prevented? |
| `COTTON_012` | Cotton | Crop Production | Cotton Square & Flower Drop | `Cotton_Production_Technology.pdf` | 21 | verified | What causes excessive square and flower dropping in cotton and how to reduce it? |
| `COTTON_013` | Cotton | Fertilizer Management | Cotton Nutrient Deficiencies | `ICAR_Micronutrients_and_Deficiency_Diagnosis.pdf` | 2 | verified | How can nutrient deficiencies like leaf reddening be diagnosed and corrected in cotton? |
| `COTTON_014` | Cotton | Weed Management | Cotton Weed Management | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 2 | verified | What is the best weed management schedule for cotton? |
| `COTTON_015` | Cotton | Post-Harvest Management | Cotton Picking & Storage | `ICAR_Cotton_Production_Technology.pdf` | 2 | verified | How should cotton be picked and stored to preserve lint quality? |
| `CHILLI_001` | Chilli | Crop Production | Chilli Varieties | `ICAR_Chilli_Tomato_Vegetable_Guide.pdf` | 1 | verified | Which chilli varieties and hybrids are popular for dry and green chillies? |
| `CHILLI_002` | Chilli | Seeds & Sowing | Chilli Nursery Management | `ICAR_Chilli_Tomato_Vegetable_Guide.pdf` | 1 | verified | How should a healthy chilli nursery be raised to prevent damping-off? |
| `CHILLI_003` | Chilli | Crop Production | Chilli Transplanting & Spacing | `ICAR_Chilli_Tomato_Vegetable_Guide.pdf` | 1 | verified | When and at what spacing should chilli seedlings be transplanted? |
| `CHILLI_004` | Chilli | Soil Management | Chilli Soil Requirements | `ICAR_Chilli_Tomato_Vegetable_Guide.pdf` | 1 | verified | What soil conditions are best for high-yielding chilli crops? |
| `CHILLI_005` | Chilli | Fertilizer Management | Chilli Fertilizer Schedule | `ICAR_Chilli_Tomato_Vegetable_Guide.pdf` | 1 | verified | How should fertilizers be scheduled for chilli? |
| `CHILLI_006` | Chilli | Irrigation Advice | Chilli Irrigation Management | `ICAR_WTC_Drip_Sprinkler_AWD_Water_Scheduling.pdf` | 1 | verified | How should chilli be irrigated and why is sprinkler avoided at flowering? |
| `CHILLI_007` | Chilli | Pest Management | Chilli Thrips Control | `Chilli_Crop_Management.pdf` | 14 | verified | How can farmers identify and manage Chilli Thrips? |
| `CHILLI_008` | Chilli | Pest Management | Chilli Mites Control | `Chilli_Crop_Management.pdf` | 14 | verified | How do farmers identify and control Yellow Mites in chilli? |
| `CHILLI_009` | Chilli | Crop Diseases | Chilli Leaf Curl Virus | `ICAR_Wilt_RootRot_LeafCurl_and_FlowerDrop.pdf` | 2 | verified | What causes Chilli Leaf Curl Virus and how can spread be stopped? |
| `CHILLI_010` | Chilli | Crop Diseases | Chilli Fruit Rot & Dieback | `Chilli_Crop_Management.pdf` | 26 | verified | How do farmers identify and control Fruit Rot (Anthracnose) and Die-Back in chilli? |
| `CHILLI_011` | Chilli | Crop Production | Chilli Flower Dropping | `ICAR_Wilt_RootRot_LeafCurl_and_FlowerDrop.pdf` | 2 | verified | What causes flower dropping in chilli and how do I stop it? |
| `CHILLI_012` | Chilli | Crop Diseases | Chilli Fusarium Wilt | `ICAR_Wilt_RootRot_LeafCurl_and_FlowerDrop.pdf` | 1 | verified | How do farmers identify and prevent Fusarium Wilt in chilli? |
| `CHILLI_013` | Chilli | Fertilizer Management | Chilli Micronutrients | `ICAR_Micronutrients_and_Deficiency_Diagnosis.pdf` | 2 | verified | Which micronutrients are most important for chilli yield and quality? |
| `CHILLI_014` | Chilli | Weed Management | Chilli Weed Control | `Weed_Management_Guide.pdf` | 11 | verified | How should weeds be controlled cleanly in chilli? |
| `CHILLI_015` | Chilli | Post-Harvest Management | Chilli Harvesting & Drying | `ICAR_Chilli_Tomato_Vegetable_Guide.pdf` | 2 | verified | How should red chillies be harvested and dried to prevent aflatoxin and white pods? |
| `TOMATO_001` | Tomato | Crop Production | Tomato Varieties | `ICAR_Chilli_Tomato_Vegetable_Guide.pdf` | 1 | verified | Which tomato varieties and hybrids offer disease tolerance and good fruit firmness? |
| `TOMATO_002` | Tomato | Seeds & Sowing | Tomato Nursery Management | `ICAR_Chilli_Tomato_Vegetable_Guide.pdf` | 1 | verified | How should a tomato nursery be managed for vigorous disease-free seedlings? |
| `TOMATO_003` | Tomato | Crop Production | Tomato Transplanting & Staking | `ICAR_Chilli_Tomato_Vegetable_Guide.pdf` | 1 | verified | How should tomato seedlings be transplanted and staked? |
| `TOMATO_004` | Tomato | Fertilizer Management | Tomato Fertilizer & Fertigation | `ICAR_Chilli_Tomato_Vegetable_Guide.pdf` | 2 | verified | What is the recommended nutrient and fertigation schedule for tomato? |
| `TOMATO_005` | Tomato | Irrigation Advice | Tomato Water Management | `ICAR_WTC_Drip_Sprinkler_AWD_Water_Scheduling.pdf` | 1 | verified | How can farmers save water and maintain ideal irrigation in tomato? |
| `TOMATO_006` | Tomato | Crop Diseases | Tomato Early Blight | `ICAR_Leaf_Yellowing_Deficiencies_and_Blights.pdf` | 2 | verified | How do farmers identify and control Early Blight in tomato? |
| `TOMATO_007` | Tomato | Crop Diseases | Tomato Late Blight | `ICAR_Leaf_Yellowing_Deficiencies_and_Blights.pdf` | 2 | verified | How do farmers identify and manage Late Blight in tomato? |
| `TOMATO_008` | Tomato | Crop Diseases | Tomato Bacterial Wilt | `ICAR_Wilt_RootRot_LeafCurl_and_FlowerDrop.pdf` | 1 | verified | How do farmers distinguish and prevent Bacterial Wilt in tomato? |
| `TOMATO_009` | Tomato | Pest Management | Tomato Fruit Borer IPM | `NCIPM_Cotton_Chilli_Oilseed_Sucking_Pests.pdf` | 2 | verified | How can Tomato Fruit Borer (Helicoverpa armigera) be controlled cleanly? |
| `TOMATO_010` | Tomato | Crop Diseases | Tomato Leaf Curl Virus | `ICAR_Wilt_RootRot_LeafCurl_and_FlowerDrop.pdf` | 2 | verified | What causes Tomato Leaf Curl Virus (ToLCV) and how is it prevented? |
| `TOMATO_011` | Tomato | Fertilizer Management | Blossom-End Rot | `ICAR_Chilli_Tomato_Vegetable_Guide.pdf` | 2 | verified | What causes Blossom-End Rot in tomato and how do I prevent it? |
| `TOMATO_012` | Tomato | Crop Production | Tomato Flower Drop | `ICAR_Chilli_Tomato_Vegetable_Guide.pdf` | 2 | verified | Why do tomato flowers drop without setting fruit in hot weather? |
| `TOMATO_013` | Tomato | Fertilizer Management | Tomato Nutrient Deficiencies | `ICAR_Micronutrients_and_Deficiency_Diagnosis.pdf` | 2 | verified | How do farmers identify Magnesium, Iron, and Boron deficiencies in tomato? |
| `TOMATO_014` | Tomato | Crop Production | Tomato Fruit Quality | `ICAR_Chilli_Tomato_Vegetable_Guide.pdf` | 2 | verified | How can farmers improve tomato fruit color, firmness, and shelf life? |
| `TOMATO_015` | Tomato | Post-Harvest Management | Tomato Harvesting & Cold Storage | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 2 | verified | How should tomatoes be harvested, packaged, and stored to cut losses? |
| `MAIZE_001` | Maize | Crop Production | Maize Varieties | `ICAR_Maize_Groundnut_Pulses_Manual.pdf` | 1 | verified | Which maize hybrids and varieties are recommended by ICAR? |
| `MAIZE_002` | Maize | Seeds & Sowing | Maize Seed Selection | `ICAR_Maize_Groundnut_Pulses_Manual.pdf` | 1 | verified | How should maize seeds be selected and how much seed rate is needed? |
| `MAIZE_003` | Maize | Seeds & Sowing | Maize Seed Treatment | `ICAR_Maize_Groundnut_Pulses_Manual.pdf` | 1 | verified | What seed treatment protects young maize from diseases and early pests? |
| `MAIZE_004` | Maize | Crop Production | Maize Sowing & Drainage | `ICAR_Maize_Groundnut_Pulses_Manual.pdf` | 1 | verified | When and how should maize be sown in Kharif and Rabi seasons? |
| `MAIZE_005` | Maize | Crop Production | Maize Spacing | `ICAR_Maize_Groundnut_Pulses_Manual.pdf` | 1 | verified | What spacing maintains optimum plant population in maize? |
| `MAIZE_006` | Maize | Fertilizer Management | Maize Fertilizer Schedule | `ICAR_NPK_Urea_DAP_MOP_Nutrient_Schedule.pdf` | 2 | verified | What is the fertilizer and split nitrogen schedule for maize? |
| `MAIZE_007` | Maize | Irrigation Advice | Maize Critical Irrigation | `ICAR_Maize_Groundnut_Pulses_Manual.pdf` | 1 | verified | Which growth stages require mandatory irrigation in maize? |
| `MAIZE_008` | Maize | Pest Management | Maize Fall Armyworm IPM | `NCIPM_Cereal_And_Maize_IPM_Manual.pdf` | 2 | verified | How do farmers identify and control Fall Armyworm (FAW) in maize? |
| `MAIZE_009` | Maize | Pest Management | Maize Stem Borer | `NCIPM_Cereal_And_Maize_IPM_Manual.pdf` | 1 | verified | How do farmers recognize and manage Maize Stem Borer (Chilo partellus)? |
| `MAIZE_010` | Maize | Crop Diseases | Maize Leaf Blights & Downy Mildew | `ICAR_Leaf_Yellowing_Deficiencies_and_Blights.pdf` | 2 | verified | What are the major leaf diseases of maize and how are they controlled? |
| `MAIZE_011` | Maize | Weed Management | Maize Weed Control | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 2 | verified | How should weeds be controlled cleanly in maize? |
| `MAIZE_012` | Maize | Fertilizer Management | Maize Nutrient Deficiencies | `ICAR_Micronutrients_and_Deficiency_Diagnosis.pdf` | 1 | verified | How do you diagnose Nitrogen, Phosphorus, and Zinc deficiencies in maize? |
| `MAIZE_013` | Maize | Crop Production | Maize Growth Stages | `ICAR_Maize_Groundnut_Pulses_Manual.pdf` | 1 | verified | What are the critical growth stages of maize and what management fits each? |
| `MAIZE_014` | Maize | Post-Harvest Management | Maize Harvesting | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 1 | verified | When should grain maize be harvested and shelled? |
| `MAIZE_015` | Maize | Post-Harvest Management | Maize Storage | `Post_Harvest_Storage_Management.pdf` | 8 | verified | How should shelled maize grain be stored safely without weevil or mold damage? |
| `GROUNDNUT_001` | Groundnut | Crop Production | Groundnut Varieties | `Groundnut_Package_of_Practices.pdf` | 9 | verified | Which groundnut varieties are suited for Kharif and Rabi/Summer seasons? |
| `GROUNDNUT_002` | Groundnut | Seeds & Sowing | Groundnut Seed Treatment | `Groundnut_Package_of_Practices.pdf` | 9 | verified | How should groundnut kernels be treated before sowing to avoid collar rot? |
| `GROUNDNUT_003` | Groundnut | Crop Production | Groundnut Sowing & Seed Rate | `ICAR_Maize_Groundnut_Pulses_Manual.pdf` | 2 | verified | What is the recommended sowing time, spacing, and seed rate for groundnut? |
| `GROUNDNUT_004` | Groundnut | Soil Management | Groundnut Soil Preparation | `ANGRAU_Andhra_Pradesh_Coastal_Rayalaseema_Guide.pdf` | 1 | verified | How should soil be prepared for easy groundnut pegging and pod development? |
| `GROUNDNUT_005` | Groundnut | Fertilizer Management | Groundnut Gypsum Application | `Groundnut_Package_of_Practices.pdf` | 9 | verified | Why and when should Gypsum be applied to groundnut? |
| `GROUNDNUT_006` | Groundnut | Fertilizer Management | Groundnut NPK Fertilizer | `Groundnut_Package_of_Practices.pdf` | 9 | verified | What NPK fertilizer dose is recommended for groundnut? |
| `GROUNDNUT_007` | Groundnut | Irrigation Advice | Groundnut Irrigation & Sprinkler | `CRIDA_Drought_Mulching_Rainwater_Conservation.pdf` | 1 | verified | Which irrigation method and growth stages are critical for groundnut? |
| `GROUNDNUT_008` | Groundnut | Pest Management | Groundnut Leaf Miner & Spodoptera | `NCIPM_Cotton_Chilli_Oilseed_Sucking_Pests.pdf` | 2 | verified | How do farmers manage Groundnut Leaf Miner and Tobacco Caterpillar? |
| `GROUNDNUT_009` | Groundnut | Crop Diseases | Groundnut Tikka Leaf Spot | `Groundnut_Package_of_Practices.pdf` | 16 | verified | How do farmers identify and control Tikka Leaf Spot in groundnut? |
| `GROUNDNUT_010` | Groundnut | Crop Diseases | Groundnut Root Rot & Bud Necrosis | `ICAR_Wilt_RootRot_LeafCurl_and_FlowerDrop.pdf` | 1 | verified | How can Root Rot, Stem Rot, and Bud Necrosis be prevented in groundnut? |
| `GROUNDNUT_011` | Groundnut | Fertilizer Management | Groundnut Iron & Boron Deficiencies | `ICAR_Micronutrients_and_Deficiency_Diagnosis.pdf` | 2 | verified | How do you treat Iron Chlorosis and Boron Hollow Heart in groundnut? |
| `GROUNDNUT_012` | Groundnut | Weed Management | Groundnut Weed Control | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 2 | verified | How should weeds be controlled without disturbing groundnut pegs? |
| `GROUNDNUT_013` | Groundnut | Crop Production | Groundnut Pod Development | `Groundnut_Package_of_Practices.pdf` | 9 | verified | How do farmers maximize groundnut pod filling and kernel weight? |
| `GROUNDNUT_014` | Groundnut | Post-Harvest Management | Groundnut Harvesting | `Groundnut_Package_of_Practices.pdf` | 9 | verified | How do farmers know the exact maturity sign to harvest groundnut? |
| `GROUNDNUT_015` | Groundnut | Post-Harvest Management | Groundnut Storage & Aflatoxin | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 1 | verified | How should harvested groundnut pods be dried and stored safely? |
| `REDGRAM_001` | Redgram | Crop Production | Redgram Varieties | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 2 | verified | Which Redgram (Pigeonpea / Arhar) varieties are recommended for rainfed and wilt belts? |
| `REDGRAM_002` | Redgram | Seeds & Sowing | Redgram Seed Selection | `ICAR_Seed_Treatment_Germination_Nursery_Storage.pdf` | 1 | verified | How should redgram seeds be selected and how much seed is needed per acre? |
| `REDGRAM_003` | Redgram | Seeds & Sowing | Redgram Seed Treatment | `Redgram_Pigeonpea_Manual.pdf` | 6 | verified | How should redgram seeds be treated before sowing? |
| `REDGRAM_004` | Redgram | Crop Production | Redgram Sowing & Spacing | `Redgram_Pigeonpea_Manual.pdf` | 6 | verified | When and at what spacing should Kharif redgram be sown? |
| `REDGRAM_005` | Redgram | Crop Production | Redgram Intercropping | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 2 | verified | What intercrops pair best with redgram for income stability? |
| `REDGRAM_006` | Redgram | Fertilizer Management | Redgram Fertilizer & Sulphur | `Redgram_Pigeonpea_Manual.pdf` | 6 | verified | What fertilizer schedule is recommended for redgram? |
| `REDGRAM_007` | Redgram | Irrigation Advice | Redgram Critical Irrigation | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 1 | verified | When does rainfed or irrigated redgram need supplemental irrigation? |
| `REDGRAM_008` | Redgram | Crop Diseases | Redgram Fusarium Wilt | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 2 | verified | How do farmers identify and manage Fusarium Wilt in redgram? |
| `REDGRAM_009` | Redgram | Crop Diseases | Sterility Mosaic Disease | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 2 | verified | What causes Sterility Mosaic Disease in redgram and how can it be stopped? |
| `REDGRAM_010` | Redgram | Pest Management | Redgram Pod Borer & Maruca | `Redgram_Pigeonpea_Manual.pdf` | 18 | verified | How do farmers control Helicoverpa Pod Borer and Spotted Pod Borer in redgram? |
| `REDGRAM_011` | Redgram | Weed Management | Redgram Weed Control | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 2 | verified | How should weeds be managed cleanly in slow-starting redgram? |
| `REDGRAM_012` | Redgram | Fertilizer Management | Redgram Nutrient Deficiencies | `ICAR_Micronutrients_and_Deficiency_Diagnosis.pdf` | 2 | verified | How do farmers identify Zinc, Sulphur, and Iron deficiencies in redgram? |
| `REDGRAM_013` | Redgram | Irrigation Advice | Rainfed Redgram Drought Practices | `CRIDA_Drought_Mulching_Rainwater_Conservation.pdf` | 1 | verified | How should rainfed redgram be managed to survive mid-season dry spells? |
| `REDGRAM_014` | Redgram | Post-Harvest Management | Redgram Harvesting | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 2 | verified | When should redgram be harvested and threshed cleanly? |
| `REDGRAM_015` | Redgram | Post-Harvest Management | Redgram Storage & Bruchids | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 1 | verified | How do farmers store redgram cleanly without bruchid (pulse beetle) damage? |
| `WHEAT_001` | Wheat | Crop Production | Wheat Varieties | `ICAR_Wheat_Complete_Production_Guide.pdf` | 1 | verified | Which high-yielding wheat varieties are recommended by ICAR-IIWBR? |
| `WHEAT_002` | Wheat | Crop Production | Wheat Sowing Season | `Wheat_Cultivation_Practices.pdf` | 10 | verified | What is the optimum sowing window for Rabi wheat and why does timing matter? |
| `WHEAT_003` | Wheat | Seeds & Sowing | Wheat Seed Treatment | `ICAR_Wheat_Complete_Production_Guide.pdf` | 1 | verified | How should wheat seeds be treated to control loose smut and termites? |
| `WHEAT_004` | Wheat | Seeds & Sowing | Wheat Seed Rate & Depth | `ICAR_Wheat_Complete_Production_Guide.pdf` | 1 | verified | What is the recommended seed rate, row spacing, and depth for wheat? |
| `WHEAT_005` | Wheat | Fertilizer Management | Wheat Fertilizer Schedule | `ICAR_Wheat_Complete_Production_Guide.pdf` | 1 | verified | What is the NPK fertilizer recommendation and timing for irrigated wheat? |
| `WHEAT_006` | Wheat | Irrigation Advice | Wheat Irrigation Schedule | `Wheat_Cultivation_Practices.pdf` | 10 | verified | How many irrigations does wheat need and which stages are most critical? |
| `WHEAT_007` | Wheat | Irrigation Advice | Crown Root Initiation (CRI) | `Wheat_Cultivation_Practices.pdf` | 10 | verified | What is Crown Root Initiation (CRI) in wheat and why is irrigation vital then? |
| `WHEAT_008` | Wheat | Crop Diseases | Wheat Rust Diseases | `Wheat_Cultivation_Practices.pdf` | 22 | verified | How do farmers identify and control Yellow (Stripe), Brown, and Black Rust in wheat? |
| `WHEAT_009` | Wheat | Pest Management | Wheat Termite Management | `ICAR_Wheat_Complete_Production_Guide.pdf` | 2 | verified | How can farmers prevent and control termite attack in wheat? |
| `WHEAT_010` | Wheat | Weed Management | Wheat Weed & Phalaris Minor Control | `ICAR_Wheat_Complete_Production_Guide.pdf` | 2 | verified | How do farmers manage Phalaris minor (Gulli danda) and broadleaf weeds in wheat? |
| `WHEAT_011` | Wheat | Fertilizer Management | Wheat Nutrient Deficiencies | `ICAR_Micronutrients_and_Deficiency_Diagnosis.pdf` | 1 | verified | How do you distinguish Nitrogen, Zinc, and Manganese deficiencies in wheat? |
| `WHEAT_012` | Wheat | Soil Management | Wheat Soil Requirements | `ICAR_Wheat_Complete_Production_Guide.pdf` | 1 | verified | Which soil type and pH suit wheat cultivation best? |
| `WHEAT_013` | Wheat | Weather & Climate | Wheat Terminal Heat Stress | `ICAR_Wheat_Complete_Production_Guide.pdf` | 1 | verified | How can farmers protect wheat from sudden March terminal heat stress? |
| `WHEAT_014` | Wheat | Post-Harvest Management | Wheat Harvesting | `ICAR_Wheat_Complete_Production_Guide.pdf` | 1 | verified | When is wheat ready for harvesting and what moisture prevents combine losses? |
| `WHEAT_015` | Wheat | Post-Harvest Management | Wheat Storage & Khapra Beetle | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 1 | verified | How should wheat grain be stored to protect against Khapra beetle and weevils? |
| `SOYBEAN_001` | Soybean | Crop Production | Soybean Varieties | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 1 | verified | Which soybean varieties are widely recommended by ICAR-IISR? |
| `SOYBEAN_002` | Soybean | Seeds & Sowing | Soybean Seed Selection & Handling | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 1 | verified | Why is gentle handling and germination testing critical when selecting soybean seeds? |
| `SOYBEAN_003` | Soybean | Organic Farming | Soybean Rhizobium Inoculation | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 1 | verified | How should soybean seeds be inoculated with Rhizobium and treated before sowing? |
| `SOYBEAN_004` | Soybean | Crop Production | Soybean BBF Sowing & Spacing | `Soybean_Production_Guide.pdf` | 7 | verified | What is the best sowing method, depth, and spacing for soybean? |
| `SOYBEAN_005` | Soybean | Fertilizer Management | Soybean Fertilizer & Sulphur | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 1 | verified | What is the balanced fertilizer recommendation for soybean? |
| `SOYBEAN_006` | Soybean | Irrigation Advice | Soybean Critical Irrigation | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 1 | verified | Which growth stages require protective irrigation in soybean? |
| `SOYBEAN_007` | Soybean | Pest Management | Soybean Stem Fly & Girdle Beetle | `Soybean_Production_Guide.pdf` | 15 | verified | How do farmers identify and manage Stem Fly and Girdle Beetle in soybean? |
| `SOYBEAN_008` | Soybean | Crop Diseases | Soybean Yellow Mosaic Virus | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 1 | verified | What causes Yellow Mosaic Virus (YMV) in soybean and how can it be controlled? |
| `SOYBEAN_009` | Soybean | Weed Management | Soybean Weed Control | `Soybean_Production_Guide.pdf` | 7 | verified | What is the recommended weed management schedule in soybean? |
| `SOYBEAN_010` | Soybean | Fertilizer Management | Soybean Nutrient Deficiencies | `ICAR_Micronutrients_and_Deficiency_Diagnosis.pdf` | 2 | verified | How do you diagnose and fix Iron, Sulphur, and Potassium deficiencies in soybean? |
| `SOYBEAN_011` | Soybean | Crop Diseases | Soybean Root & Collar Rot | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 1 | verified | How can Charcoal Rot and Rhizoctonia Root Rot be prevented in soybean? |
| `SOYBEAN_012` | Soybean | Crop Production | Soybean Pod Formation | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 1 | verified | How do farmers maximize healthy pod setting and grain filling in soybean? |
| `SOYBEAN_013` | Soybean | Soil Management | Soybean Crop Rotation | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 1 | verified | What benefits does crop rotation bring to soybean-growing soils? |
| `SOYBEAN_014` | Soybean | Post-Harvest Management | Soybean Harvesting Timing | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 1 | verified | When should soybean be harvested to avoid pod shattering and mechanical seed damage? |
| `SOYBEAN_015` | Soybean | Post-Harvest Management | Soybean Seed & Grain Storage | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 1 | verified | How should soybean grain and planting seed be dried and stored safely? |
| `SUGARCANE_001` | Sugarcane | Crop Production | Sugarcane Varieties | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 2 | verified | Which sugarcane varieties give high cane tonnage and sugar recovery? |
| `SUGARCANE_002` | Sugarcane | Soil Management | Sugarcane Land Preparation | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 2 | verified | How should land be prepared before planting sugarcane? |
| `SUGARCANE_003` | Sugarcane | Seeds & Sowing | Sugarcane Sett Selection | `Sugarcane_Cultivation_Standard.pdf` | 12 | verified | How should healthy sugarcane seed setts be selected? |
| `SUGARCANE_004` | Sugarcane | Seeds & Sowing | Sugarcane Sett Treatment | `Sugarcane_Cultivation_Standard.pdf` | 12 | verified | How should sugarcane setts be treated before planting? |
| `SUGARCANE_005` | Sugarcane | Crop Production | Sugarcane Planting Methods | `Sugarcane_Cultivation_Standard.pdf` | 12 | verified | What planting methods and spacings maximize sugarcane yield and water efficiency? |
| `SUGARCANE_006` | Sugarcane | Fertilizer Management | Sugarcane Fertilizer Timing | `Sugarcane_Cultivation_Standard.pdf` | 12 | verified | What is the recommended NPK fertilizer dose and nitrogen cutoff timing for sugarcane? |
| `SUGARCANE_007` | Sugarcane | Irrigation Advice | Sugarcane Drip & Irrigation | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 2 | verified | How should sugarcane be irrigated across its 12-month cycle? |
| `SUGARCANE_008` | Sugarcane | Pest Management | Early Shoot Borer & Internode Borer | `Sugarcane_Cultivation_Standard.pdf` | 28 | verified | How do farmers manage Early Shoot Borer in sugarcane? |
| `SUGARCANE_009` | Sugarcane | Crop Diseases | Sugarcane Red Rot | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 2 | verified | How do farmers identify and stop deadly Red Rot disease in sugarcane? |
| `SUGARCANE_010` | Sugarcane | Weed Management | Sugarcane Weed Control | `Weed_Management_Guide.pdf` | 11 | verified | How should weeds be controlled during sugarcane's slow 90-day early phase? |
| `SUGARCANE_011` | Sugarcane | Crop Production | Sugarcane Ratoon Management | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 2 | verified | What management practices ensure high yield in a sugarcane ratoon crop? |
| `SUGARCANE_012` | Sugarcane | Fertilizer Management | Sugarcane Micronutrient Deficiencies | `ICAR_Micronutrients_and_Deficiency_Diagnosis.pdf` | 2 | verified | How do farmers correct Iron Chlorosis and Zinc deficiency in ratoon sugarcane? |
| `SUGARCANE_013` | Sugarcane | Crop Production | Sugarcane Intercropping | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 2 | verified | Which short-duration intercrops fit cleanly inside young sugarcane rows? |
| `SUGARCANE_014` | Sugarcane | Post-Harvest Management | Sugarcane Harvesting & Brix | `Sugarcane_Cultivation_Standard.pdf` | 28 | verified | How do farmers check sugarcane maturity and minimize post-harvest sucrose drop? |
| `SUGARCANE_015` | Sugarcane | Crop Production | Yield & Propping Improvement | `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 2 | verified | What field operations prevent lodging and maximize sugarcane millable cane yield? |
| `MANGO_001` | Mango | Crop Production | Mango Varieties | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 1 | verified | Which mango varieties are preferred for South, West, and North Indian orchards? |
| `MANGO_002` | Mango | Crop Production | Mango Orchard Establishment | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 1 | verified | How should pits be dug and grafts planted when establishing a new mango orchard? |
| `MANGO_003` | Mango | Crop Production | Mango Plant Spacing | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 1 | verified | What spacing is used in traditional vs high-density mango orchards? |
| `MANGO_004` | Mango | Irrigation Advice | Mango Irrigation & Flowering Trigger | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 1 | verified | When should irrigation be stopped vs given in bearing mango orchards? |
| `MANGO_005` | Mango | Fertilizer Management | Mango Orchard Fertilizer | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 1 | verified | What fertilizer dose and timing suit young vs full-grown bearing mango trees? |
| `MANGO_006` | Mango | Crop Production | Mango Flowering Induction | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 1 | verified | How can farmers promote healthy uniform mango flowering and prevent vegetative flush? |
| `MANGO_007` | Mango | Crop Production | Mango Fruit Drop | `Horticulture_Mango_Orchard_Care.pdf` | 15 | verified | What causes heavy mango flower and pea-stage fruit drop and how is it reduced? |
| `MANGO_008` | Mango | Pest Management | Mango Hopper IPM | `Horticulture_Mango_Orchard_Care.pdf` | 15 | verified | How do farmers identify and control Mango Hopper (Idioscopus)? |
| `MANGO_009` | Mango | Pest Management | Mango Fruit Fly IPM | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 1 | verified | How can farmers prevent maggots inside ripening mangoes caused by Fruit Fly? |
| `MANGO_010` | Mango | Crop Diseases | Mango Powdery Mildew | `Horticulture_Mango_Orchard_Care.pdf` | 15 | verified | How do farmers identify and manage Powdery Mildew on mango blossoms? |
| `MANGO_011` | Mango | Crop Production | Mango Fruit Cracking | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 1 | verified | What causes mango fruit cracking and internal spongy breakdown? |
| `MANGO_012` | Mango | Crop Production | Mango Fruit Development & Quality | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 1 | verified | How can farmers boost mango fruit size, sweetness, and blemish-free skin? |
| `MANGO_013` | Mango | Crop Production | Mango Orchard Pruning | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 1 | verified | When and how should mango trees be pruned to maintain productivity? |
| `MANGO_014` | Mango | Post-Harvest Management | Mango Harvesting | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 1 | verified | How do farmers judge exact mango maturity and avoid latex sap burn at harvest? |
| `MANGO_015` | Mango | Post-Harvest Management | Mango Post-Harvest & Cold Storage | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 2 | verified | How should mangoes be ripened safely and stored to preserve quality? |
| `SOIL_001` | General | Soil Management | Soil pH Basics | `MoAFW_Soil_Testing_pH_and_Land_Preparation.pdf` | 2 | verified | What is soil pH and why does it matter for crop nutrient uptake? |
| `SOIL_002` | General | Soil Management | Soil Fertility Testing | `MoAFW_Soil_Testing_pH_and_Land_Preparation.pdf` | 2 | verified | How can farmers properly sample and test soil fertility? |
| `SOIL_003` | General | Soil Management | Black Soil Fertility Improvement | `ICAR_Black_Red_Sandy_Saline_Soil_Fertility.pdf` | 1 | verified | How can farmers improve black soil (Vertisol) fertility and prevent waterlogging? |
| `SOIL_004` | General | Soil Management | Red Soil Crops & Management | `ICAR_Black_Red_Sandy_Saline_Soil_Fertility.pdf` | 1 | verified | Which crops grow well in red soil and how can its fertility be improved? |
| `SOIL_005` | General | Soil Management | Soil Organic Carbon Importance | `Soil_Health_Guide.pdf` | 8 | verified | Why is Soil Organic Carbon (SOC) important and how do Indian farms raise it? |
| `SOIL_006` | General | Soil Management | Saline vs Sodic Soil Reclamation | `MoAFW_Soil_Testing_pH_and_Land_Preparation.pdf` | 2 | verified | How can farmers reclaim saline and sodic (alkaline) soils correctly? |
| `SOIL_007` | General | Soil Management | Soil Erosion Control | `CRIDA_Drought_Mulching_Rainwater_Conservation.pdf` | 2 | verified | What causes agricultural soil erosion and how can farmers stop topsoil loss? |
| `SOIL_008` | General | Soil Management | Sandy Soil Improvement | `ICAR_Black_Red_Sandy_Saline_Soil_Fertility.pdf` | 1 | verified | How can farmers improve water and nutrient holding capacity in sandy soil? |
| `SOIL_009` | General | Fertilizer Management | Identifying Nitrogen Deficiency | `ICAR_Micronutrients_and_Deficiency_Diagnosis.pdf` | 1 | verified | How do I identify Nitrogen deficiency across crops and distinguish it from Zinc/Iron? |
| `SOIL_010` | General | Soil Management | Improving Soil Structure | `ICAR_Black_Red_Sandy_Saline_Soil_Fertility.pdf` | 1 | verified | How can farmers rebuild crumbly well-aerated soil structure on compacted fields? |
| `SOIL_011` | General | Soil Management | Acidic Soil Reclamation | `MoAFW_Soil_Testing_pH_and_Land_Preparation.pdf` | 2 | verified | How should acidic soil (pH below 5.5) be reclaimed with agricultural lime? |
| `SOIL_012` | General | Soil Management | Land Preparation Before Sowing | `MoAFW_Soil_Testing_pH_and_Land_Preparation.pdf` | 1 | verified | What is the correct way to prepare agricultural land before sowing? |
| `SOIL_013` | General | Soil Management | Natural Soil Fertility Building | `ICAR_Black_Red_Sandy_Saline_Soil_Fertility.pdf` | 2 | verified | How can farmers improve soil fertility naturally without relying solely on chemicals? |
| `SOIL_014` | General | Soil Management | Alluvial Soil Management | `ICAR_Black_Red_Sandy_Saline_Soil_Fertility.pdf` | 1 | verified | What are the strengths and nutrient concerns of alluvial delta and river soils? |
| `SOIL_015` | General | Soil Management | Green Manuring Benefits | `Soil_Health_Guide.pdf` | 12 | verified | How should green manure crops like Dhaincha and Sunnhemp be grown and incorporated? |
| `FERT_001` | General | Fertilizer Management | Urea vs DAP Difference | `ICAR_NPK_Urea_DAP_MOP_Nutrient_Schedule.pdf` | 2 | verified | What is the difference between Urea and DAP fertilizers and when is each used? |
| `FERT_002` | General | Fertilizer Management | Role of MOP (Potash) | `ICAR_NPK_Urea_DAP_MOP_Nutrient_Schedule.pdf` | 1 | verified | What is the role of MOP (Muriate of Potash) in crop health and yield? |
| `FERT_003` | General | Fertilizer Management | NPK Ratio Meaning | `ICAR_NPK_Urea_DAP_MOP_Nutrient_Schedule.pdf` | 1 | verified | What does NPK fertilizer mean and how do farmers read fertilizer bag numbers? |
| `FERT_004` | General | Fertilizer Management | Why Plants Need Nitrogen | `ICAR_NPK_Urea_DAP_MOP_Nutrient_Schedule.pdf` | 2 | verified | Why do crops need Nitrogen and why is Neem-Coated Urea superior? |
| `FERT_005` | General | Fertilizer Management | Zinc Deficiency Causes & Cure | `ICAR_Micronutrients_and_Deficiency_Diagnosis.pdf` | 2 | verified | What causes Zinc deficiency in Indian soils and how should it be corrected? |
| `FERT_006` | General | Fertilizer Management | Iron Deficiency Identification | `ICAR_Micronutrients_and_Deficiency_Diagnosis.pdf` | 2 | verified | How can farmers identify Iron deficiency and treat leaf yellowing cleanly? |
| `FERT_007` | General | Organic Farming | Vermicompost Benefits & Quality | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 1 | verified | What is Vermicompost and what nutrients does it supply compared to raw FYM? |
| `FERT_008` | General | Organic Farming | Biofertilizers Types & Usage | `Soil_Health_Guide.pdf` | 12 | verified | What are biofertilizers and which strains suit different crop families? |
| `FERT_009` | General | Fertilizer Management | Stage-Wise Fertilizer Timing | `ICAR_NPK_Urea_DAP_MOP_Nutrient_Schedule.pdf` | 2 | verified | When should chemical fertilizers be applied for maximum crop uptake? |
| `FERT_010` | General | Fertilizer Management | Avoiding Overfertilization | `ICAR_NPK_Urea_DAP_MOP_Nutrient_Schedule.pdf` | 1 | verified | What harms does overfertilization cause and how can farmers avoid excess doses? |
| `FERT_011` | General | Fertilizer Management | Leaf Colour Chart (LCC) | `ICAR_Precision_Farming_Drones_IoT_Protected.pdf` | 2 | needs_review | How does a Leaf Colour Chart (LCC) prevent unnecessary Urea top-dressing? |
| `FERT_012` | General | Fertilizer Management | Boron Role & Toxicity Risk | `ICAR_Micronutrients_and_Deficiency_Diagnosis.pdf` | 2 | verified | Why is Boron critical at flowering and why must excess Boron be strictly avoided? |
| `FERT_013` | General | Fertilizer Management | Foliar Spray Compatibility Rules | `ICAR_Micronutrients_and_Deficiency_Diagnosis.pdf` | 2 | verified | Which water-soluble fertilizers and pesticides should NOT be mixed together? |
| `FERT_014` | General | Fertilizer Management | Liquid Nano Urea Guidance | `ICAR_Precision_Farming_Drones_IoT_Protected.pdf` | 2 | verified | How should Liquid Nano Urea be used alongside regular fertilizers? |
| `FERT_015` | General | Fertilizer Management | Secondary Nutrients (Ca, Mg, S) | `Groundnut_Package_of_Practices.pdf` | 9 | verified | Why do secondary nutrients Calcium, Magnesium, and Sulphur often limit yields? |
| `IRRIG_001` | General | Irrigation Advice | Drip Irrigation Basics | `ICAR_WTC_Drip_Sprinkler_AWD_Water_Scheduling.pdf` | 1 | verified | What is Drip Irrigation and which crops benefit most from it? |
| `IRRIG_002` | General | Irrigation Advice | Sprinkler Irrigation Guide | `ICAR_WTC_Drip_Sprinkler_AWD_Water_Scheduling.pdf` | 2 | verified | What is Sprinkler Irrigation, when is it suitable, and what are its precautions? |
| `IRRIG_003` | General | Irrigation Advice | Crop Irrigation Frequency | `Irrigation_Scheduling.pdf` | 15 | verified | How often should crops be irrigated rather than following a rigid calendar? |
| `IRRIG_004` | General | Irrigation Advice | Water-Saving Practices | `CRIDA_Drought_Mulching_Rainwater_Conservation.pdf` | 2 | verified | How can farmers save irrigation water across field and horticultural crops? |
| `IRRIG_005` | General | Irrigation Advice | Waterlogging Effects & Cure | `CRIDA_Climate_Smart_Rainfall_HeatStress_Management.pdf` | 1 | verified | What is waterlogging and what damage does standing water cause to upland crops? |
| `IRRIG_006` | General | Irrigation Advice | Drought Crop Management | `CRIDA_Drought_Mulching_Rainwater_Conservation.pdf` | 2 | verified | How can farmers manage standing crops during prolonged monsoon dry spells (drought)? |
| `IRRIG_007` | General | Irrigation Advice | Rainwater Harvesting Structures | `CRIDA_Drought_Mulching_Rainwater_Conservation.pdf` | 2 | verified | What rainwater harvesting structures help small farms survive erratic monsoons? |
| `IRRIG_008` | General | Irrigation Advice | Mulching Moisture Conservation | `CRIDA_Drought_Mulching_Rainwater_Conservation.pdf` | 2 | verified | How does mulching conserve soil moisture and reduce irrigation need? |
| `IRRIG_009` | General | Irrigation Advice | Soil Moisture Scheduling Tools | `Precision_Farming_IoT_Sensors.pdf` | 4 | verified | How can farmers schedule irrigation accurately using soil moisture indicators? |
| `IRRIG_010` | General | Irrigation Advice | Matching Irrigation Method by Crop | `ICAR_WTC_Drip_Sprinkler_AWD_Water_Scheduling.pdf` | 1 | verified | Which irrigation method is best suited for different Indian crops? |
| `IRRIG_011` | General | Irrigation Advice | Low-Water Drought Tolerant Crops | `CRIDA_Drought_Mulching_Rainwater_Conservation.pdf` | 1 | verified | Which crops require substantially less water and thrive in low-rainfall belts? |
| `IRRIG_012` | General | Irrigation Advice | Saline Water Irrigation Caution | `ICAR_Black_Red_Sandy_Saline_Soil_Fertility.pdf` | 1 | verified | How should farmers manage irrigation if borewell water is slightly salty (high EC)? |
| `IRRIG_013` | General | Irrigation Advice | Drip Fertigation Benefits | `ICAR_WTC_Drip_Sprinkler_AWD_Water_Scheduling.pdf` | 1 | verified | What is Fertigation and why does it double fertilizer efficiency? |
| `IRRIG_014` | General | Irrigation Advice | Drip Maintenance & Clogging Prevention | `ICAR_WTC_Drip_Sprinkler_AWD_Water_Scheduling.pdf` | 1 | verified | How should farmers maintain drip irrigation systems cleanly without emitter clogging? |
| `IRRIG_015` | General | Irrigation Advice | Solar Pump & Micro-Irrigation Benefits | `MoAFW_Central_Farmer_Schemes_PMKISAN_PMFBY_KCC.pdf` | 2 | verified | How does pairing a solar water pump with drip/sprinkler cut costs cleanly? |
| `PEST_001` | General | Pest Management | Identifying Crop Pests Correctly | `Pest_Management.pdf` | 5 | needs_review | How can farmers correctly identify whether crop damage is from chewing or sucking pests? |
| `PEST_002` | General | Pest Management | Integrated Pest Management (IPM) | `Pest_Management.pdf` | 5 | verified | What is Integrated Pest Management (IPM) and why is it better than calendar spraying? |
| `PEST_003` | General | Pest Management | Biological Pest Control | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 2 | verified | What is Biological Pest Control and which bio-agents are used in Indian farming? |
| `PEST_004` | General | Crop Diseases | Managing Fungal Diseases | `ICAR_Leaf_Yellowing_Deficiencies_and_Blights.pdf` | 2 | verified | How should farmers prevent and manage fungal diseases on crops? |
| `PEST_005` | General | Crop Diseases | Causes of Leaf Curling | `ICAR_Wilt_RootRot_LeafCurl_and_FlowerDrop.pdf` | 2 | verified | What causes leaf curling in crops like chilli, tomato, and cotton, and how do causes differ? |
| `PEST_006` | General | Crop Diseases | Root Rot Causes & Prevention | `ICAR_Wilt_RootRot_LeafCurl_and_FlowerDrop.pdf` | 1 | verified | What causes Root Rot in vegetables and field crops, and how is it prevented? |
| `PEST_007` | General | Crop Diseases | Identifying Bacterial Diseases | `ICAR_Leaf_Yellowing_Deficiencies_and_Blights.pdf` | 1 | verified | How can farmers identify bacterial diseases cleanly vs fungal blights? |
| `PEST_008` | General | Pest Management | Managing Sucking Pests (IPM) | `NCIPM_Cotton_Chilli_Oilseed_Sucking_Pests.pdf` | 1 | verified | How should farmers manage sucking pests (aphids, whiteflies, thrips, jassids) sustainably? |
| `PEST_009` | General | Pest Management | Beneficial Insects (Farmer's Friends) | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 2 | verified | What are beneficial insects ('farmer's friends') and why protect them? |
| `PEST_010` | General | Pest Management | Safe Pesticide Application Rules | `NCIPM_Cotton_Chilli_Oilseed_Sucking_Pests.pdf` | 1 | needs_review | What essential safety measures are required before, during, and after spraying pesticides? |
| `PEST_011` | General | Pest Management | Brown Planthopper (BPH) Control | `NCIPM_Cereal_And_Maize_IPM_Manual.pdf` | 1 | verified | How do farmers stop 'hopper burn' caused by Brown Planthopper (BPH) in rice? |
| `PEST_012` | General | Pest Management | Pheromone & Sticky Traps | `NCIPM_Cotton_Chilli_Oilseed_Sucking_Pests.pdf` | 2 | verified | How do Pheromone Traps, Yellow Sticky Traps, and Blue Sticky Traps differ in purpose? |
| `PEST_013` | General | Crop Diseases | Viral Disease Control Strategy | `ICAR_Wilt_RootRot_LeafCurl_and_FlowerDrop.pdf` | 2 | verified | Why cannot sprays cure plant viral diseases directly and how do farmers manage them? |
| `PEST_014` | General | Pest Management | Neem & Botanical Pesticides | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 2 | verified | How do Neem Oil, NSKE 5%, Agniastra, and Neemastra act against crop pests? |
| `PEST_015` | General | Crop Diseases | Seedling Damping-Off Control | `ICAR_Wilt_RootRot_LeafCurl_and_FlowerDrop.pdf` | 1 | verified | How can vegetable and tobacco/rice nursery Damping-Off disease be prevented? |
| `SCHEME_001` | General | Government Schemes | PM-KISAN Overview | `MoAFW_Central_Farmer_Schemes_PMKISAN_PMFBY_KCC.pdf` | 1 | verified | What is the PM-KISAN scheme and how much financial assistance does it provide? |
| `SCHEME_002` | General | Government Schemes | PM-KISAN Eligibility & Exclusions | `MoAFW_Central_Farmer_Schemes_PMKISAN_PMFBY_KCC.pdf` | 1 | verified | Who is eligible for PM-KISAN and what mandatory exclusions apply? |
| `SCHEME_003` | General | Government Schemes | PMFBY Crop Insurance | `MoAFW_Central_Farmer_Schemes_PMKISAN_PMFBY_KCC.pdf` | 2 | verified | What is PMFBY crop insurance and what maximum farmer premiums apply? |
| `SCHEME_004` | General | Government Schemes | Applying for Crop Insurance | `MoAFW_Central_Farmer_Schemes_PMKISAN_PMFBY_KCC.pdf` | 2 | verified | How can both loanee and non-loanee farmers apply for PMFBY crop insurance? |
| `SCHEME_005` | General | Government Schemes | Kisan Credit Card (KCC) | `MoAFW_Central_Farmer_Schemes_PMKISAN_PMFBY_KCC.pdf` | 1 | verified | What is Kisan Credit Card (KCC) and how does the 4% effective interest rate work? |
| `SCHEME_006` | General | Government Schemes | Agricultural Loan Application Process | `MoAFW_Central_Farmer_Schemes_PMKISAN_PMFBY_KCC.pdf` | 1 | verified | How can farmers apply for KCC and institutional agricultural loans safely? |
| `SCHEME_007` | General | Government Schemes | Soil Health Card (SHC) | `MoAFW_Soil_Testing_pH_and_Land_Preparation.pdf` | 1 | verified | What is the Soil Health Card scheme and what does it provide to farmers? |
| `SCHEME_008` | General | Government Schemes | Irrigation Subsidies (PMKSY) | `MoAFW_Central_Farmer_Schemes_PMKISAN_PMFBY_KCC.pdf` | 2 | verified | What irrigation subsidies are available to farmers under PMKSY and state missions? |
| `SCHEME_009` | General | Government Schemes | Required Scheme Documents | `MoAFW_Central_Farmer_Schemes_PMKISAN_PMFBY_KCC.pdf` | 1 | verified | What standard documents are required across central and state agricultural schemes? |
| `SCHEME_010` | General | Government Schemes | Telangana & AP Regional Schemes | `PJTSAU_Telangana_Crop_Advisory_and_Rythu_Bharosa.pdf` | 2 | verified | Which major state agricultural schemes support farmers in Telangana and Andhra Pradesh? |
| `SCHEME_011` | General | Government Schemes | Farm Mechanization Subsidies (SMAM) | `MoAFW_Central_Farmer_Schemes_PMKISAN_PMFBY_KCC.pdf` | 2 | verified | How does the SMAM scheme subsidize farm machinery, Custom Hiring Centres, and Kisan Drones? |
| `SCHEME_012` | General | Government Schemes | Agriculture Infrastructure Fund (AIF) | `MoAFW_Central_Farmer_Schemes_PMKISAN_PMFBY_KCC.pdf` | 1 | verified | How does the Agriculture Infrastructure Fund (AIF) support warehouses and cold chains? |
| `SCHEME_013` | General | Government Schemes | e-NAM Digital Mandi Trading | `ICAR_Farm_Budgeting_Cost_Reduction_PostHarvest.pdf` | 2 | verified | What is e-NAM (National Agriculture Market) and how does it help farmers get fair prices? |
| `SCHEME_014` | General | Government Schemes | PKVY Organic & Natural Schemes | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 1 | verified | How does PKVY (Paramparagat Krishi Vikas Yojana) support organic and natural farmers? |
| `SCHEME_015` | General | Government Schemes | MIDH & NMSA Horticulture Support | `MoAFW_Central_Farmer_Schemes_PMKISAN_PMFBY_KCC.pdf` | 2 | verified | How does MIDH support orchards, protected cultivation (polyhouses), and packhouses? |
| `ORGANIC_001` | General | Organic Farming | What is Organic Farming | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 1 | verified | What is Organic Farming and what core practices replace synthetic chemicals? |
| `ORGANIC_002` | General | Organic Farming | Natural Farming vs Organic | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 1 | verified | What is Natural Farming (chemical-free, low-external-input) and its 4 pillars? |
| `ORGANIC_003` | General | Organic Farming | Vermicompost Preparation Steps | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 1 | verified | How is nutrient-rich Vermicompost prepared step-by-step on the farm? |
| `ORGANIC_004` | General | Organic Farming | Jeevamrutham Preparation & Use | `Organic_Farming_Biofertilizers.pdf` | 5 | verified | What is Jeevamrutham, how is it prepared, and how often should it be applied? |
| `ORGANIC_005` | General | Organic Farming | Beejamrutham Seed Coating | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 1 | verified | How is Beejamrutham prepared for chemical-free seed treatment? |
| `ORGANIC_006` | General | Organic Farming | Farm Compost & NADEP Pits | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 1 | verified | How can farmers convert farm weeds and crop wastes quickly into safe finished compost? |
| `ORGANIC_007` | General | Organic Farming | Organic Certification (PGS & NPOP) | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 1 | verified | How does Organic Certification work (PGS-India vs NPOP) and why is conversion 3 years? |
| `ORGANIC_008` | General | Organic Farming | Organic Benefits & Honest Limitations | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 1 | verified | What are the real benefits and honest limitations of switching to organic farming? |
| `ORGANIC_009` | General | Organic Farming | Trichoderma Bio-Fungicide Usage | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 2 | verified | How do farmers multiply and apply Trichoderma viride effectively? |
| `ORGANIC_010` | General | Organic Farming | Agniastra & Panchagavya Recipes | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 1 | verified | What are Panchagavya and Agniastra in organic farming and how are they used? |
| `ORGANIC_011` | General | Organic Farming | Trap & Barrier Cropping in Bio-IPM | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 2 | verified | How do trap and barrier crops reduce pest damage without spraying chemicals? |
| `ORGANIC_012` | General | Organic Farming | Entomopathogenic Bio-Sprays | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 2 | verified | How do fungal/bacterial bio-sprays like Beauveria, Verticillium, and Bt kill pests safely? |
| `ORGANIC_013` | General | Organic Farming | Azolla & Blue-Green Algae in Rice | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 1 | needs_review | How do Azolla and Blue-Green Algae (BGA) supply natural Nitrogen in flooded rice? |
| `ORGANIC_014` | General | Organic Farming | Mycorrhizae (VAM) Benefits | `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 1 | verified | What is VAM (Mycorrhizae) biofertilizer and how does it help roots in dry soils? |
| `ORGANIC_015` | General | Organic Farming | Zero-Spray Weed Management | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 2 | verified | How do organic and natural farms control weeds effectively without synthetic herbicides? |
| `POSTHARV_001` | General | Post-Harvest Management | Safe Paddy Storage Rules | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 1 | verified | How should paddy be dried, bagged, and stored cleanly on farms and in godowns? |
| `POSTHARV_002` | General | Post-Harvest Management | Managing Grain Moisture | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 1 | verified | What safe moisture percentages prevent spoilage across grains, pulses, and oilseeds? |
| `POSTHARV_003` | General | Post-Harvest Management | Causes of Storage Pest Infestation | `Post_Harvest_Storage_Management.pdf` | 8 | verified | What causes storage pest infestations and how can farmers stop them without poison? |
| `POSTHARV_004` | General | Post-Harvest Management | How Seeds Should Be Stored | `ICAR_Seed_Treatment_Germination_Nursery_Storage.pdf` | 2 | verified | How should farm-saved seeds be stored so germination remains >80% next season? |
| `POSTHARV_005` | General | Post-Harvest Management | Crop Cleaning & Grading | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 2 | verified | What is Crop Grading and how does sorting raise farmer market income? |
| `POSTHARV_006` | General | Post-Harvest Management | Reducing Post-Harvest Losses | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 1 | verified | What practical steps cut India's post-harvest farm losses dramatically? |
| `POSTHARV_007` | General | Post-Harvest Management | Proper Crop Drying Methods | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 1 | verified | What is the proper way to dry harvested crops cleanly without sun-cracking or dirt? |
| `POSTHARV_008` | General | Post-Harvest Management | Fruit & Vegetable Packaging | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 2 | verified | How should fresh fruits and vegetables be packaged to minimize bruising and rot? |
| `POSTHARV_009` | General | Post-Harvest Management | Cold Storage Standards | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 2 | verified | What is Cold Storage and what exact temperature/humidity ranges protect key commodities? |
| `POSTHARV_010` | General | Post-Harvest Management | Reducing Transport Damage | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 2 | verified | How can farmers reduce mechanical bruising and heat damage during mandi transportation? |
| `POSTHARV_011` | General | Post-Harvest Management | On-Farm Value Addition & Processing | `ICAR_Farm_Budgeting_Cost_Reduction_PostHarvest.pdf` | 2 | verified | What simple primary processing steps help farmers earn more than selling raw harvest? |
| `POSTHARV_012` | General | Post-Harvest Management | Zero-Energy Cool Chamber (ZECC) | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 2 | needs_review | How does a Zero-Energy Cool Chamber (ZECC) keep fresh produce cool without electricity? |
| `POSTHARV_013` | General | Post-Harvest Management | Curbing Onion & Potato Sprouting | `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 2 | verified | How should onions and potatoes be cured and stored cleanly to curb rotting and sprouting? |
| `POSTHARV_014` | General | Post-Harvest Management | Crop Budgeting & Cost Reduction | `ICAR_Farm_Budgeting_Cost_Reduction_PostHarvest.pdf` | 1 | verified | How can farmers prepare a farm budget and meaningfully reduce cultivation costs? |
| `POSTHARV_015` | General | Post-Harvest Management | FPO Marketing & MSP Methodology | `ICAR_Farm_Budgeting_Cost_Reduction_PostHarvest.pdf` | 2 | verified | How does MSP procurement work and how should farmers check current mandi prices honestly? |
| `MODERN_001` | General | Modern Agriculture | Precision Agriculture Overview | `ICAR_Precision_Farming_Drones_IoT_Protected.pdf` | 1 | verified | What is Precision Agriculture and how does it help Indian smallholders? |
| `MODERN_002` | General | Modern Agriculture | Agricultural Drones (Kisan Drones) | `ICAR_Precision_Farming_Drones_IoT_Protected.pdf` | 1 | verified | How do Kisan Drones help farmers and what safety rules apply to drone spraying? |
| `MODERN_003` | General | Modern Agriculture | IoT-Based Smart Irrigation | `Precision_Farming_IoT_Sensors.pdf` | 4 | verified | What is IoT-based Smart Irrigation and how does it conserve electricity and water? |
| `MODERN_004` | General | Modern Agriculture | What is Smart Farming | `ICAR_Precision_Farming_Drones_IoT_Protected.pdf` | 1 | verified | What is Smart Farming and how does digital technology connect with traditional agronomy? |
| `MODERN_005` | General | Modern Agriculture | How Soil Sensors Work | `Precision_Farming_IoT_Sensors.pdf` | 4 | verified | How do soil moisture, temperature, and EC/NPK sensors actually work in fields? |
| `MODERN_006` | General | Modern Agriculture | Greenhouse & Polyhouse Cultivation | `ICAR_Precision_Farming_Drones_IoT_Protected.pdf` | 2 | verified | What is Greenhouse / Polyhouse cultivation and which crops give the best return inside? |
| `MODERN_007` | General | Modern Agriculture | Hydroponics Basics & Viability | `ICAR_Precision_Farming_Drones_IoT_Protected.pdf` | 2 | verified | What is Hydroponics and where is it genuinely practical in India? |
| `MODERN_008` | General | Modern Agriculture | Protected Cultivation Benefits | `ICAR_Precision_Farming_Drones_IoT_Protected.pdf` | 2 | verified | What types of Protected Cultivation fit small and medium farmers outside costly glasshouses? |
| `MODERN_009` | General | Modern Agriculture | AI & Satellite Crop Monitoring | `ICAR_Precision_Farming_Drones_IoT_Protected.pdf` | 1 | verified | How can AI and Satellite NDVI indices support crop monitoring and pest diagnosis? |
| `MODERN_010` | General | Modern Agriculture | Automated Drip & Fertigation Valves | `Precision_Farming_IoT_Sensors.pdf` | 4 | verified | What is Automated Irrigation and how does timer vs sensor automation differ? |
| `MODERN_011` | General | Modern Agriculture | Solar Crop Dryers & Cold Packs | `ICAR_Precision_Farming_Drones_IoT_Protected.pdf` | 2 | needs_review | How do Solar Tunnel Dryers improve spice and grain drying hygiene? |
| `MODERN_012` | General | Modern Agriculture | Precision Seed Drills & Zero-Till | `ICAR_Precision_Farming_Drones_IoT_Protected.pdf` | 1 | needs_review | How do Happy Seeder, Super Seeder, and Zero-Till drills help stop stubble burning? |
| `MODERN_013` | General | Modern Agriculture | Vertical Nursery & Plug Trays | `ICAR_Chilli_Tomato_Vegetable_Guide.pdf` | 1 | needs_review | How do Pro-Tray plug nurseries and vegetable grafting boost vegetable survival? |
| `MODERN_014` | General | Modern Agriculture | Solar Pest Traps & Digital Advisories | `NCIPM_Cotton_Chilli_Oilseed_Sucking_Pests.pdf` | 1 | verified | How do solar insect light traps and mobile weather apps aid modern crop protection? |
| `MODERN_015` | General | Modern Agriculture | Custom Hiring & Farm Mechanization Economics | `ICAR_Farm_Budgeting_Cost_Reduction_PostHarvest.pdf` | 1 | verified | How should smallholders adopt modern farm machinery without falling into tractor debt? |
| `WEED_001` | General | Weed Management | Critical Weed Competition Window | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 2 | verified | What is the 'Critical Period of Crop-Weed Competition' and why are the first 45 days vital? |
| `WEED_002` | General | Weed Management | Herbicide Resistance Mitigation | `Weed_Management_Guide.pdf` | 11 | verified | How does herbicide resistance evolve (like Phalaris minor in wheat) and how do we stop it? |
| `WEED_003` | General | Weed Management | Pre- vs Post-Emergence Herbicides | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 2 | verified | What is the difference between Pre-Emergence and Post-Emergence herbicides? |
| `WEED_004` | General | Weed Management | Herbicide Nozzle & Tank Calibration | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 2 | verified | Which nozzles should spray herbicides and why keep herbicide sprayers separate? |
| `WEED_005` | General | Weed Management | Controlling Tough Cyperus & Cynodon | `Weed_Management_Guide.pdf` | 11 | needs_review | How can stubborn perennial weeds like Cyperus rotundus (Nutgrass) and Bermuda grass be controlled? |
| `WEED_006` | General | Weed Management | Parasitic Weeds (Striga & Orobanche) | `Weed_Management_Guide.pdf` | 11 | needs_review | How do farmers manage parasitic weeds like Striga, Orobanche, and Dodder (Cuscuta)? |
| `WEED_007` | General | Weed Management | Parthenium (Congress Grass) Control | `Weed_Management_Guide.pdf` | 11 | needs_review | Why is Parthenium (Congress grass) dangerous on farm bunds and how is it suppressed? |
| `WEED_008` | General | Weed Management | Direct Seeded Rice (DSR) Weed Plan | `ICAR_Paddy_Rice_Cultivation_Manual.pdf` | 1 | verified | Why are weeds the #1 challenge in Direct Seeded Rice (DSR) and how are they controlled? |
| `WEED_009` | General | Weed Management | Conoweeder & Mechanical Weeders | `ICAR_Paddy_Rice_Cultivation_Manual.pdf` | 1 | verified | How do Conoweeders and Power Weeders slash weeding labour and boost yields? |
| `WEED_010` | General | Weed Management | Intercrop-Safe Weed Control | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 2 | verified | Which herbicides are safe vs unsafe when intercropping cereals with legumes? |
| `WEED_011` | General | Weed Management | Vegetable Crop Weed Care | `Weed_Management_Guide.pdf` | 11 | verified | How should weeds be managed in short-duration vegetables like Onion, Okra, and Brinjal? |
| `WEED_012` | General | Weed Management | Orchard Weed & Basin Management | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 1 | verified | How should weeds be managed cleanly in fruit orchards without harming shallow tree feeder roots? |
| `WEED_013` | General | Weed Management | Aquatic Weeds in Farm Ponds & Channels | `Weed_Management_Guide.pdf` | 11 | needs_review | How should farm irrigation channels and farm ponds be kept free of aquatic weeds? |
| `WEED_014` | General | Weed Management | Safe Glyphosate / Non-Selective Precautions | `Weed_Management_Guide.pdf` | 11 | needs_review | What strict safety and legal rules apply to non-selective herbicides on fallow land/bunds? |
| `WEED_015` | General | Weed Management | Preventing Herbicide Crop Injury | `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 2 | verified | How can farmers prevent herbicide crop injury (phytotoxicity) cleanly? |
| `CLIMATE_001` | General | Weather & Climate | Excessive Rainfall Field Rescue | `CRIDA_Climate_Smart_Rainfall_HeatStress_Management.pdf` | 1 | verified | What should farmers do immediately during and right after excessive heavy rainfall? |
| `CLIMATE_002` | General | Weather & Climate | Heatwave & Heat Stress Protection | `CRIDA_Climate_Smart_Rainfall_HeatStress_Management.pdf` | 2 | verified | How can standing crops be protected during severe heatwaves (>38-42°C)? |
| `CLIMATE_003` | General | Weather & Climate | Frost Protection in Rabi | `CRIDA_Climate_Smart_Rainfall_HeatStress_Management.pdf` | 2 | verified | How can farmers protect winter crops like potato, mustard, and tomato from frost injury? |
| `CLIMATE_004` | General | Weather & Climate | Delayed Monsoon Contingency Crops | `CRIDA_Climate_Smart_Rainfall_HeatStress_Management.pdf` | 1 | verified | What contingency crop plans work when monsoon rains are delayed past July? |
| `CLIMATE_005` | General | Weather & Climate | IMD Meghdoot & Damini Usage | `CRIDA_Climate_Smart_Rainfall_HeatStress_Management.pdf` | 2 | verified | How should farmers use IMD's official Meghdoot and Damini apps for field decisions? |
| `CLIMATE_006` | General | Weather & Climate | Cyclone Pre- & Post-Harvest Steps | `CRIDA_Climate_Smart_Rainfall_HeatStress_Management.pdf` | 1 | verified | What preparations protect crops before a cyclone alert and rescue farms afterward? |
| `CLIMATE_007` | General | Weather & Climate | Telangana Agro-Climatic Zones & Crops | `PJTSAU_Telangana_Crop_Advisory_and_Rythu_Bharosa.pdf` | 1 | verified | What regional cropping advisories does PJTSAU recommend across Telangana zones? |
| `CLIMATE_008` | General | Weather & Climate | Andhra Pradesh Regional Advisories (ANGRAU) | `ANGRAU_Andhra_Pradesh_Coastal_Rayalaseema_Guide.pdf` | 1 | verified | What regional crop systems does ANGRAU recommend for Coastal AP vs Rayalaseema? |
| `CLIMATE_009` | General | Crop Production | Turmeric Rhizome Production Care | `ICAR_Turmeric_Sugarcane_Soybean_Orchards.pdf` | 1 | verified | How should Turmeric be planted, mulched, and protected against rhizome rot? |
| `CLIMATE_010` | General | Crop Production | Pulses (Greengram & Blackgram) Management | `ICAR_Maize_Groundnut_Pulses_Manual.pdf` | 2 | verified | What key management steps boost Greengram (Moong) and Blackgram (Urad) yields? |
| `CLIMATE_011` | General | Weather & Climate | Climate-Resilient Varieties (NICRA) | `CRIDA_Climate_Smart_Rainfall_HeatStress_Management.pdf` | 2 | verified | What are NICRA / ICAR climate-resilient varieties for drought, flood, and heat zones? |
| `CLIMATE_012` | General | Weather & Climate | Crop Residue Management (No Burning) | `ICAR_Black_Red_Sandy_Saline_Soil_Fertility.pdf` | 2 | verified | Why must crop residues never be burned and how should farmers manage paddy straw? |
| `CLIMATE_013` | General | Seeds & Sowing | FIR Seed Treatment Sequence | `ICAR_Seed_Treatment_Germination_Nursery_Storage.pdf` | 1 | verified | What is the exact 'FIR' sequence for treating seeds cleanly before sowing? |
| `CLIMATE_014` | General | Seeds & Sowing | Home Rag-Doll Germination Test | `ICAR_Seed_Treatment_Germination_Nursery_Storage.pdf` | 1 | verified | How do farmers run a simple accurate Seed Germination Test at home before sowing? |
| `CLIMATE_015` | General | Weather & Climate | Contingency Livestock & Mixed Resilience | `CRIDA_Climate_Smart_Rainfall_HeatStress_Management.pdf` | 1 | verified | Why does integrating dairy/goats/fodder & horticulture stabilize climate-stressed small farms? |

## Sample Complete Trilingual Records (EN / TE / HI + Follow-ups)

### PADDY_008 — Paddy (NPK Fertilizer Schedule)
- **Source Citation:** `Rice_Cultivation_Manual.pdf` (Page 12) — ICAR / MoA&FW Seed Repository (`verified`)
- **EN Q:** What is the best fertilizer schedule for paddy using Urea, DAP, and MOP?
- **EN A:** Per ICAR Rice Cultivation Manual guidelines (confirm exact dose via Soil Health Card): general irrigated target is 40-60 kg N, 20-25 kg P2O5, and 20-25 kg K2O/ha for moderate yields up to higher HYV rates (100-120 kg N/ha) based on soil tests. Apply full P2O5 (DAP/SSP) and 50% K2O (MOP) + 50% N as basal dose at final puddling, plus Zinc Sulphate @ 20-25 kg/ha where deficient (not mixed directly with DAP). Avoid over-applying nitrogen.
- **TE Q:** వరి పంటకు యూరియా, డీఏపీ (DAP), ఎంఓపీ (MOP) ఎరువుల సరైన మోతాదు ఏమిటి?
- **TE A:** భూసార పరీక్ష (Soil Health Card) ఆధారంగా తుది మోతాదును నిర్ణయించాలి. సాధారణంగా 50% నత్రజని, పూర్తి భాస్వరం (DAP/SSP) మరియు 50% పొటాష్ (MOP) ను చివరి దమ్ములో బేసల్ ఎరువుగా వేయాలి. లోపం ఉన్న నేలల్లో ఎకరాకు 10 కిలోల జింక్ సల్ఫేట్ (DAP తో కలపకుండా విడిగా) వేసి, మిగిలిన నత్రజనిని దశలవారీగా అందించాలి.
- **HI Q:** धान की फसल के लिए यूरिया, डीएपी (DAP) और एमओपी (MOP) का सही उर्वरक कार्यक्रम क्या है?
- **HI A:** सटीक मात्रा के लिए मृदा स्वास्थ्य कार्ड जांच कराएं। ICAR दिशानिर्देशों के अनुसार अंतिम पडलिंग के समय पूरा फास्फोरस (DAP/SSP), 50% पोटाश (MOP) और 50% नाइट्रोजन बुनियादी खुराक के रूप में दें। जिंक की कमी होने पर जिंक सल्फेट अलग से डालें (DAP के साथ न मिलाएं) तथा शेष यूरिया को 2-3 किस्तों में बांटकर डालें।
- **Follow-ups:** Why should Zinc Sulphate not be mixed directly with DAP? / జింక్ సల్ఫేట్ ను DAP తో నేరుగా ఎందుకు కలపకూడదు? / जिंक सल्फेट को DAP के साथ सीधे क्यों नहीं मिलाना चाहिए? | How do I identify Zinc deficiency (Khaira) in paddy? / వరిలో జింక్ లోపం (ఖైరా తెగులు) లక్షణాలు ఎలా ఉంటాయి? / धान में जिंक की कमी (खैरा रोग) की पहचान कैसे करें? | When should top dressing potassium be applied in paddy? / వరిలో రెండవ దఫా పొటాష్ ఎప్పుడు వేయాలి? / धान में पोटाश की दूसरी खुराक कब देनी चाहिए?

### COTTON_008 — Cotton (Whitefly Control in Cotton)
- **Source Citation:** `NCIPM_Cotton_Chilli_Oilseed_Sucking_Pests.pdf` (Page 1) — ICAR-NCIPM & ICAR-CICR (`verified`)
- **EN Q:** How can I control whiteflies in cotton without triggering resurgence?
- **EN A:** Monitor cotton leaf undersides regularly. Prevention & Bio-IPM: Eliminate alternate host weeds (Abutilon, Parthenium); install 15-20 yellow sticky traps/acre; avoid excess nitrogen and synthetic pyrethroid sprays which kill natural predators and cause whitefly resurgence. Spray Neem Oil 10,000 ppm @ 3 ml/L or Verticillium lecanii @ 5 g/L early. Only when ETL (6-8 adults/leaf) is crossed, spray Diafenthiuron 50% WP @ 1.2 g/L or Flonicamid/Pyriproxyfen targeting leaf undersides.
- **TE Q:** పత్తిలో తెల్లదోమను (Whitefly) పురుగు మందుల నిరోధకత పెరగకుండా ఎలా నియంత్రించాలి?
- **TE A:** ఆకుల అడుగు భాగాన్ని నిరంతరం గమనించాలి. పొలం గట్లపై కలుపు మొక్కలు తీసివేసి, ఎకరాకు 15-20 పసుపు జిగురు అట్టలు పెట్టాలి. సింథటిక్ పైరిథ్రాయిడ్ మందులు మరియు అధిక యూరియా వాడరాదు (ఇవి తెల్లదోమ ఉధృతిని పెంచుతాయి). తొలి దశలో వేప నూనె (3 మి.లీ/లీటరు) వాడండి; ఆకుకు 6-8 దోమలు (ETL) దాటినప్పుడే డైయాఫెంథ్యూరాన్ (1.2 గ్రా/లీటరు) పిచికారీ చేయాలి.
- **HI Q:** कपास में सफेद मक्खी (व्हाइटफ्लाई) को प्रभावी ढंग से कैसे नियंत्रित करें?
- **HI A:** पत्तियों की निचली सतह की नियमित जांच करें। खेत के पास के खरपतवार नष्ट करें, प्रति एकड़ 15-20 पीले चिपचिपे ट्रैप (येलो स्टिकी ट्रैप) लगाएं और सिंथेटिक पाइरेथ्रॉइड के छिड़काव से बचें। शुरुआती अवस्था में नीम तेल (3 मिली/लीटर) या वर्टीसिलियम लिकैनी (5 ग्राम/लीटर) डालें। 6-8 वयस्क/पत्ती का स्तर पार होने पर डाइफेनथ्यूरॉन (1.2 ग्राम/लीटर) का छिड़काव करें।
- **Follow-ups:** Why do synthetic pyrethroids cause whitefly resurgence? / పైరిథ్రాయిడ్ మందుల వల్ల తెల్లదోమ ఉధృతి ఎందుకు పెరుగుతుంది? / पाइरेथ्रॉइड कीटनाशकों से सफेद मक्खी का प्रकोप क्यों बढ़ता है? | What secondary problem does whitefly honeydew cause? / తెల్లదోమ విసర్జించే తేనె లాంటి జిగురు వల్ల ఏ నష్టం కలుగుతుంది? / सफेद मक्खी के चिपचिपे पदार्थ से कौन सी समस्या होती है? | How do yellow sticky traps help in cotton IPM? / పత్తిలో పసుపు జిగురు అట్టలు ఎలా పనిచేస్తాయి? / कपास में पीले चिपचिपे ट्रैप कैसे मदद करते हैं?

### CHILLI_011 — Chilli (Chilli Flower Dropping)
- **Source Citation:** `ICAR_Wilt_RootRot_LeafCurl_and_FlowerDrop.pdf` (Page 2) — ICAR-IIHR & TNAU Agritech (`verified`)
- **EN Q:** What causes flower dropping in chilli and how do I stop it?
- **EN A:** Main causes of flower drop in chilli: (1) Boron micronutrient deficiency lowering pollen viability, (2) Hormonal stress under daytime heat >35°C or uneven moisture/waterlogging swings, and (3) Thrips/mites injuring floral buds. Remedy: Control thrips/mites first; maintain even drip irrigation; foliar spray Solubor/Boron 20% @ 1 g/L at bud initiation and NAA 4.5% SL @ 2 ml per 10 L water at 45 & 60 DAT during cool morning hours (never exceed recommended NAA dose).
- **TE Q:** మిరపలో పూత రాలడానికి కారణాలు ఏమిటి మరియు ఎలా అరికట్టాలి?
- **TE A:** మిరపలో పూత రాలడానికి ప్రధాన కారణాలు: బోరాన్ లోపం, అధిక ఎండ (>35°C) లేదా నీటి హెచ్చుతగ్గులు, మరియు తామర పురుగుల దాడి. నివారణ: ముందుగా తామరను నివారించి, డ్రిప్ ద్వారా స్థిరమైన తేమ ఉంచాలి. మొగ్గ దశలో లీటరు నీటికి 1 గ్రా బోరాన్ మరియు 45, 60 రోజులకు 10 లీటర్ల నీటిలో 2 మి.లీ NAA చల్లటి సమయంలో పిచికారీ చేయాలి.
- **HI Q:** मिर्च में फूल झड़ने के क्या कारण हैं और इसे कैसे रोकें?
- **HI A:** मुख्य कारण: बोरॉन की कमी से परागण में कमी, 35°C से अधिक गर्मी या अनियमित सिंचाई, तथा थ्रिप्स/माइट्स द्वारा कलियों को नुकसान। उपाय: पहले कीट नियंत्रित करें, नियमित ड्रिप सिंचाई बनाए रखें और कली अवस्था में बोरॉन (1 ग्राम/लीटर) तथा रोपाई के 45 व 60 दिन बाद 10 लीटर पानी में 2 मिली NAA का सुबह छिड़काव करें।
- **Follow-ups:** What happens if NAA is over-dosed on chilli crops? / మిరపలో NAA మందు మోతాదు ఎక్కువైతే ఏమవుతుంది? / मिर्च पर NAA की अधिक मात्रा डालने से क्या नुकसान होता है? | How do you check if thrips are hiding inside chilli flowers? / మిరప పూత లోపల తామర పురుగులు ఉన్నాయో లేదో ఎలా చూడాలి? / मिर्च के फूलों के अंदर थ्रिप्स की जांच कैसे करें? | Can spraying Potassium Nitrate help chilli fruit set during heat? / వేడి ఎక్కువగా ఉన్నప్పుడు 13:0:45 వాడటం వల్ల కాయ కట్టు పెరుగుతుందా? / क्या गर्मी में पोटैशियम नाइट्रेट के छिड़काव से फल सेटिंग बेहतर होती है?

### TOMATO_008 — Tomato (Tomato Bacterial Wilt)
- **Source Citation:** `ICAR_Wilt_RootRot_LeafCurl_and_FlowerDrop.pdf` (Page 1) — ICAR-IIHR & TNAU Agritech (`verified`)
- **EN Q:** How do farmers distinguish and prevent Bacterial Wilt in tomato?
- **EN A:** Symptoms (Ralstonia solanacearum): Plants collapse and wilt suddenly while still green (without prior yellowing) in warm waterlogged soils. Diagnostic Ooze Test: Suspend a clean cut lower stem segment in a clear glass of water—within 5-10 minutes, milky white bacterial threads stream downward. Management (no chemical cure once wilted): Plant wilt-tolerant varieties (Arka Rakshak), rotate with maize/marigold, raise drainage beds, incorporate Bleaching Powder/Pseudomonas fluorescens, and rogue infected plants promptly.
- **TE Q:** టమాటాలో బ్యాక్టీరియా ఎండు తెగులును (Bacterial Wilt) ఎలా గుర్తించి నివారించాలి?
- **TE A:** లక్షణాలు: ఆకులు పసుపు రంగులోకి మారకుండానే మొక్క పచ్చగా ఉండగానే అకస్మాత్తుగా వడలిపోతుంది. గ్లాసు స్వచ్ఛమైన నీటిలో కోసిన కాండం ముక్కను ఉంచితే 5 నిమిషాల్లో తెల్లటి పాల వంటి దారాలు క్రిందికి దిగుతాయి (Ooze test). నివారణ: మందులు పనిచేయవు కాబట్టి తట్టుకునే అర్క రక్షక్ రకం వాడాలి, ఎత్తైన బోదెలు, పంట మార్పిడి మరియు సూడోమోనాస్ ఫ్లోరెసెన్స్ వాడాలి.
- **HI Q:** टमाटर में जीवाणु उकठा (बैक्टीरियल विल्ट) की जांच और रोकथाम कैसे करें?
- **HI A:** लक्षण: पत्ते पीले पड़े बिना ही पूरा हरा पौधा अचानक मुरझा जाता है। पहचान (ऊज़ टेस्ट): तने का कटा टुकड़ा साफ पानी के गिलास में रखने पर 5-10 मिनट में दूधिया सफेद धागे नीचे निकलते दिखते हैं। रोकथाम: रोग होने पर कोई रासायनिक इलाज नहीं है; अतः अर्का रक्षक जैसी प्रतिरोधी किस्म बोएं, ऊंची मेड़ें बनाएं, मक्का/गेंदा से फसल चक्र अपनाएं और स्यूडोमोनास उपयोग करें।
- **Follow-ups:** What does the simple water glass ooze test confirm? / నీటి గ్లాసు ఊజ్ పరీక్ష (Ooze test) ఏ వ్యాధిని నిర్ధారిస్తుంది? / पानी के गिलास वाला ऊज़ टेस्ट किस रोग की पुष्टि करता है? | How does Pseudomonas fluorescens protect tomato roots? / సూడోమోనాస్ ఫ్లోరెసెన్స్ టమాటా వేర్లను ఎలా కాపాడుతుంది? / स्यूडोमोनास फ्लोरोसेंस टमाटर की जड़ों की रक्षा कैसे करता है? | What separates Bacterial Wilt from fungal Root Rot? / బ్యాక్టీరియా ఎండుకు మరియు శిలీంధ్ర వేరుకుళ్ళుకు తేడా ఏమిటి? / बैक्टीरियल विल्ट और फफूंद जनित जड़ सड़न में क्या अंतर है?

### WHEAT_007 — Wheat (Crown Root Initiation (CRI))
- **Source Citation:** `Wheat_Cultivation_Practices.pdf` (Page 10) — ICAR / MoA&FW Seed Repository (`verified`)
- **EN Q:** What is Crown Root Initiation (CRI) in wheat and why is irrigation vital then?
- **EN A:** Around 20-25 days after sowing, the permanent root system ('crown roots') emerges from the crown node ~2 cm below soil surface to take over full water and nutrient uptake from temporary seminal roots. If the top 2-5 cm soil is dry at 21-25 DAS, crown roots fail to strike and tiller numbers collapse—causing an irreversible yield drop of up to 8-10 quintals/ha even if irrigated later.
- **TE Q:** గోధుమలో క్రౌన్ రూట్ ఇనిషియేషన్ (CRI) అంటే ఏమిటి మరియు ఆ దశలో తడి ఎందుకు అత్యంత ముఖ్యం?
- **TE A:** విత్తిన 20-25 రోజులకు నేల పైనుండి 2 సెం.మీ. లోతులో మొక్కకు శాశ్వత వేర్లు (Crown roots) పుడతాయి. సరిగ్గా ఈ సమయంలో పైమట్టి ఎండితే శాశ్వత వేర్లు రాక పిలకలు ఆగిపోతాయి, తర్వాత ఎన్ని తడులు పెట్టినా హెక్టారుకు 8-10 క్వింటాళ్ళ వరకు దిగుబడి నష్టం జరుగుతుంది.
- **HI Q:** गेहूं में क्रॉउन रूट इनीशिएशन (CRI) क्या है और इस समय सिंचाई क्यों महत्वपूर्ण है?
- **HI A:** बुवाई के 20-25 दिन बाद मिट्टी की ऊपरी 2 सेमी सतह से गेहूं की स्थायी जड़ें ('ताज जड़ें') निकलती हैं जो पूरे पौधे को पोषण देती हैं। यदि इस समय ऊपरी मिट्टी सूखी रहे तो कल्ले कम बनते हैं और बाद में सिंचाई करने पर भी उपज में 8-10 क्विंटल/हेक्टेयर तक की अपूरणीय क्षति हो सकती है।
- **Follow-ups:** What happens if CRI irrigation is delayed by 10 days? / CRI దశలో నీటి తడిని 10 రోజులు ఆలస్యం చేస్తే ఏమవుతుంది? / CRI सिंचाई में 10 दिन की देरी करने से क्या नुकसान होता है? | Should first irrigation be deep flooded or light shallow wetting? / మొదటి CRI తడి తేలికగా ఇవ్వాలా లేక పొలం నిండుగా కట్టాలా? / क्या पहली CRI सिंचाई हल्की होनी चाहिए या भारी? | How can farmers inspect crown root emergence in the field? / పొలంలో క్రౌన్ రూట్ వేర్లు వస్తున్నాయో లేదో ఎలా చూడాలి? / खेत में ताज जड़ों (क्रॉउन रूट) के निकलने की जांच कैसे करें?

### SOIL_001 — General (Soil pH Basics)
- **Source Citation:** `MoAFW_Soil_Testing_pH_and_Land_Preparation.pdf` (Page 2) — MoA&FW Soil Health Card Division (`verified`)
- **EN Q:** What is soil pH and why does it matter for crop nutrient uptake?
- **EN A:** Soil pH measures soil acidity or alkalinity on a 0-14 scale (7.0 is neutral). Most field crops and vegetables absorb nutrients (N, P, K, Ca, Zn, Fe) most efficiently in the slightly acidic to neutral range of 6.0-7.5. Below pH 5.5 (acidic), Phosphorus ties up with Iron/Aluminum and aluminum toxicity harms roots; above pH 8.2 (alkaline/sodic), Zinc, Iron, Boron, and Phosphorus become locked and unavailable.
- **TE Q:** నేల pH అంటే ఏమిటి మరియు పంట పోషకాల గ్రహణలో దీని ప్రాముఖ్యత ఏమిటి?
- **TE A:** నేల pH అనేది మట్టిలోని ఆమ్ల లేదా క్షార స్వభావాన్ని 0 నుండి 14 స్కేలుపై కొలుస్తుంది (7.0 తటస్థం). చాలా పంటలకు N, P, K మరియు జింక్, ఇనుము వంటి పోషకాలు బాగా అందాలంటే నేల pH 6.0 నుండి 7.5 మధ్య ఉండాలి. pH 5.5 కంటే తగ్గితే ఆమ్లత్వం వల్ల, 8.2 కంటే పెరిగితే క్షారత్వం వల్ల పోషకాలు మొక్కకు అందకుండా నిలిచిపోతాయి.
- **HI Q:** मिट्टी का pH क्या है और फसल के पोषण में यह क्यों महत्वपूर्ण है?
- **HI A:** मिट्टी का pH 0 से 14 के पैमाने पर अम्लता या क्षारीयता मापता है (7.0 उदासीन है)। अधिकांश फसलों के लिए 6.0-7.5 का pH सर्वोत्तम होता है, जिसमें सभी मुख्य और सूक्ष्म पोषक तत्व आसानी से मिलते हैं। pH 5.5 से नीचे (अम्लीय) या 8.2 से ऊपर (क्षारीय) होने पर फास्फोरस, जिंक और आयरन जैसे तत्व जड़ों को उपलब्ध नहीं हो पाते।
- **Follow-ups:** What soil amendment reclaims acidic pH below 5.5? / ఆమ్ల నేలలను (pH < 5.5) బాగు చేయడానికి ఏమి వేయాలి? / 5.5 से कम अम्लीय pH सुधारने के लिए मिट्टी में क्या डालें? | How is sodic alkaline pH > 8.5 reclaimed using gypsum? / క్షార/చౌడు నేలలను (pH > 8.5) జిప్సంతో ఎలా బాగు చేయాలి? / 8.5 से अधिक क्षारीय (ऊसर) मिट्टी को जिप्सम से कैसे सुधारें? | Does organic compost buffer extreme soil pH swings cleanly? / సేంద్రీయ ఎరువులు నేల pH సమతుల్యతను కాపాడతాయా? / क्या जैविक खाद मिट्टी के pH को संतुलित रखने में मदद करती है?

### SCHEME_001 — General (PM-KISAN Overview)
- **Source Citation:** `MoAFW_Central_Farmer_Schemes_PMKISAN_PMFBY_KCC.pdf` (Page 1) — Ministry of Agriculture & Farmers Welfare (MoA&FW) (`verified`)
- **EN Q:** What is the PM-KISAN scheme and how much financial assistance does it provide?
- **EN A:** PM-KISAN (Pradhan Mantri Kisan Samman Nidhi) is a Central Sector income-support scheme providing Rs. 6,000 per year directly into eligible landholding farmer families' Aadhaar-seeded bank accounts in three equal Rs. 2,000 DBT installments every four months. Verify latest installment rules and beneficiary status strictly on the official portal https://pmkisan.gov.in.
- **TE Q:** పీఎం-కిసాన్ (PM-KISAN) పథకం అంటే ఏమిటి మరియు రైతులకు ఎంత ఆర్థిక సహాయం అందుతుంది?
- **TE A:** ప్రధానమంత్రి కిసాన్ సమ్మాన్ నిధి (PM-KISAN) ద్వారా అర్హులైన భూమి గల రైతు కుటుంబాలకు ఏడాదికి రూ. 6,000 ఆర్థిక సహాయం ప్రతి 4 నెలలకొకసారి రూ. 2,000 చొప్పున మూడు సమాన విడతల్లో నేరుగా ఆధార్-సీడెడ్ బ్యాంకు ఖాతాలోకి (DBT) జమ అవుతుంది. తాజా స్థితిని pmkisan.gov.in లో తనిఖీ చేసుకోవచ్చు.
- **HI Q:** पीएम-किसान (PM-KISAN) योजना क्या है और इसमें किसानों को कितनी आर्थिक सहायता मिलती है?
- **HI A:** प्रधानमंत्री किसान सम्मान निधि (PM-KISAN) के तहत पात्र भूमिधारक किसान परिवारों को हर वर्ष 6,000 रुपये की सहायता तीन बराबर किस्तों (हर चार माह में 2,000 रुपये) में सीधे आधार-लिंक्ड बैंक खाते (DBT) में भेजी जाती है। नवीनतम स्थिति व नियमों की पुष्टि pmkisan.gov.in पर करें।
- **Follow-ups:** What e-KYC and land verification steps are mandatory for PM-KISAN? / PM-KISAN డబ్బులు రావడానికి e-KYC మరియు భూమి సీడింగ్ ఎందుకు తప్పనిసరి? / PM-KISAN की किस्त पाने के लिए e-KYC और भू-सत्यापन क्यों अनिवार्य है? | Who is excluded from PM-KISAN eligibility? / PM-KISAN పథకానికి ఎవరు అనర్హులు? / PM-KISAN योजना के लिए कौन से लोग पात्र नहीं हैं? | How can a farmer check PM-KISAN beneficiary payment status online? / PM-KISAN డబ్బులు పడ్డాయో లేదో ఆన్‌లైన్‌లో ఎలా చూసుకోవాలి? / किसान ऑनलाइन PM-KISAN भुगतान की स्थिति कैसे जांच सकते हैं?
