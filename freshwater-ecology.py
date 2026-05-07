import datetime
from typing import Dict, List, Optional, Tuple, Union
import uuid
import statistics
from dataclasses import dataclass

@dataclass
class SamplingStation:
    """Class to represent a sampling station with coordinates and description."""
    name: str
    latitude: float
    longitude: float
    description: str
    river_stretch: str  # e.g., "Lower Ogun River"

@dataclass
class PhysiochemicalParameter:
    """Class to represent physiochemical parameters measured in the field."""
    name: str
    unit: str
    air_or_water: str  # "Air" or "Water"
    normal_range: Tuple[float, float]
    measurement_method: str

@dataclass
class Organism:
    """Class to represent aquatic organisms with taxonomic information."""
    common_name: str
    scientific_name: str
    taxa_group: str  # e.g., "Zooplankton", "Macro-benthic", "Phytoplankton"
    identification_features: str

@dataclass
class QuestionnaireResponse:
    """Class to represent responses from socio-environmental questionnaires."""
    respondent_id: str
    respondent_type: str  # e.g., "Resident", "Student"
    responses: Dict[str, Union[str, int, float]]
    timestamp: str

class FreshwaterEcologyLab:
    def __init__(self):
        # Sampling Stations: {station_id: SamplingStation}
        self.sampling_stations: Dict[str, SamplingStation] = {}

        # Field Sampling Events: {event_id: {"date": str, "team": List[str], "stations": List[str], "notes": str}}
        self.field_sampling_events: Dict[str, Dict] = {}

        # Water Samples: {sample_id: {"event_id": str, "station_id": str, "date": str, "parameters": Dict[str, float]}}
        self.water_samples: Dict[str, Dict] = {}

        # Sediment Samples: {sample_id: {"event_id": str, "station_id": str, "date": str, "depth": float, "description": str}}
        self.sediment_samples: Dict[str, Dict] = {}

        # Plankton Samples: {sample_id: {"event_id": str, "station_id": str, "date": str, "type": str, "organisms": List[Dict]}}
        self.plankton_samples: Dict[str, Dict] = {}

        # Physiochemical Measurements: {measurement_id: {"event_id": str, "station_id": str, "date": str, "parameters": List[Dict]}}
        self.physiochemical_measurements: Dict[str, Dict] = {}

        # Organism Database: {organism_id: Organism}
        self.organism_database: Dict[str, Organism] = {}

        # Biodiversity Data: {biodiversity_id: {"sample_id": str, "date": str, "taxa_counts": Dict, "diversity_indices": Dict}}
        self.biodiversity_data: Dict[str, Dict] = {}

        # Safety and Field Protocols: {protocol_id: {"title": str, "description": str, "compliance_status": bool}}
        self.safety_protocols: Dict[str, Dict] = {}

        # Long-Term Monitoring Data: {record_id: {"station_id": str, "date": str, "data": Dict}}
        self.long_term_monitoring: Dict[str, Dict] = {}

        # Environmental Impact Assessment: {assessment_id: {"project": str, "stations": List[str], "samples": List[str], "findings": List[str]}}
        self.environmental_assessments: Dict[str, Dict] = {}

        # Questionnaires: {questionnaire_id: {"title": str, "questions": List[str], "responses": List[QuestionnaireResponse]}}
        self.questionnaires: Dict[str, Dict] = {}

        # Audit Logs: List[Dict]
        self.audit_logs: List[Dict] = {}

        # Predefined Sampling Stations (Ogun River)
        self.sampling_stations = {
            "ST1": SamplingStation("Ikorodu", 6.6333, 3.5167, "Near industrial discharge", "Lower Ogun River"),
            "ST2": SamplingStation("Ebute Meta", 6.4833, 3.3833, "Urban stretch", "Lower Ogun River"),
            "ST3": SamplingStation("Ijora", 6.4667, 3.3667, "Residential area", "Lower Ogun River"),
            "ST4": SamplingStation("Apapa", 6.4500, 3.3500, "Port area", "Lower Ogun River"),
            "ST5": SamplingStation("Tarkwa Bay", 6.4333, 3.3333, "Near coastline", "Lower Ogun River")
        }

        # Predefined Physiochemical Parameters
        self.physiochemical_parameters = {
            "pH": PhysiochemicalParameter("pH", "", "Water", (6.5, 8.5), "HORIBA Water Quality Meter"),
            "dissolved_oxygen": PhysiochemicalParameter("Dissolved Oxygen", "mg/L", "Water", (5, 15), "HORIBA Water Quality Meter"),
            "conductivity": PhysiochemicalParameter("Conductivity", "µS/cm", "Water", (0, 1000), "HORIBA Water Quality Meter"),
            "temperature": PhysiochemicalParameter("Temperature", "°C", "Water", (15, 35), "HORIBA Water Quality Meter"),
            "air_temperature": PhysiochemicalParameter("Air Temperature", "°C", "Air", (20, 40), "HORIBA Water Quality Meter"),
            "turbulence": PhysiochemicalParameter("Turbulence", "m/s", "Water", (0, 2), "HORIBA Water Quality Meter")
        }

        # Predefined Organisms
        self.organism_database = {
            "ZP1": Organism("Water Flea", "Daphnia pulex", "Zooplankton", "Transparent body, large antennae"),
            "ZP2": Organism("Cyclops", "Cyclops sp.", "Zooplankton", "Small, one-eyed copepods"),
            "ZP3": Organism("Rotifer", "Brachionus sp.", "Zooplankton", "Wheel-like ciliated organisms"),
            "MB1": Organism("Bloodworm", "Chironomus sp.", "Macro-benthic", "Red larvae, segmented body"),
            "MB2": Organism("Caddisfly Larva", "Hydropsyche sp.", "Macro-benthic", "Case-building larvae, silken tubes"),
            "PH1": Organism("Green Algae", "Chlorella sp.", "Phytoplankton", "Microscopic, green pigment")
        }

        # Predefined Safety Protocols
        self.safety_protocols = {
            "LAB1": {"title": "Laboratory Safety", "description": "Use of PPE, chemical handling, and equipment safety.", "compliance_status": True},
            "FIELD1": {"title": "Field Sampling Safety", "description": "Boat safety, water sampling protocols, and emergency procedures.", "compliance_status": True}
        }

        # Next IDs
        self.next_event_id = 1
        self.next_sample_id = 1
        self.next_measurement_id = 1
        self.next_biodiversity_id = 1
        self.next_record_id = 1
        self.next_assessment_id = 1
        self.next_questionnaire_id = 1

    # --- Sampling Station Management ---
    def add_sampling_station(self, name: str, latitude: float, longitude: float, description: str, river_stretch: str) -> str:
        """Add a new sampling station."""
        station_id = f"ST{self.next_event_id}"
        self.next_event_id += 1
        self.sampling_stations[station_id] = SamplingStation(name, latitude, longitude, description, river_stretch)
        self._log_activity("station_added", {"station_id": station_id, "name": name, "location": (latitude, longitude)})
        return f"Sampling Station '{name}' added with ID: {station_id}"

    def get_sampling_station(self, station_id: str) -> Optional[SamplingStation]:
        """Retrieve a sampling station by ID."""
        return self.sampling_stations.get(station_id)

    # --- Field Sampling Events ---
    def record_field_sampling_event(self, date: str, team: List[str], stations: List[str], notes: str = "") -> str:
        """Record a field sampling event."""
        event_id = f"EVENT{self.next_event_id}"
        self.next_event_id += 1
        self.field_sampling_events[event_id] = {
            "date": date,
            "team": team,
            "stations": stations,
            "notes": notes
        }
        self._log_activity("sampling_event_recorded", {
            "event_id": event_id,
            "date": date,
            "stations": stations
        })
        return f"Field Sampling Event recorded with ID: {event_id}"

    # --- Sample Collection ---
    def collect_water_sample(self, event_id: str, station_id: str, parameters: List[str]) -> str:
        """Collect a water sample from a station."""
        if event_id in self.field_sampling_events and station_id in self.sampling_stations:
            sample_id = f"W{self.next_sample_id}"
            self.next_sample_id += 1
            self.water_samples[sample_id] = {
                "event_id": event_id,
                "station_id": station_id,
                "date": self.field_sampling_events[event_id]["date"],
                "parameters": {param: None for param in parameters}
            }
            self._log_activity("water_sample_collected", {
                "sample_id": sample_id,
                "event_id": event_id,
                "station_id": station_id,
                "parameters": parameters
            })
            return f"Water Sample collected with ID: {sample_id}"
        return f"Event ID {event_id} or Station ID {station_id} not found."

    def collect_sediment_sample(self, event_id: str, station_id: str, depth: float, description: str) -> str:
        """Collect a sediment sample from a station."""
        if event_id in self.field_sampling_events and station_id in self.sampling_stations:
            sample_id = f"S{self.next_sample_id}"
            self.next_sample_id += 1
            self.sediment_samples[sample_id] = {
                "event_id": event_id,
                "station_id": station_id,
                "date": self.field_sampling_events[event_id]["date"],
                "depth": depth,
                "description": description
            }
            self._log_activity("sediment_sample_collected", {
                "sample_id": sample_id,
                "event_id": event_id,
                "station_id": station_id
            })
            return f"Sediment Sample collected with ID: {sample_id}"
        return f"Event ID {event_id} or Station ID {station_id} not found."

    def collect_plankton_sample(self, event_id: str, station_id: str, sample_type: str) -> str:
        """Collect a plankton sample from a station."""
        if event_id in self.field_sampling_events and station_id in self.sampling_stations:
            sample_id = f"P{self.next_sample_id}"
            self.next_sample_id += 1
            self.plankton_samples[sample_id] = {
                "event_id": event_id,
                "station_id": station_id,
                "date": self.field_sampling_events[event_id]["date"],
                "type": sample_type,  # e.g., "Zooplankton", "Phytoplankton"
                "organisms": []
            }
            self._log_activity("plankton_sample_collected", {
                "sample_id": sample_id,
                "event_id": event_id,
                "station_id": station_id,
                "type": sample_type
            })
            return f"Plankton Sample collected with ID: {sample_id}"
        return f"Event ID {event_id} or Station ID {station_id} not found."

    # --- Physiochemical Measurements ---
    def measure_physiochemical_parameters(self, event_id: str, station_id: str, parameters: Dict[str, float]) -> str:
        """Measure physiochemical parameters at a station."""
        if event_id in self.field_sampling_events and station_id in self.sampling_stations:
            measurement_id = f"M{self.next_measurement_id}"
            self.next_measurement_id += 1
            parameter_details = []
            for param, value in parameters.items():
                if param in self.physiochemical_parameters:
                    param_obj = self.physiochemical_parameters[param]
                    parameter_details.append({
                        "name": param,
                        "value": value,
                        "unit": param_obj.unit,
                        "air_or_water": param_obj.air_or_water,
                        "normal_range": param_obj.normal_range,
                        "method": param_obj.measurement_method
                    })
                    # Update water sample parameters if applicable
                    for sample in self.water_samples.values():
                        if sample["event_id"] == event_id and sample["station_id"] == station_id and param in sample["parameters"]:
                            sample["parameters"][param] = value

            self.physiochemical_measurements[measurement_id] = {
                "event_id": event_id,
                "station_id": station_id,
                "date": self.field_sampling_events[event_id]["date"],
                "parameters": parameter_details
            }
            self._log_activity("physiochemical_measurements_recorded", {
                "measurement_id": measurement_id,
                "event_id": event_id,
                "station_id": station_id,
                "parameters": parameters
            })
            return f"Physiochemical Measurements recorded with ID: {measurement_id}"
        return f"Event ID {event_id} or Station ID {station_id} not found."

    # --- Organism Identification and Enumeration ---
    def identify_and_enumerate_organisms(self, sample_id: str, organism_ids: List[str], counts: List[int]) -> str:
        """Identify and enumerate organisms in a plankton or benthic sample."""
        if sample_id in self.plankton_samples or sample_id in self.sediment_samples:
            organisms = []
            for org_id, count in zip(organism_ids, counts):
                if org_id in self.organism_database:
                    org = self.organism_database[org_id]
                    organisms.append({
                        "organism_id": org_id,
                        "common_name": org.common_name,
                        "scientific_name": org.scientific_name,
                        "taxa_group": org.taxa_group,
                        "count": count,
                        "identification_features": org.identification_features
                    })

            if sample_id in self.plankton_samples:
                self.plankton_samples[sample_id]["organisms"] = organisms
            elif sample_id in self.sediment_samples:
                if "organisms" not in self.sediment_samples[sample_id]:
                    self.sediment_samples[sample_id]["organisms"] = []
                self.sediment_samples[sample_id]["organisms"].extend(organisms)

            self._log_activity("organisms_identified", {
                "sample_id": sample_id,
                "organisms": organism_ids,
                "counts": counts
            })
            return f"Organisms identified and enumerated in Sample {sample_id}"
        return f"Sample ID {sample_id} not found."

    # --- Biodiversity Assessment ---
    def calculate_biodiversity(self, sample_id: str) -> str:
        """Calculate biodiversity indices for a sample."""
        if sample_id in self.plankton_samples or sample_id in self.sediment_samples:
            biodiversity_id = f"BD{self.next_biodiversity_id}"
            self.next_biodiversity_id += 1

            organisms = []
            if sample_id in self.plankton_samples:
                organisms = self.plankton_samples[sample_id]["organisms"]
            elif sample_id in self.sediment_samples:
                organisms = self.sediment_samples[sample_id].get("organisms", [])

            if not organisms:
                return f"No organisms found in Sample {sample_id}"

            # Calculate taxa counts
            taxa_counts = {}
            for org in organisms:
                taxa = org["taxa_group"]
                if taxa not in taxa_counts:
                    taxa_counts[taxa] = 0
                taxa_counts[taxa] += org["count"]

            # Calculate diversity indices (simplified)
            total_organisms = sum(taxa_counts.values())
            num_taxa = len(taxa_counts)

            # Shannon Diversity Index (H')
            shannon_h = 0.0
            for count in taxa_counts.values():
                if count > 0:
                    p = count / total_organisms
                    shannon_h -= p * (p * (p > 0))  # Avoid log(0)

            # Simpson Diversity Index (D)
            simpson_d = 1.0 - sum((count / total_organisms) ** 2 for count in taxa_counts.values())

            # Evenness (Pielou's J)
            if num_taxa > 1:
                pielou_j = shannon_h / (num_taxa * (num_taxa > 1))
            else:
                pielou_j = 0.0

            self.biodiversity_data[biodiversity_id] = {
                "sample_id": sample_id,
                "date": self.plankton_samples[sample_id]["date"] if sample_id in self.plankton_samples else self.sediment_samples[sample_id]["date"],
                "taxa_counts": taxa_counts,
                "diversity_indices": {
                    "shannon_h": shannon_h,
                    "simpson_d": simpson_d,
                    "pielou_j": pielou_j,
                    "total_organisms": total_organisms,
                    "num_taxa": num_taxa
                }
            }
            self._log_activity("biodiversity_calculated", {
                "biodiversity_id": biodiversity_id,
                "sample_id": sample_id,
                "indices": {"shannon_h": shannon_h, "simpson_d": simpson_d, "pielou_j": pielou_j}
            })
            return f"Biodiversity calculated for Sample {sample_id} with ID: {biodiversity_id}"
        return f"Sample ID {sample_id} not found."

    # --- Safety and Field Protocols ---
    def add_safety_protocol(self, title: str, description: str) -> str:
        """Add a new safety or field protocol."""
        protocol_id = f"PROT{self.next_record_id}"
        self.next_record_id += 1
        self.safety_protocols[protocol_id] = {
            "title": title,
            "description": description,
            "compliance_status": True
        }
        self._log_activity("safety_protocol_added", {"protocol_id": protocol_id, "title": title})
        return f"Safety Protocol '{title}' added with ID: {protocol_id}"

    def update_compliance_status(self, protocol_id: str, status: bool) -> str:
        """Update the compliance status of a protocol."""
        if protocol_id in self.safety_protocols:
            self.safety_protocols[protocol_id]["compliance_status"] = status
            self._log_activity("compliance_updated", {"protocol_id": protocol_id, "status": status})
            return f"Compliance status for Protocol {protocol_id} updated to: {'Compliant' if status else 'Non-Compliant'}"
        return f"Protocol ID {protocol_id} not found."

    # --- Long-Term Monitoring ---
    def add_long_term_record(self, station_id: str, date: str, data: Dict) -> str:
        """Add a record to the long-term monitoring database."""
        if station_id in self.sampling_stations:
            record_id = f"LTM{self.next_record_id}"
            self.next_record_id += 1
            self.long_term_monitoring[record_id] = {
                "station_id": station_id,
                "date": date,
                "data": data
            }
            self._log_activity("long_term_record_added", {
                "record_id": record_id,
                "station_id": station_id,
                "date": date
            })
            return f"Long-Term Monitoring Record added with ID: {record_id}"
        return f"Station ID {station_id} not found."

    # --- Environmental Impact Assessment ---
    def create_env_impact_assessment(self, project: str, stations: List[str]) -> str:
        """Create a new Environmental Impact Assessment (EIA) project."""
        assessment_id = f"EIA{self.next_assessment_id}"
        self.next_assessment_id += 1
        self.environmental_assessments[assessment_id] = {
            "project": project,
            "stations": stations,
            "samples": [],
            "findings": []
        }
        self._log_activity("env_impact_assessment_created", {
            "assessment_id": assessment_id,
            "project": project
        })
        return f"Environmental Impact Assessment for '{project}' created with ID: {assessment_id}"

    def add_sample_to_assessment(self, assessment_id: str, sample_id: str) -> str:
        """Add a sample to an Environmental Impact Assessment."""
        if assessment_id in self.environmental_assessments:
            self.environmental_assessments[assessment_id]["samples"].append(sample_id)
            self._log_activity("sample_added_to_assessment", {
                "assessment_id": assessment_id,
                "sample_id": sample_id
            })
            return f"Sample {sample_id} added to Assessment {assessment_id}"
        return f"Assessment ID {assessment_id} not found."

    def add_finding(self, assessment_id: str, finding: str) -> str:
        """Add a finding to an Environmental Impact Assessment."""
        if assessment_id in self.environmental_assessments:
            self.environmental_assessments[assessment_id]["findings"].append(finding)
            self._log_activity("finding_added", {
                "assessment_id": assessment_id,
                "finding": finding
            })
            return f"Finding added to Assessment {assessment_id}"
        return f"Assessment ID {assessment_id} not found."

    # --- Socio-Environmental Questionnaires ---
    def create_questionnaire(self, title: str, questions: List[str]) -> str:
        """Create a new socio-environmental questionnaire."""
        questionnaire_id = f"Q{self.next_questionnaire_id}"
        self.next_questionnaire_id += 1
        self.questionnaires[questionnaire_id] = {
            "title": title,
            "questions": questions,
            "responses": []
        }
        self._log_activity("questionnaire_created", {
            "questionnaire_id": questionnaire_id,
            "title": title
        })
        return f"Questionnaire '{title}' created with ID: {questionnaire_id}"

    def record_response(self, questionnaire_id: str, respondent_id: str, respondent_type: str, responses: Dict[str, Union[str, int, float]]) -> str:
        """Record a response to a questionnaire."""
        if questionnaire_id in self.questionnaires:
            response = QuestionnaireResponse(
                respondent_id=respondent_id,
                respondent_type=respondent_type,
                responses=responses,
                timestamp=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            )
            self.questionnaires[questionnaire_id]["responses"].append(response)
            self._log_activity("response_recorded", {
                "questionnaire_id": questionnaire_id,
                "respondent_id": respondent_id,
                "respondent_type": respondent_type
            })
            return f"Response recorded for Questionnaire {questionnaire_id} from {respondent_type} {respondent_id}"
        return f"Questionnaire ID {questionnaire_id} not found."

    # --- Audit Logging ---
    def _log_activity(self, action: str, details: Dict) -> None:
        """Log an activity to the audit trail."""
        log_entry = {
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "action": action,
            "details": details
        }
        self.audit_logs.append(log_entry)

    def get_audit_logs(self) -> List[Dict]:
        """Retrieve all audit logs."""
        return self.audit_logs

    # --- Reporting ---
    def generate_field_sampling_report(self, event_id: str) -> Dict:
        """Generate a report for a field sampling event."""
        if event_id in self.field_sampling_events:
            event = self.field_sampling_events[event_id]
            report = {
                "event_id": event_id,
                "date": event["date"],
                "team": event["team"],
                "stations": [
                    {
                        "station_id": sid,
                        "name": self.sampling_stations[sid].name,
                        "latitude": self.sampling_stations[sid].latitude,
                        "longitude": self.sampling_stations[sid].longitude,
                        "water_samples": [
                            ws for ws in self.water_samples.values()
                            if ws["event_id"] == event_id and ws["station_id"] == sid
                        ],
                        "sediment_samples": [
                            ss for ss in self.sediment_samples.values()
                            if ss["event_id"] == event_id and ss["station_id"] == sid
                        ],
                        "plankton_samples": [
                            ps for ps in self.plankton_samples.values()
                            if ps["event_id"] == event_id and ps["station_id"] == sid
                        ],
                        "physiochemical_measurements": [
                            pm for pm in self.physiochemical_measurements.values()
                            if pm["event_id"] == event_id and pm["station_id"] == sid
                        ]
                    }
                    for sid in event["stations"]
                ],
                "notes": event["notes"]
            }
            return report
        return {"error": "Event ID not found"}

    def generate_biodiversity_report(self, station_id: str) -> Dict:
        """Generate a biodiversity report for a sampling station."""
        if station_id in self.sampling_stations:
            report = {
                "station_id": station_id,
                "name": self.sampling_stations[station_id].name,
                "location": (self.sampling_stations[station_id].latitude, self.sampling_stations[station_id].longitude),
                "plankton_samples": [
                    ps for ps in self.plankton_samples.values()
                    if ps["station_id"] == station_id
                ],
                "sediment_samples": [
                    ss for ss in self.sediment_samples.values()
                    if ss["station_id"] == station_id
                ],
                "biodiversity_data": [
                    bd for bd in self.biodiversity_data.values()
                    if bd["sample_id"] in [ps["sample_id"] for ps in self.plankton_samples.values() if ps["station_id"] == station_id] or
                       bd["sample_id"] in [ss["sample_id"] for ss in self.sediment_samples.values() if ss["station_id"] == station_id]
                ]
            }
            return report
        return {"error": "Station ID not found"}

    def generate_env_impact_report(self, assessment_id: str) -> Dict:
        """Generate a report for an Environmental Impact Assessment."""
        if assessment_id in self.environmental_assessments:
            assessment = self.environmental_assessments[assessment_id]
            report = {
                "assessment_id": assessment_id,
                "project": assessment["project"],
                "stations": [
                    {
                        "station_id": sid,
                        "name": self.sampling_stations[sid].name
                    }
                    for sid in assessment["stations"]
                ],
                "samples": [
                    {
                        "sample_id": sid,
                        "type": self.water_samples[sid]["type"] if sid in self.water_samples else
                               self.sediment_samples[sid]["type"] if sid in self.sediment_samples else
                               self.plankton_samples[sid]["type"],
                        "station_id": self.water_samples[sid]["station_id"] if sid in self.water_samples else
                                       self.sediment_samples[sid]["station_id"] if sid in self.sediment_samples else
                                       self.plankton_samples[sid]["station_id"]
                    }
                    for sid in assessment["samples"]
                ],
                "findings": assessment["findings"]
            }
            return report
        return {"error": "Assessment ID not found"}

    def generate_questionnaire_report(self, questionnaire_id: str) -> Dict:
        """Generate a report summarizing questionnaire responses."""
        if questionnaire_id in self.questionnaires:
            questionnaire = self.questionnaires[questionnaire_id]
            report = {
                "questionnaire_id": questionnaire_id,
                "title": questionnaire["title"],
                "questions": questionnaire["questions"],
                "response_count": len(questionnaire["responses"]),
                "responses_by_type": {
                    "Residents": len([r for r in questionnaire["responses"] if r.respondent_type == "Resident"]),
                    "Students": len([r for r in questionnaire["responses"] if r.respondent_type == "Student"])
                },
                "summary_statistics": self._calculate_response_statistics(questionnaire["responses"])
            }
            return report
        return {"error": "Questionnaire ID not found"}

    def _calculate_response_statistics(self, responses: List[QuestionnaireResponse]) -> Dict:
        """Calculate summary statistics for questionnaire responses."""
        if not responses:
            return {}

        # Example: Calculate average for numeric responses
        numeric_questions = {}
        for response in responses:
            for question, answer in response.responses.items():
                if isinstance(answer, (int, float)):
                    if question not in numeric_questions:
                        numeric_questions[question] = []
                    numeric_questions[question].append(answer)

        stats = {}
        for question, values in numeric_questions.items():
            stats[question] = {
                "mean": statistics.mean(values),
                "median": statistics.median(values),
                "min": min(values),
                "max": max(values),
                "count": len(values)
            }

        return stats

# --- Example Usage ---
if __name__ == "__main__":
    lab = FreshwaterEcologyLab()

    # Record a field sampling event
    print("=== Field Sampling Event ===")
    print(lab.record_field_sampling_event("2023-08-15", ["Alice", "Bob"], ["ST1", "ST2", "ST3"], "Clear weather, calm waters"))

    # Collect samples from stations
    print("\n=== Sample Collection ===")
    print(lab.collect_water_sample("EVENT1", "ST1", ["pH", "dissolved_oxygen", "conductivity", "temperature"]))
    print(lab.collect_sediment_sample("EVENT1", "ST1", 0.5, "Fine-grained, dark color"))
    print(lab.collect_plankton_sample("EVENT1", "ST1", "Zooplankton"))
    print(lab.collect_water_sample("EVENT1", "ST2", ["pH", "dissolved_oxygen"]))
    print(lab.collect_plankton_sample("EVENT1", "ST2", "Zooplankton"))

    # Measure physiochemical parameters
    print("\n=== Physiochemical Measurements ===")
    print(lab.measure_physiochemical_parameters("EVENT1", "ST1", {
        "pH": 7.2,
        "dissolved_oxygen": 6.8,
        "conductivity": 450,
        "temperature": 28.5,
        "air_temperature": 32.0
    }))
    print(lab.measure_physiochemical_parameters("EVENT1", "ST2", {
        "pH": 6.9,
        "dissolved_oxygen": 5.2
    }))

    # Identify and enumerate organisms in samples
    print("\n=== Organism Identification ===")
    print(lab.identify_and_enumerate_organisms("P1", ["ZP1", "ZP2", "ZP3"], [120, 80, 200]))
    print(lab.identify_and_enumerate_organisms("P2", ["ZP1", "ZP3"], [90, 150]))

    # Calculate biodiversity indices
    print("\n=== Biodiversity Assessment ===")
    print(lab.calculate_biodiversity("P1"))
    print(lab.calculate_biodiversity("P2"))

    # Add long-term monitoring records
    print("\n=== Long-Term Monitoring ===")
    print(lab.add_long_term_record("ST1", "2023-08-15", {
        "pH": 7.2,
        "dissolved_oxygen": 6.8,
        "zooplankton_abundance": 400
    }))

    # Create and manage an Environmental Impact Assessment
    print("\n=== Environmental Impact Assessment ===")
    print(lab.create_env_impact_assessment("Link Bridge Construction", ["ST1", "ST2", "ST3"]))
    print(lab.add_sample_to_assessment("EIA1", "W1"))
    print(lab.add_sample_to_assessment("EIA1", "P1"))
    print(lab.add_finding("EIA1", "Elevated chloride levels detected near ST1"))
    print(lab.add_finding("EIA1", "Reduced zooplankton diversity at ST2"))

    # Create and administer questionnaires
    print("\n=== Socio-Environmental Questionnaires ===")
    print(lab.create_questionnaire("Water Resource Usage Survey", [
        "How often do you use water from the Ogun River?",
        "What are your primary concerns about the river's ecological health?",
        "Have you noticed any changes in water quality in the past year?"
    ]))
    print(lab.record_response("Q1", "RES1", "Resident", {
        "How often do you use water from the Ogun River?": "Daily",
        "What are your primary concerns about the river's ecological health?": "Pollution from industrial discharge",
        "Have you noticed any changes in water quality in the past year?": "Yes, more algae"
    }))
    print(lab.record_response("Q1", "STU1", "Student", {
        "How often do you use water from the Ogun River?": "Weekly",
        "What are your primary concerns about the river's ecological health?": "Loss of biodiversity",
        "Have you noticed any changes in water quality in the past year?": "No"
    }))

    # Generate reports
    print("\n=== Field Sampling Report ===")
    sampling_report = lab.generate_field_sampling_report("EVENT1")
    for key, value in sampling_report.items():
        print(f"{key}: {value}")

    print("\n=== Biodiversity Report for Station 1 ===")
    biodiversity_report = lab.generate_biodiversity_report("ST1")
    for key, value in biodiversity_report.items():
        print(f"{key}: {value}")

    print("\n=== Environmental Impact Assessment Report ===")
    eia_report = lab.generate_env_impact_report("EIA1")
    for key, value in eia_report.items():
        print(f"{key}: {value}")

    print("\n=== Questionnaire Report ===")
    questionnaire_report = lab.generate_questionnaire_report("Q1")
    for key, value in questionnaire_report.items():
        print(f"{key}: {value}")
