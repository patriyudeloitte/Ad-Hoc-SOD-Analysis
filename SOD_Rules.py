# sod_rules.py

SOD_RULES = {
    # General Ledger conflicts
    frozenset(['Set Up General Ledger', 'Enter/Modify Journal']),
    frozenset(['Enter/Modify Journal', 'Open/Close General Ledger Period']),
    frozenset(['Enter/Modify Journal', 'Post Journal']),
    frozenset(['Set Up Fusion Accounting Hub', 'Subledger Journal Processing']),
    
    # Purchasing conflicts
    frozenset(['Enter/Modify Purchase Orders', 'Set Up Purchasing']),
    frozenset(['Create/Modify Suppliers', 'Enter/Modify Purchase Orders']),
    frozenset(['Enter/Modify Purchase Orders', 'Enter Goods Receipt']),
    frozenset(['Enter/Modify Procurement Requisition', 'Enter/Modify Purchase Orders']),
    frozenset(['Enter/Modify Accounts Payable Invoice', 'Enter/Modify Procurement Requisition']),
    frozenset(['Enter/Modify Payment', 'Enter/Modify Purchase Orders']),
    frozenset(['Enter/Modify Purchase Orders', 'Enter/Modify Accounts Payable Invoice']),
    
    # Fixed Assets conflicts
    frozenset(['Set Up Fixed Assets', 'Enter/Modify Asset Transaction']),
    frozenset(['Set Up Fixed Assets', 'Run Depreciation']),
    frozenset(['Enter/Modify Asset Transaction', 'Run Depreciation']),
    frozenset(['Enter/Modify Asset Transaction', 'Perform Retirement']),
    frozenset(['Enter/Modify Asset Transaction', 'Post Mass Asset Transaction']),
    
    # Cash Management conflicts
    frozenset(['Set Up Cash Management', 'Perform Cash Management Transaction']),
    frozenset(['Enter/Modify Payment', 'Reconcile Cash Accounts']),
    frozenset(['Reconcile Cash Accounts', 'Enter/Modify Journal']),
    
    # Accounts Payable conflicts
    frozenset(['Set Up Accounts Payable', 'Enter/Modify Payment']),
    frozenset(['Set Up Accounts Payable', 'Enter/Modify/Release Accounts Payable Invoice']),
    frozenset(['Enter/Modify Payment', 'Set Up Cash Management']),
    frozenset(['Enter/Modify Payment', 'Create/Modify Suppliers']),
    frozenset(['Enter/Modify/Release Accounts Payable Invoice', 'Create/Modify Suppliers']),
    frozenset(['Enter/Modify Accounts Payable Invoice', 'Release Accounts Payable Invoice Hold']),
    frozenset(['Enter/Modify/Release Accounts Payable Invoice', 'Enter/Modify Payment']),
    frozenset(['Enter/Modify/Release Accounts Payable Invoice', 'Enter/Modify Journal']),
    frozenset(['Enter/Modify/Release Accounts Payable Invoice', 'Open/Close Accounts Payable Period']),
    frozenset(['Enter/Modify Payment', 'Enter/Modify Journal']),
    frozenset(['Enter/Modify/Release Accounts Payable Invoice', 'Enter/Modify Purchase Orders']),
    frozenset(['Enter/Modify/Release Accounts Payable Invoice', 'Enter/Modify Procurement Requisition']),
    
    # System Administration conflicts
    frozenset(['Perform User Administration', 'Perform System Administration']),
    frozenset(['Perform Role Administration', 'Perform System Administration']),
    frozenset(['Perform User Administration', 'Perform Role Administration']),
    frozenset(['Perform User Administration', 'Perform Workflow Administration']),
    frozenset(['Maintain Audit Policies', 'Perform System Administration']),
    
    # AP Invoice Approval conflicts
    frozenset(['Set Up Accounts Payable', 'Force Approve Accounts Payable Invoice']),
    frozenset(['Enter/Modify/Release Accounts Payable Invoice', 'Force Approve Accounts Payable Invoice']),
    
    # Cross-module conflicts
    frozenset(['Administer Role and User Administration', 'Perform Business Transactions']),
    frozenset(['Enter/Modify/Release Accounts Payable Invoice', 'Enter/Modify Asset Transaction']),
    frozenset(['Enter/Modify Asset Transaction', 'Open/Close Fixed Assets Period']),
}