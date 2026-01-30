# sod_analyzer.py
from collections import defaultdict
from itertools import combinations
import pandas as pd
from SOD_Rules import SOD_RULES

class SODAnalyzer:
    def __init__(self, mappings_file):
        self.sod_conflicts = SOD_RULES
        
        # privilege_id -> set of activity_names
        self.privilege_activities = defaultdict(set)
        
        # role_name -> set of privilege_ids
        self.role_privileges = defaultdict(set)
        
        # persona_name -> set of role_names (current state)
        self.persona_roles = defaultdict(set)
        
        self._load_mappings(mappings_file)
    
    def _load_mappings(self, file_path):
        """Load the Excel mappings"""
        # Activity -> Privileges (790 mappings)
        df_act_priv = pd.read_excel("SOD_Mappings.xlsx", sheet_name='Activity-Privilege')
        for _, row in df_act_priv.iterrows():
            privilege = row['Privilege']
            activity = row['Activity']
            self.privilege_activities[privilege].add(activity)
        
        # Role -> Privileges
        df_role_priv = pd.read_excel("SOD_Mappings.xlsx", sheet_name='Role-Privilege')
        for _, row in df_role_priv.iterrows():
            role = row['Role']
            privilege = row['Privilege']
            self.role_privileges[role].add(privilege)
        
        # Persona -> Roles (current assignments)
        df_persona_roles = pd.read_excel("SOD_Mappings.xlsx", sheet_name='Persona-Role')
        for _, row in df_persona_roles.iterrows():
            persona = row['Persona']
            role = row['Role']
            self.persona_roles[persona].add(role)
    
    def analyze_access_request(self, persona_name, proposed_roles):
        """
        Main analysis function for ad-hoc SOD check
        
        Args:
            persona_name: Name of the persona
            proposed_roles: List of role names to be added
            
        Returns:
            List of violation dictionaries
        """
        # 1. Get all roles (current + proposed)
        current_roles = self.persona_roles.get(persona_name, set())
        all_roles = current_roles | set(proposed_roles)
        
        # 2. Roll up all privileges from all roles
        all_privileges = set()
        for role in all_roles:
            all_privileges.update(self.role_privileges.get(role, set()))
        
        # 3. Roll up all activities from all privileges
        all_activities = set()
        for privilege in all_privileges:
            all_activities.update(self.privilege_activities.get(privilege, set()))
        
        # 4. Check every pair of activities for SOD conflicts
        violations = []
        for act1, act2 in combinations(all_activities, 2):
            conflict_pair = frozenset([act1, act2])
            if conflict_pair in self.sod_conflicts:
                # Found a violation - now trace it back
                violation = {
                    'activities': (act1, act2),
                    'trace': self._trace_conflict_to_roles(act1, act2, all_roles)
                }
                violations.append(violation)
        
        return violations
    
    def _trace_conflict_to_roles(self, act1, act2, roles):
        """
        Trace which roles are causing the conflict
        
        Returns structure showing the path: Activity -> Privilege -> Role
        """
        trace = {
            act1: {'privileges': set(), 'roles': set()},
            act2: {'privileges': set(), 'roles': set()}
        }
        
        # For each activity, find which privileges grant it
        for activity in [act1, act2]:
            for privilege, activities in self.privilege_activities.items():
                if activity in activities:
                    trace[activity]['privileges'].add(privilege)
                    
                    # For each privilege, find which roles have it
                    for role in roles:
                        if privilege in self.role_privileges.get(role, set()):
                            trace[activity]['roles'].add(role)
        
        return trace
    
    def format_violations(self, violations):
        """Pretty print violations for reporting"""
        if not violations:
            return "No SOD conflicts found"
        
        report = f"Found {len(violations)} SOD conflict(s):\n\n"
        
        for i, v in enumerate(violations, 1):
            act1, act2 = v['activities']
            trace = v['trace']
            
            report += f"{i}. CONFLICT: '{act1}' ↔ '{act2}'\n"
            report += f"   └─ {act1}:\n"
            report += f"      Roles: {', '.join(trace[act1]['roles'])}\n"
            report += f"   └─ {act2}:\n"
            report += f"      Roles: {', '.join(trace[act2]['roles'])}\n\n"
        
        return report
    


