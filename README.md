# 🏢 Asset Valuation AI Platform

An AI-powered platform for evaluating physical assets and estimating their insurance and market value using document intelligence, market comparables, and configurable valuation rules.

The project combines **document ingestion**, **AI extraction**, **market analysis**, and **valuation** into a single modular pipeline.

---

# 📌 Project Overview

Physical asset valuation is essential for:

- Insurance companies
- Banks
- Financial institutions
- Real estate experts
- Industrial valuation firms

This platform automates the valuation process by combining multiple data sources such as:

- Excel asset inventories
- PDF technical reports
- Real estate transaction data (DVF)
- AI-based information extraction

The objective is to estimate:

- Replacement Cost
- Fair Value
- Insurance Value
- Market Value

while preparing the foundation for generating valuation reports compliant with **International Valuation Standards (IVS)**.

---

# 🏗️ Architecture

```
                   +----------------------+
                   | Excel Inventories    |
                   +----------+-----------+
                              |
                              |
                   +----------v-----------+
                   | PDF Reports          |
                   +----------+-----------+
                              |
                              |
                   +----------v-----------+
                   | AI Extraction Layer  |
                   +----------+-----------+
                              |
                   +----------v-----------+
                   | Asset Merger         |
                   +----------+-----------+
                              |
                +-------------+--------------+
                |                            |
                |                            |
     +----------v----------+      +----------v----------+
     | DVF Market Engine   |      | Depreciation Model  |
     +----------+----------+      +----------+----------+
                |                            |
                +-------------+--------------+
                              |
                    +---------v----------+
                    | Valuation Engine   |
                    +---------+----------+
                              |
                    +---------v----------+
                    | Report Generator   |
                    +--------------------+
```

---

# 🚀 Features

## Document Ingestion

- Excel inventory reader
- PDF reader
- Modular ingestion pipeline

---

## AI Extraction

Extracts information from technical documents using LLMs.

Current support:

- Asset names
- Asset type
- Location
- Estimated age

Designed to work with:

- Ollama
- Llama 3
- Future Claude integration

---

## Asset Merging

Combines information extracted from multiple sources into a unified asset representation.

Features:

- Duplicate detection
- Name normalization
- Source tracking
- Missing value completion

---

## DVF Market Analysis

Uses the French **Demandes de Valeurs Foncières (DVF)** database to estimate market prices.

Current capabilities:

- Data cleaning
- Transaction reconstruction
- Price per square meter calculation
- Comparable property search
- Surface filtering
- Outlier removal
- Market segmentation

---

## Valuation Engine

Computes:

- Depreciation
- Fair Value
- Insurance Value

Current depreciation model:

- Linear depreciation
- Configurable through `Config`

---

# 📂 Project Structure

```
app/
│
├── ai/
│   ├── extractor.py
│   ├── merger.py
│   └── ollama_extractor.py
│
├── core/
│   ├── config.py
│   └── pipeline.py
│
├── ingestion/
│   ├── excel_reader.py
│   └── pdf_reader.py
│
├── market/
│   ├── dvf_loader.py
│   ├── dvf_engine.py
│   ├── dvf_engine_v2.py
│   ├── dvf_engine_v3.py
│   ├── market_segmentation.py
│   ├── machinery_prices.py
│   └── osm_loader.py
│
├── models/
│   └── asset.py
│
├── report/
│   └── generator.py
│
├── utils/
│   └── logger.py
│
└── main.py

tests/
```

---

# ⚙️ Technologies

## Backend

- Python 3
- Pandas
- NumPy

---

## AI

- Ollama
- Llama 3

---

## Data Processing

- OpenPyXL
- PDFPlumber
- PyPDF

---

## Future Integrations

- FastAPI
- OpenStreetMap
- BIM / IFC
- Claude API

---

# 📊 Current Pipeline

```
Load Documents
        │
        ▼
Extract Assets
        │
        ▼
Merge Information
        │
        ▼
Load DVF Database
        │
        ▼
Find Comparable Properties
        │
        ▼
Estimate Market Value
        │
        ▼
Compute Depreciation
        │
        ▼
Compute Fair Value
        │
        ▼
Compute Insurance Value
        │
        ▼
Generate Valuation Report
```

---

# 🧪 Tests

Current test suite includes:

- Asset model
- Asset merger
- Configuration
- DVF Loader
- DVF Engine
- DVF Engine V2
- DVF Engine V3
- Valuation Engine

Run all tests:

```bash
pytest
```

Or execute individual tests:

```bash
python tests/test_asset_model.py
python tests/test_merger_asset.py
python tests/test_dvf_engine.py
python tests/test_dvf_engine_v2.py
python tests/test_dvf_engine_v3.py
python tests/test_valuation.py
```

---

# 📈 Current Progress

### ✅ Completed

- Excel ingestion
- PDF ingestion
- AI asset extraction
- Asset merging
- Configurable pipeline
- Asset model
- DVF data cleaning
- Transaction reconstruction
- Comparable search engine
- Market value estimation
- Market segmentation
- Depreciation model
- Fair value calculation
- Insurance value calculation
- Modular project architecture
- Unit testing

---

### 🚧 In Progress

- OSM integration
- Machinery market pricing
- IVS report generation
- FastAPI REST API
- AI report generation
- Multi-agent orchestration

---

### 🔮 Planned Features

- Geospatial valuation
- Construction cost estimation
- BIM / IFC support
- Image-based asset recognition
- Time-series market analysis
- Risk scoring
- Interactive dashboard

---

# 📚 Data Sources

- French DVF (Demandes de Valeurs Foncières)
- Excel asset inventories
- Technical PDF reports
- Future OpenStreetMap integration
- Future industrial equipment marketplaces

---

# 🎯 Project Goal

Build an intelligent platform capable of automatically estimating the value of physical assets by combining:

- Artificial Intelligence
- Market Comparables
- Document Intelligence
- Insurance Valuation
- Financial Valuation
- Real Estate Analytics

The long-term objective is to provide a decision-support system for insurers, banks, valuation experts, and industrial organizations.

---

# 📄 License

This project is intended for educational, research, and prototype development purposes.
