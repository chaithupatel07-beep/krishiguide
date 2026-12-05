# AgriAI – Document-to-Answer Verification Mapping

Every Q&A record in `agricultural_qa` is mapped against actual indexed PDF chunks in `agriai.db` (`46` distinct cited PDF documents across primary & secondary `qa_document_mapping` links).

| Document Name | Linked Q&A Count | Cited Pages | Sample Question IDs |
| :--- | :---: | :--- | :--- |
| `ICAR_Soybean_Redgram_Sugarcane_Manual.pdf` | 58 | 1, 2 | `COTTON_003`, `COTTON_008`, `COTTON_011`, `COTTON_015`, `MAIZE_003`, `MAIZE_005` (+52 more) |
| `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` | 46 | 1, 2 | `PADDY_001`, `PADDY_015`, `CHILLI_015`, `TOMATO_015`, `MAIZE_014`, `MAIZE_015` (+40 more) |
| `ICAR_Mango_Orchard_and_Weed_Management.pdf` | 40 | 1, 2 | `PADDY_011`, `COTTON_014`, `MAIZE_011`, `GROUNDNUT_012`, `REDGRAM_011`, `MANGO_001` (+34 more) |
| `CRIDA_Drought_Mulching_Rainwater_Conservation.pdf` | 37 | 1, 2 | `PADDY_006`, `GROUNDNUT_007`, `REDGRAM_005`, `REDGRAM_007`, `REDGRAM_010`, `REDGRAM_013` (+31 more) |
| `ICAR_Black_Red_Sandy_Saline_Soil_Fertility.pdf` | 35 | 1, 2 | `PADDY_002`, `PADDY_004`, `COTTON_002`, `CHILLI_004`, `MAIZE_004`, `GROUNDNUT_002` (+29 more) |
| `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` | 34 | 1, 2 | `SOIL_005`, `SOIL_010`, `SOIL_011`, `SOIL_012`, `SOIL_013`, `FERT_007` (+28 more) |
| `ICAR_WTC_Drip_Sprinkler_AWD_Water_Scheduling.pdf` | 31 | 1, 2 | `PADDY_010`, `COTTON_005`, `COTTON_007`, `CHILLI_003`, `CHILLI_006`, `TOMATO_003` (+25 more) |
| `ICAR_Precision_Farming_Drones_IoT_Protected.pdf` | 30 | 1, 2 | `TOMATO_002`, `TOMATO_012`, `SOIL_001`, `FERT_011`, `FERT_014`, `IRRIG_009` (+24 more) |
| `ICAR_Turmeric_Sugarcane_Soybean_Orchards.pdf` | 29 | 1, 2 | `SOYBEAN_002`, `SOYBEAN_004`, `SOYBEAN_005`, `SOYBEAN_008`, `SOYBEAN_009`, `SUGARCANE_002` (+23 more) |
| `Soil_Health_Guide.pdf` | 28 | 12, 3, 8 | `MAIZE_012`, `GROUNDNUT_002`, `GROUNDNUT_006`, `GROUNDNUT_011`, `GROUNDNUT_013`, `REDGRAM_006` (+22 more) |
| `AgriAI_FAQ_Troubleshooting_Quick_Reference_EN.pdf` | 27 | 1, 2 | `PADDY_005`, `PADDY_006`, `PADDY_014`, `COTTON_010`, `COTTON_012`, `COTTON_013` (+21 more) |
| `ICAR_Maize_Groundnut_Pulses_Manual.pdf` | 27 | 1, 2 | `MAIZE_001`, `MAIZE_002`, `MAIZE_003`, `MAIZE_004`, `MAIZE_005`, `MAIZE_006` (+21 more) |
| `ICAR_Seed_Treatment_Germination_Nursery_Storage.pdf` | 25 | 1, 2 | `PADDY_003`, `PADDY_004`, `COTTON_003`, `MAIZE_002`, `MAIZE_015`, `GROUNDNUT_015` (+19 more) |
| `ICAR_Wilt_RootRot_LeafCurl_and_FlowerDrop.pdf` | 25 | 1, 2 | `COTTON_011`, `COTTON_012`, `CHILLI_007`, `CHILLI_009`, `CHILLI_010`, `CHILLI_011` (+19 more) |
| `ICAR_Chilli_Tomato_Vegetable_Guide.pdf` | 25 | 1, 2 | `CHILLI_001`, `CHILLI_002`, `CHILLI_003`, `CHILLI_004`, `CHILLI_005`, `CHILLI_008` (+19 more) |
| `ANGRAU_Andhra_Pradesh_Coastal_Rayalaseema_Guide.pdf` | 22 | 1, 2 | `PADDY_001`, `CHILLI_004`, `GROUNDNUT_001`, `GROUNDNUT_004`, `GROUNDNUT_009`, `REDGRAM_013` (+16 more) |
| `NCIPM_Cotton_Chilli_Oilseed_Sucking_Pests.pdf` | 22 | 1, 2 | `COTTON_008`, `COTTON_009`, `COTTON_010`, `COTTON_011`, `CHILLI_007`, `CHILLI_008` (+16 more) |
| `ICAR_Farm_Budgeting_Cost_Reduction_PostHarvest.pdf` | 21 | 1, 2 | `PADDY_003`, `PADDY_004`, `PADDY_005`, `PADDY_007`, `PADDY_008`, `TOMATO_015` (+15 more) |
| `ICAR_Leaf_Yellowing_Deficiencies_and_Blights.pdf` | 21 | 1, 2 | `PADDY_009`, `PADDY_013`, `PADDY_014`, `CHILLI_010`, `CHILLI_012`, `TOMATO_006` (+15 more) |
| `MoAFW_Soil_Testing_pH_and_Land_Preparation.pdf` | 21 | 1, 2 | `PADDY_010`, `COTTON_004`, `MAIZE_004`, `WHEAT_002`, `WHEAT_012`, `SOYBEAN_006` (+15 more) |
| `PJTSAU_Telangana_Crop_Advisory_and_Rythu_Bharosa.pdf` | 21 | 1, 2 | `COTTON_001`, `COTTON_004`, `CHILLI_001`, `REDGRAM_001`, `REDGRAM_005`, `REDGRAM_011` (+15 more) |
| `MoAFW_Central_Farmer_Schemes_PMKISAN_PMFBY_KCC.pdf` | 20 | 1, 2 | `SOIL_002`, `IRRIG_015`, `SCHEME_001`, `SCHEME_002`, `SCHEME_003`, `SCHEME_004` (+14 more) |
| `Irrigation_Scheduling.pdf` | 19 | 11, 15, 7 | `PADDY_010`, `PADDY_015`, `COTTON_007`, `COTTON_014`, `COTTON_015`, `CHILLI_003` (+13 more) |
| `ICAR_Paddy_Rice_Cultivation_Manual.pdf` | 18 | 1, 2 | `PADDY_001`, `PADDY_002`, `PADDY_003`, `PADDY_005`, `PADDY_006`, `PADDY_007` (+12 more) |
| `ICAR_NPK_Urea_DAP_MOP_Nutrient_Schedule.pdf` | 18 | 1, 2 | `PADDY_008`, `COTTON_006`, `CHILLI_005`, `MAIZE_006`, `GROUNDNUT_006`, `WHEAT_005` (+12 more) |
| `ICAR_Wheat_Complete_Production_Guide.pdf` | 18 | 1, 2 | `WHEAT_001`, `WHEAT_002`, `WHEAT_003`, `WHEAT_004`, `WHEAT_005`, `WHEAT_006` (+12 more) |
| `ICAR_Micronutrients_and_Deficiency_Diagnosis.pdf` | 17 | 1, 2 | `COTTON_013`, `CHILLI_013`, `TOMATO_011`, `TOMATO_013`, `MAIZE_012`, `GROUNDNUT_011` (+11 more) |
| `CRIDA_Climate_Smart_Rainfall_HeatStress_Management.pdf` | 17 | 1, 2 | `IRRIG_005`, `IRRIG_006`, `IRRIG_007`, `IRRIG_008`, `POSTHARV_010`, `MODERN_002` (+11 more) |
| `Maize_Crop_Production_Guide.pdf` | 16 | 12, 18 | `MAIZE_001`, `MAIZE_002`, `MAIZE_003`, `MAIZE_005`, `MAIZE_006`, `MAIZE_007` (+10 more) |
| `Groundnut_Package_of_Practices.pdf` | 15 | 16, 9 | `GROUNDNUT_001`, `GROUNDNUT_002`, `GROUNDNUT_003`, `GROUNDNUT_004`, `GROUNDNUT_005`, `GROUNDNUT_006` (+9 more) |
| `Rice_Cultivation_Manual.pdf` | 14 | 12, 15, 19 | `PADDY_002`, `PADDY_007`, `PADDY_008`, `PADDY_009`, `PADDY_011`, `PADDY_012` (+8 more) |
| `Weed_Management_Guide.pdf` | 14 | 11 | `PADDY_011`, `CHILLI_014`, `WHEAT_010`, `SUGARCANE_010`, `WEED_002`, `WEED_005` (+8 more) |
| `Chilli_Crop_Management.pdf` | 14 | 14, 26, 31 | `CHILLI_002`, `CHILLI_006`, `CHILLI_007`, `CHILLI_008`, `CHILLI_009`, `CHILLI_010` (+8 more) |
| `Sugarcane_Cultivation_Standard.pdf` | 14 | 12, 28 | `SUGARCANE_001`, `SUGARCANE_002`, `SUGARCANE_003`, `SUGARCANE_004`, `SUGARCANE_005`, `SUGARCANE_006` (+8 more) |
| `ICAR_Cotton_Production_Technology.pdf` | 13 | 1, 2 | `COTTON_001`, `COTTON_002`, `COTTON_005`, `COTTON_006`, `COTTON_007`, `COTTON_009` (+7 more) |
| `NCIPM_Cereal_And_Maize_IPM_Manual.pdf` | 12 | 1, 2 | `PADDY_012`, `PADDY_013`, `MAIZE_001`, `MAIZE_008`, `MAIZE_009`, `MAIZE_010` (+6 more) |
| `Cotton_Production_Technology.pdf` | 11 | 21, 8 | `COTTON_001`, `COTTON_002`, `COTTON_003`, `COTTON_004`, `COTTON_005`, `COTTON_006` (+5 more) |
| `Horticulture_Mango_Orchard_Care.pdf` | 11 | 15 | `MANGO_001`, `MANGO_002`, `MANGO_003`, `MANGO_004`, `MANGO_005`, `MANGO_006` (+5 more) |
| `Pest_Management.pdf` | 10 | 14, 5 | `TOMATO_006`, `TOMATO_007`, `TOMATO_013`, `PEST_001`, `PEST_002`, `PEST_003` (+4 more) |
| `Soybean_Production_Guide.pdf` | 9 | 15, 7 | `SOYBEAN_001`, `SOYBEAN_003`, `SOYBEAN_004`, `SOYBEAN_007`, `SOYBEAN_008`, `SOYBEAN_009` (+3 more) |
| `Redgram_Pigeonpea_Manual.pdf` | 8 | 18, 6 | `TOMATO_009`, `REDGRAM_001`, `REDGRAM_003`, `REDGRAM_004`, `REDGRAM_006`, `REDGRAM_008` (+2 more) |
| `Post_Harvest_Storage_Management.pdf` | 8 | 8 | `MAIZE_015`, `GROUNDNUT_015`, `WHEAT_015`, `POSTHARV_001`, `POSTHARV_002`, `POSTHARV_003` (+2 more) |
| `Wheat_Cultivation_Practices.pdf` | 8 | 10, 22 | `WHEAT_001`, `WHEAT_002`, `WHEAT_005`, `WHEAT_006`, `WHEAT_007`, `WHEAT_008` (+2 more) |
| `Government_Schemes.pdf` | 6 | 2, 4 | `SCHEME_001`, `SCHEME_002`, `SCHEME_003`, `SCHEME_004`, `SCHEME_009`, `POSTHARV_015` |
| `Precision_Farming_IoT_Sensors.pdf` | 5 | 4 | `IRRIG_009`, `MODERN_003`, `MODERN_004`, `MODERN_005`, `MODERN_010` |
| `Organic_Farming_Biofertilizers.pdf` | 3 | 5 | `ORGANIC_004`, `ORGANIC_005`, `ORGANIC_014` |

## Unresolved / Needs-Review Q&A Check
- `COTTON_004` (Cotton): What is the best sowing window for Kharif cotton? — best match `PJTSAU_Telangana_Crop_Advisory_and_Rythu_Bharosa.pdf` p.1
- `FERT_011` (General): How does a Leaf Colour Chart (LCC) prevent unnecessary Urea top-dressing? — best match `ICAR_Precision_Farming_Drones_IoT_Protected.pdf` p.2
- `PEST_001` (General): How can farmers correctly identify whether crop damage is from chewing or sucking pests? — best match `Pest_Management.pdf` p.5
- `PEST_010` (General): What essential safety measures are required before, during, and after spraying pesticides? — best match `NCIPM_Cotton_Chilli_Oilseed_Sucking_Pests.pdf` p.1
- `ORGANIC_013` (General): How do Azolla and Blue-Green Algae (BGA) supply natural Nitrogen in flooded rice? — best match `NCOF_Natural_Farming_Jeevamrutham_Vermicompost.pdf` p.1
- `POSTHARV_012` (General): How does a Zero-Energy Cool Chamber (ZECC) keep fresh produce cool without electricity? — best match `ICAR_CIPHET_PostHarvest_ColdStorage_Packaging.pdf` p.2
- `MODERN_011` (General): How do Solar Tunnel Dryers improve spice and grain drying hygiene? — best match `ICAR_Precision_Farming_Drones_IoT_Protected.pdf` p.2
- `MODERN_012` (General): How do Happy Seeder, Super Seeder, and Zero-Till drills help stop stubble burning? — best match `ICAR_Precision_Farming_Drones_IoT_Protected.pdf` p.1
- `MODERN_013` (General): How do Pro-Tray plug nurseries and vegetable grafting boost vegetable survival? — best match `ICAR_Chilli_Tomato_Vegetable_Guide.pdf` p.1
- `WEED_005` (General): How can stubborn perennial weeds like Cyperus rotundus (Nutgrass) and Bermuda grass be controlled? — best match `Weed_Management_Guide.pdf` p.11
- `WEED_006` (General): How do farmers manage parasitic weeds like Striga, Orobanche, and Dodder (Cuscuta)? — best match `Weed_Management_Guide.pdf` p.11
- `WEED_007` (General): Why is Parthenium (Congress grass) dangerous on farm bunds and how is it suppressed? — best match `Weed_Management_Guide.pdf` p.11
- `WEED_013` (General): How should farm irrigation channels and farm ponds be kept free of aquatic weeds? — best match `Weed_Management_Guide.pdf` p.11
- `WEED_014` (General): What strict safety and legal rules apply to non-selective herbicides on fallow land/bunds? — best match `Weed_Management_Guide.pdf` p.11