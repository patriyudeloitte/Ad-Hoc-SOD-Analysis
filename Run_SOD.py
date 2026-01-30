# run_sod_analysis.py
import sys
from SOD_Analysis import SODAnalyzer

def main():
    # Check arguments
    if len(sys.argv) < 3:
        print("Usage: python run_sod_analysis.py <persona_name> <role1> [role2] [role3] ...")
        print("\nNote: Use quotes around names with spaces")
        sys.exit(1)
    
    persona_name = sys.argv[1]
    proposed_roles = sys.argv[2:]
    
    print("="*70)
    print("Oracle SOD Ad-Hoc Analysis")
    print("="*70)
    
    # Initialize analyzer
    try:
        print("\nLoading mappings from SOD_Mappings.xlsx...")
        analyzer = SODAnalyzer('SOD_Mappings.xlsx')
        print(f"Loaded {len(analyzer.sod_conflicts)} SOD rules")
        print(f"Loaded {len(analyzer.role_privileges)} roles")
        print(f"Loaded {len(analyzer.privilege_activities)} privileges")
    except FileNotFoundError:
        print("ERROR: SOD_Mappings.xlsx not found")
        sys.exit(1)
    except Exception as e:
        print(f"ERROR loading mappings: {e}")
        sys.exit(1)
    
    # Show current state
    print(f"\n--- Analysis Request ---")
    print(f"Persona: {persona_name}")
    
    if persona_name in analyzer.persona_roles:
        current_roles = analyzer.persona_roles[persona_name]
        print(f"Current roles ({len(current_roles)}):")
        for role in sorted(current_roles):
            print(f"  • {role}")
    else:
        print("Current roles: (none - new persona)")
    
    print(f"\nProposed additions ({len(proposed_roles)}):")
    for role in proposed_roles:
        print(f"  + {role}")
    
    # Run analysis
    print(f"\nAnalyzing...")
    violations = analyzer.analyze_access_request(persona_name, proposed_roles)
    
    # Display results
    print("\n" + "="*70)
    print("RESULTS")
    print("="*70)
    print(analyzer.format_violations(violations))
    
    # Summary
    print("="*70)
    if violations:
        print(f"{len(violations)} SOD conflict(s) detected")
        sys.exit(1)  # Non-zero exit for failures
    else:
        print("No SOD conflicts detected")
        sys.exit(0)  # Zero exit for success

if __name__ == "__main__":
    main()