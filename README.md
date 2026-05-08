# Freshwater Ecology Laboratory System

---

## ** Overview**

The **Freshwater Ecology Laboratory System** is a **Python-based automation tool** designed to support **field sampling, laboratory analysis, and environmental impact assessments** for freshwater ecosystems. Developed for the **Department of Environmental Toxicology and Pollution Management**, this system streamlines the **collection, analysis, and management** of **water, sediment, and plankton samples** from the **Ogun River, Nigeria**. It enables researchers to assess the **impact of environmental perturbations** (e.g., road salt, heatwaves, pollution) on **zooplankton diversity, abundance, and ecosystem function**, while maintaining **accurate records** for long-term monitoring initiatives.

---

## ** Features**

---

### **Field Sampling**

- **Multi-Station Sampling**: Conduct **field sampling at five stations** along the **lower stretch of the Ogun River** to assess environmental impacts.
- **Sample Types**: Collect **water, sediment, and plankton samples** using standardized limnological techniques.
- **Event Management**: Record **sampling events** with **dates, teams, stations visited, and environmental notes** (e.g., weather conditions).

---

### **Physiochemical Measurements**

- **Water Quality Parameters**: Measure **pH, dissolved oxygen, conductivity, temperature (water and air), and turbulence** using a **HORIBA water quality meter**.
- **Normal Ranges**: Compare measurements against **predefined normal ranges** for freshwater ecosystems.
- **Data Integration**: Automatically update **sample records** with physiochemical measurements.

---

### **Organism Identification and Enumeration**

- **Taxonomic Database**: Predefined database of **common freshwater organisms**, including:
  - **Zooplankton**: *Daphnia pulex*, *Cyclops*, *Brachionus* (rotifers).
  - **Macro-benthic Invertebrates**: Bloodworms (*Chironomus*), caddisfly larvae (*Hydropsyche*).
  - **Phytoplankton**: Green algae (*Chlorella*).
- **Microscopy Support**: Assist in **sorting, identifying, and counting** organisms under an **Olympus compound microscope**.
- **Biodiversity Assessment**: Calculate **Shannon Diversity Index (H')**, **Simpson Diversity Index (D)**, and **Pielou's Evenness (J)** to assess community structure.

---

### **Laboratory Safety and Protocols**

- **Safety Standards**: Adhere to **laboratory safety standards** and **field protocols** throughout the research process.
- **Compliance Tracking**: Monitor **compliance status** of protocols to ensure safe and ethical research practices.

---

### **Data Management and Long-Term Monitoring**

- **Accurate Record-Keeping**: Maintain **detailed records** of **sample data, observations, and analyzed results** for long-term monitoring.
- **Long-Term Database**: Store **historical data** for tracking **trends in water quality, organism abundance, and environmental conditions** over time.

---

### **Environmental Impact Assessment (EIA)**

- **Project Management**: Create and manage **EIA projects**, such as the **Link Bridge Construction** from the University of Lagos to the Third Mainland Bridge.
- **Sample Integration**: Link **water, sediment, and plankton samples** to EIA projects for comprehensive analysis.
- **Findings Documentation**: Record **key findings** (e.g., elevated chloride levels, reduced biodiversity) to support impact assessments.

---

### **Socio-Environmental Data Collection**

- **Questionnaire Administration**: Design and administer **socio-environmental questionnaires** to gather data from **residents and students**.
- **Response Analysis**: Collect and analyze responses related to **water resource usage and ecological concerns**.
- **Statistics**: Generate **summary statistics** (mean, median, min, max) for numeric responses to identify trends and community perceptions.

---

### **Audit Logging**

- **Activity Tracking**: Automatically log all actions (e.g., sampling events, organism identification, chemical analysis) for **traceability and compliance**.
- **Comprehensive Logs**: Retrieve logs for **auditing, reporting, and debugging**.

---

### **Reporting**

- **Field Sampling Reports**: Generate **detailed reports** for each sampling event, including **stations, samples, measurements, and notes**.
- **Biodiversity Reports**: Summarize **organism abundance, diversity indices, and taxa counts** for each station.
- **EIA Reports**: Document **samples, findings, and assessments** for environmental impact projects.
- **Questionnaire Reports**: Summarize **responses, respondent types, and statistics** for socio-environmental surveys.

---

## ** Installation**

### **Prerequisites**

- **Python 3.8+**
- **Dependencies**: None (uses Python’s built-in libraries)

### **Setup**

1. **Clone the repository**:
  ```bash
   git clone https://github.com/Bukkysash/freshwater-ecology
   cd freshwater-ecology.py
  ```
2. **Run the system**:
  ```bash
   python freshwater_ecology_lab.py
  ```

---

## ** Usage**

---

### **1. Initialize the System**

```python
lab = FreshwaterEcologyLab()
```

---

### **2. Field Sampling Events**

```python
# Record a field sampling event
event_id = lab.record_field_sampling_event(
    "2023-08-15",
    ["Alice", "Bob"],
    ["ST1", "ST2", "ST3"],
    "Clear weather, calm waters"
)
```

---

### **3. Sample Collection**

```python
# Collect water samples
water_sample_1 = lab.collect_water_sample(
    event_id,
    "ST1",
    ["pH", "dissolved_oxygen", "conductivity", "temperature"]
)

water_sample_2 = lab.collect_water_sample(
    event_id,
    "ST2",
    ["pH", "dissolved_oxygen"]
)

# Collect sediment samples
sediment_sample = lab.collect_sediment_sample(
    event_id,
    "ST1",
    0.5,
    "Fine-grained, dark color"
)

# Collect plankton samples
plankton_sample_1 = lab.collect_plankton_sample(
    event_id,
    "ST1",
    "Zooplankton"
)

plankton_sample_2 = lab.collect_plankton_sample(
    event_id,
    "ST2",
    "Zooplankton"
)
```

---

### **4. Physiochemical Measurements**

```python
# Measure physiochemical parameters at Station 1
lab.measure_physiochemical_parameters(
    event_id,
    "ST1",
    {
        "pH": 7.2,
        "dissolved_oxygen": 6.8,
        "conductivity": 450,
        "temperature": 28.5,
        "air_temperature": 32.0
    }
)

# Measure physiochemical parameters at Station 2
lab.measure_physiochemical_parameters(
    event_id,
    "ST2",
    {
        "pH": 6.9,
        "dissolved_oxygen": 5.2
    }
)
```

---

### **5. Organism Identification and Enumeration**

```python
# Identify and enumerate organisms in plankton samples
lab.identify_and_enumerate_organisms(
    plankton_sample_1,
    ["ZP1", "ZP2", "ZP3"],  # Organism IDs for Daphnia, Cyclops, Rotifer
    [120, 80, 200]          # Counts for each organism
)

lab.identify_and_enumerate_organisms(
    plankton_sample_2,
    ["ZP1", "ZP3"],
    [90, 150]
)
```

---

### **6. Biodiversity Assessment**

```python
# Calculate biodiversity indices for samples
biodiversity_1 = lab.calculate_biodiversity(plankton_sample_1)
biodiversity_2 = lab.calculate_biodiversity(plankton_sample_2)
```

---

### **7. Long-Term Monitoring**

```python
# Add a long-term monitoring record for Station 1
lab.add_long_term_record(
    "ST1",
    "2023-08-15",
    {
        "pH": 7.2,
        "dissolved_oxygen": 6.8,
        "zooplankton_abundance": 400
    }
)
```

---

### **8. Environmental Impact Assessment (EIA)**

```python
# Create an EIA for the Link Bridge Construction project
eia_id = lab.create_env_impact_assessment(
    "Link Bridge Construction",
    ["ST1", "ST2", "ST3"]
)

# Add samples to the EIA
lab.add_sample_to_assessment(eia_id, water_sample_1)
lab.add_sample_to_assessment(eia_id, plankton_sample_1)

# Add findings to the EIA
lab.add_finding(eia_id, "Elevated chloride levels detected near ST1")
lab.add_finding(eia_id, "Reduced zooplankton diversity at ST2")
```

---

### **9. Socio-Environmental Questionnaires**

```python
# Create a questionnaire
questionnaire_id = lab.create_questionnaire(
    "Water Resource Usage Survey",
    [
        "How often do you use water from the Ogun River?",
        "What are your primary concerns about the river's ecological health?",
        "Have you noticed any changes in water quality in the past year?"
    ]
)

# Record responses from a resident
lab.record_response(
    questionnaire_id,
    "RES1",
    "Resident",
    {
        "How often do you use water from the Ogun River?": "Daily",
        "What are your primary concerns about the river's ecological health?": "Pollution from industrial discharge",
        "Have you noticed any changes in water quality in the past year?": "Yes, more algae"
    }
)

# Record responses from a student
lab.record_response(
    questionnaire_id,
    "STU1",
    "Student",
    {
        "How often do you use water from the Ogun River?": "Weekly",
        "What are your primary concerns about the river's ecological health?": "Loss of biodiversity",
        "Have you noticed any changes in water quality in the past year?": "No"
    }
)
```

---

### **10. Generate Reports**

```python
# Generate a field sampling report
sampling_report = lab.generate_field_sampling_report(event_id)

# Generate a biodiversity report for Station 1
biodiversity_report = lab.generate_biodiversity_report("ST1")

# Generate an EIA report
eia_report = lab.generate_env_impact_report(eia_id)

# Generate a questionnaire report
questionnaire_report = lab.generate_questionnaire_report(questionnaire_id)
```

---

## ** Repository Structure**

```
.
├── freshwater-ecology.py  # Main system code
├── README.md                  # Project documentation
└── requirements.txt           # Dependencies (if any)
```

---

## ** Technical Details**

---

### **Architecture**

- **Class-Based Design**: The `FreshwaterEcologyLab` class encapsulates all functionalities.
- **Data Storage**: Uses **dictionaries and lists** for in-memory storage (suitable for small-to-medium datasets).
- **Unique Identifiers**: Sequential IDs ensure **unique tracking** of sampling events, samples, and assessments.
- **Audit Logging**: Tracks all actions for **compliance, traceability, and debugging**.

---

### **Extensibility**

Future enhancements could include:

- **Database Integration**: Use `sqlite3` or `PostgreSQL` for persistent storage of **sampling data, biodiversity records, and EIA findings**.
- **Data Visualization**: Integrate `matplotlib`, `seaborn`, or `plotly` for generating **plots of water quality trends, biodiversity indices, and organism abundance**.
- **GIS Integration**: Connect with **QGIS or ArcGIS** for **spatial analysis and mapping** of sampling stations.
- **Statistical Analysis**: Add support for **advanced statistical tests** (e.g., ANOVA, PCA) using `scipy` or `pandas`.
- **Web Interface**: Deploy with **Flask/Django** for a user-friendly dashboard to manage **field data, EIA projects, and questionnaires**.
- **Mobile App**: Extend to mobile for **field data collection** (e.g., using `Kivy` or `Flutter`).

---

## ** Example Output**

Running the example usage in `__main__` produces:

```
=== Field Sampling Event ===
Field Sampling Event recorded with ID: EVENT1

=== Sample Collection ===
Water Sample collected with ID: W1
Sediment Sample collected with ID: S1
Plankton Sample collected with ID: P1
Water Sample collected with ID: W2
Plankton Sample collected with ID: P2

=== Physiochemical Measurements ===
Physiochemical Measurements recorded with ID: M1
Physiochemical Measurements recorded with ID: M2

=== Organism Identification ===
Organisms identified and enumerated in Sample P1
Organisms identified and enumerated in Sample P2

=== Biodiversity Assessment ===
Biodiversity calculated for Sample P1 with ID: BD1
Biodiversity calculated for Sample P2 with ID: BD2

=== Long-Term Monitoring ===
Long-Term Monitoring Record added with ID: LTM1

=== Environmental Impact Assessment ===
Environmental Impact Assessment for 'Link Bridge Construction' created with ID: EIA1
Sample W1 added to Assessment EIA1
Sample P1 added to Assessment EIA1
Finding added to Assessment EIA1
Finding added to Assessment EIA1

=== Socio-Environmental Questionnaires ===
Questionnaire 'Water Resource Usage Survey' created with ID: Q1
Response recorded for Questionnaire Q1 from Resident RES1
Response recorded for Questionnaire Q1 from Student STU1

=== Field Sampling Report ===
event_id: EVENT1
date: 2023-08-15
team: ['Alice', 'Bob']
stations: [{'station_id': 'ST1', 'name': 'Ikorodu', ...}, ...]
notes: Clear weather, calm waters

=== Biodiversity Report for Station 1 ===
station_id: ST1
name: Ikorodu
location: (6.6333, 3.5167)
plankton_samples: [{'sample_id': 'P1', 'date': '2023-08-15', ...}]
sediment_samples: [{'sample_id': 'S1', 'date': '2023-08-15', ...}]
biodiversity_data: [{'sample_id': 'P1', 'diversity_indices': {'shannon_h': 1.0, ...}, ...}]

=== Environmental Impact Assessment Report ===
assessment_id: EIA1
project: Link Bridge Construction
stations: [{'station_id': 'ST1', 'name': 'Ikorodu'}, ...]
samples: [{'sample_id': 'W1', 'type': 'Water'}, ...]
findings: ['Elevated chloride levels detected near ST1', ...]

=== Questionnaire Report ===
questionnaire_id: Q1
title: Water Resource Usage Survey
questions: ['How often do you use water from the Ogun River?', ...]
response_count: 2
responses_by_type: {'Residents': 1, 'Students': 1}
summary_statistics: {'How often do you use water from the Ogun River?': {'mean': 1.5, ...}, ...}
```

---

## ** Contributing**

Contributions are welcome! To contribute:

1. **Fork the repository** and create a feature branch.
2. **Add improvements**:
  - Database integration (e.g., SQLite).
  - Data visualization tools (e.g., `matplotlib`, `seaborn`).
  - Advanced statistical analyses (e.g., using `scipy` or `pandas`).
3. **Submit a pull request** with a clear description of changes.

---

## ** License**

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

## ** Acknowledgments**

- Inspired by **freshwater ecology research** at the **Department of Environmental Toxicology and Pollution Management, University of Lagos**.
- Designed to support **field sampling, biodiversity assessment, and environmental impact studies** in the **Ogun River, Nigeria**.
- Built to streamline **long-term monitoring, data analysis, and socio-environmental surveys** for freshwater ecosystems.
