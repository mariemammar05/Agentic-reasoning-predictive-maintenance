from dataclasses import dataclass, asdict
from typing import Dict, List, Any
from datetime import datetime
import numpy as np

@dataclass
class AgentResponse:
    agent_name: str
    timestamp: str
    analysis: Dict[str, Any]
    confidence: float
    recommendations: List[str]
    def to_dict(self):
        return asdict(self)

class DataAnalystAgent:
    def __init__(self):
        self.name = "Data Analyst Agent"
        self.thresholds = {
            'air_temp_K': (295, 305),
            'process_temp_K': (305, 315),
            'rotational_speed_rpm': (1200, 1800),
            'torque_Nm': (30, 50),
            'tool_wear_min': (0, 200)
        }
    def analyze(self, equipment_data: Dict) -> AgentResponse:
        anomalies = []
        severity_score = 0
        for param, (min_val, max_val) in self.thresholds.items():
            if param in equipment_data:
                value = equipment_data[param]
                if value < min_val:
                    deviation = ((min_val - value) / min_val) * 100
                    anomalies.append(f"{param}: {value} (below threshold by {deviation:.1f}%)")
                    severity_score += deviation
                elif value > max_val:
                    deviation = ((value - max_val) / max_val) * 100
                    anomalies.append(f"{param}: {value} (above threshold by {deviation:.1f}%)")
                    severity_score += deviation
        if equipment_data.get('age_years', 0) > 5:
            severity_score += 10
            anomalies.append(f"Equipment age: {equipment_data['age_years']} years (high wear risk)")
        if equipment_data.get('last_maintenance_days', 0) > 180:
            severity_score += 15
            anomalies.append(f"Maintenance overdue: {equipment_data['last_maintenance_days']} days")
        confidence = min(0.95, 0.5 + (len(anomalies) * 0.1))
        analysis = {
            'anomalies_detected': len(anomalies),
            'anomaly_details': anomalies,
            'severity_score': round(severity_score, 2),
            'parameters_checked': len(self.thresholds)
        }
        recommendations = []
        if severity_score > 50:
            recommendations.append("Immediate inspection required")
        elif severity_score > 25:
            recommendations.append("Schedule maintenance within 7 days")
        else:
            recommendations.append("Continue monitoring")
        return AgentResponse(
            agent_name=self.name,
            timestamp=datetime.now().isoformat(),
            analysis=analysis,
            confidence=confidence,
            recommendations=recommendations
        )

class DomainExpertAgent:
    def __init__(self):
        self.name = "Domain Expert Agent"
        self.expertise = {
            'Compressor': {
                'critical_params': ['air_temp_K', 'rotational_speed_rpm'],
                'common_failures': ['Heat Dissipation Failure', 'Overstrain Failure'],
                'maintenance_interval_days': 90
            },
            'Pump': {
                'critical_params': ['torque_Nm', 'process_temp_K'],
                'common_failures': ['Tool Wear Failure', 'Power Failure'],
                'maintenance_interval_days': 120
            },
            'Motor': {
                'critical_params': ['rotational_speed_rpm', 'torque_Nm'],
                'common_failures': ['Power Failure', 'Overstrain Failure'],
                'maintenance_interval_days': 150
            }
        }
    def analyze(self, equipment_data: Dict, data_analyst_result: AgentResponse) -> AgentResponse:
        equipment_type = equipment_data.get('equipment_type', 'Unknown')
        issue_desc = equipment_data.get('issue_description', '')
        if equipment_type not in self.expertise:
            equipment_type = 'Pump'
        expert_knowledge = self.expertise[equipment_type]
        risk_factors = []
        risk_score = 0
        for common_failure in expert_knowledge['common_failures']:
            if common_failure.lower() in issue_desc.lower():
                risk_factors.append(f"Known failure pattern: {common_failure}")
                risk_score += 20
        last_maint = equipment_data.get('last_maintenance_days', 0)
        if last_maint > expert_knowledge['maintenance_interval_days']:
            overdue = last_maint - expert_knowledge['maintenance_interval_days']
            risk_factors.append(f"Maintenance overdue by {overdue} days")
            risk_score += min(30, overdue / 10)
        anomalies = data_analyst_result.analysis.get('anomaly_details', [])
        for param in expert_knowledge['critical_params']:
            if any(param in anomaly for anomaly in anomalies):
                risk_factors.append(f"Critical parameter affected: {param}")
                risk_score += 15
        analysis = {
            'equipment_type': equipment_type,
            'risk_factors': risk_factors,
            'risk_score': round(risk_score, 2),
            'expected_maintenance_interval': expert_knowledge['maintenance_interval_days'],
            'common_failure_match': any(cf.lower() in issue_desc.lower()
                                        for cf in expert_knowledge['common_failures'])
        }
        recommendations = []
        if risk_score > 50:
            recommendations.append(f"CRITICAL: {equipment_type} requires immediate expert inspection")
            recommendations.append("Prepare replacement parts")
        elif risk_score > 25:
            recommendations.append(f"Schedule specialized {equipment_type} maintenance")
        else:
            recommendations.append("Standard maintenance protocol sufficient")
        confidence = 0.8 if analysis['common_failure_match'] else 0.6
        return AgentResponse(
            agent_name=self.name,
            timestamp=datetime.now().isoformat(),
            analysis=analysis,
            confidence=confidence,
            recommendations=recommendations
        )

class PlannerAgent:
    def __init__(self):
        self.name = "Planner Agent"
    def analyze(self, equipment_data: Dict,
                data_result: AgentResponse,
                expert_result: AgentResponse) -> AgentResponse:
        data_score = data_result.analysis.get('severity_score', 0)
        expert_score = expert_result.analysis.get('risk_score', 0)
        combined_score = (data_score + expert_score) / 2
        if combined_score > 60:
            priority = "CRITICAL"; timeline = "0-4 hours"
        elif combined_score > 40:
            priority = "HIGH"; timeline = "24-48 hours"
        elif combined_score > 20:
            priority = "MEDIUM"; timeline = "3-7 days"
        else:
            priority = "LOW"; timeline = "30 days"
        action_plan = {
            'immediate_actions': [],
            'short_term_actions': [],
            'long_term_actions': [],
            'resources_needed': [],
            'estimated_downtime_hours': 0
        }
        if priority == "CRITICAL":
            action_plan['immediate_actions'] = [
                "Stop equipment operation", "Isolate affected system",
                "Contact emergency maintenance team", "Prepare diagnostic equipment"
            ]
            action_plan['resources_needed'] = ["Emergency crew", "Spare parts", "Diagnostic tools"]
            action_plan['estimated_downtime_hours'] = 8
        elif priority == "HIGH":
            action_plan['immediate_actions'] = [
                "Reduce operating load to 50%", "Increase monitoring frequency"
            ]
            action_plan['short_term_actions'] = [
                "Schedule inspection within 48h", "Order replacement parts", "Prepare maintenance procedure"
            ]
            action_plan['resources_needed'] = ["Maintenance team", "Inspection tools"]
            action_plan['estimated_downtime_hours'] = 4
        elif priority == "MEDIUM":
            action_plan['short_term_actions'] = [
                "Schedule maintenance window", "Perform detailed inspection", "Update maintenance logs"
            ]
            action_plan['long_term_actions'] = [
                "Review maintenance schedule", "Consider preventive upgrades"
            ]
            action_plan['resources_needed'] = ["Standard maintenance crew"]
            action_plan['estimated_downtime_hours'] = 2
        else:
            action_plan['long_term_actions'] = [
                "Include in next scheduled maintenance", "Continue routine monitoring"
            ]
            action_plan['resources_needed'] = ["Routine crew"]
            action_plan['estimated_downtime_hours'] = 1
        analysis = {
            'priority': priority,
            'timeline': timeline,
            'combined_severity_score': round(combined_score, 2),
            'action_plan': action_plan
        }
        recommendations = [
            f"Priority: {priority}",
            f"Execute within: {timeline}",
            f"Estimated downtime: {action_plan['estimated_downtime_hours']} hours"
        ]
        return AgentResponse(
            agent_name=self.name,
            timestamp=datetime.now().isoformat(),
            analysis=analysis,
            confidence=0.85,
            recommendations=recommendations
        )

class ValidatorAgent:
    def __init__(self):
        self.name = "Validator Agent"
    def analyze(self, equipment_data: Dict,
                all_results: List[AgentResponse]) -> AgentResponse:
        validation_checks = {
            'confidence_consistency': False,
            'recommendation_alignment': False,
            'severity_coherence': False,
            'data_completeness': False
        }
        issues_found = []
        confidences = [r.confidence for r in all_results]
        avg_confidence = float(np.mean(confidences)) if confidences else 0.0
        validation_checks['confidence_consistency'] = avg_confidence > 0.6
        if avg_confidence < 0.5:
            issues_found.append("Low average confidence across agents")
        all_recommendations = []
        for result in all_results:
            all_recommendations.extend(result.recommendations)
        critical_count = sum(1 for r in all_recommendations if ('CRITICAL' in r) or ('immediate' in r.lower()))
        validation_checks['recommendation_alignment'] = critical_count == 0 or critical_count >= 2
        if critical_count == 1:
            issues_found.append("Mixed severity signals - needs review")
        scores = []
        for result in all_results:
            if 'severity_score' in result.analysis:
                scores.append(result.analysis['severity_score'])
            if 'risk_score' in result.analysis:
                scores.append(result.analysis['risk_score'])
        if scores:
            score_std = float(np.std(scores))
            validation_checks['severity_coherence'] = score_std < 30
            if score_std > 50:
                issues_found.append(f"High variance in severity scores (std: {score_std:.1f})")
        required_fields = ['equipment_id', 'equipment_type', 'issue_description']
        missing_fields = [f for f in required_fields if f not in equipment_data or not equipment_data[f]]
        validation_checks['data_completeness'] = len(missing_fields) == 0
        if missing_fields:
            issues_found.append(f"Missing data fields: {', '.join(missing_fields)}")
        validation_passed = sum(1 for v in validation_checks.values() if v) >= 3
        analysis = {
            'validation_checks': validation_checks,
            'checks_passed': sum(1 for v in validation_checks.values() if v),
            'checks_total': len(validation_checks),
            'issues_found': issues_found,
            'average_confidence': round(avg_confidence, 3),
            'validation_passed': validation_passed
        }
        recommendations = []
        if validation_passed:
            recommendations.append("Analysis validated - proceed with recommendations")
        else:
            recommendations.append("CAUTION: Inconsistencies detected - human review recommended")
            recommendations.extend([f"Issue: {issue}" for issue in issues_found])
        return AgentResponse(
            agent_name=self.name,
            timestamp=datetime.now().isoformat(),
            analysis=analysis,
            confidence=0.9 if validation_passed else 0.5,
            recommendations=recommendations
        )

class MaintenanceOrchestrator:
    def __init__(self):
        self.data_analyst = DataAnalystAgent()
        self.domain_expert = DomainExpertAgent()
        self.planner = PlannerAgent()
        self.validator = ValidatorAgent()
    def process_equipment(self, equipment_data: Dict) -> Dict:
        results = {
            'equipment_id': equipment_data.get('equipment_id', 'Unknown'),
            'timestamp': datetime.now().isoformat(),
            'agent_results': {},
            'final_decision': {}
        }
        data_result = self.data_analyst.analyze(equipment_data)
        results['agent_results']['data_analyst'] = data_result.to_dict()
        expert_result = self.domain_expert.analyze(equipment_data, data_result)
        results['agent_results']['domain_expert'] = expert_result.to_dict()
        planner_result = self.planner.analyze(equipment_data, data_result, expert_result)
        results['agent_results']['planner'] = planner_result.to_dict()
        validator_result = self.validator.analyze(
            equipment_data, [data_result, expert_result, planner_result]
        )
        results['agent_results']['validator'] = validator_result.to_dict()
        results['final_decision'] = {
            'severity': planner_result.analysis['priority'],
            'timeline': planner_result.analysis['timeline'],
            'action_plan': planner_result.analysis['action_plan'],
            'validated': validator_result.analysis['validation_passed'],
            'overall_confidence': validator_result.analysis['average_confidence'],
            'consolidated_recommendations': self._consolidate_recommendations([
                data_result, expert_result, planner_result, validator_result
            ])
        }
        return results
    def _consolidate_recommendations(self, agent_results: List[AgentResponse]) -> List[str]:
        all_recs = []
        for result in agent_results:
            all_recs.extend(result.recommendations)
        unique_recs = list(dict.fromkeys(all_recs))
        critical = [r for r in unique_recs if ('CRITICAL' in r) or ('immediate' in r.lower())]
        high = [r for r in unique_recs if ('HIGH' in r) or ('urgent' in r.lower())]
        normal = [r for r in unique_recs if r not in critical and r not in high]
        return critical + high + normal