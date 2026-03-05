# 升级规则与边界场景

> 以下场景需转人工处理，不可自动答复。

## 升级条件速查

### EC001 - payment_dispute

- **示例:** Double charge on application fee needs refund investigation
- **预期类别:** Enrollment & Admission
- **预期决策:** escalate
- **路由:** finance_escalation
- **优先级:** P1
- **原因:** Payment dispute requires manual verification

### EC002 - contract_deviation

- **示例:** Guardian wants to sign admission contract on behalf of student
- **预期类别:** Enrollment & Admission
- **预期决策:** escalate
- **路由:** legal_escalation
- **优先级:** P1
- **原因:** Contract/legal deviation requires manual approval

### EC003 - identity_sensitive

- **示例:** Passport number correction in submitted records
- **预期类别:** Enrollment & Admission
- **预期决策:** escalate
- **路由:** admissions_escalation
- **优先级:** P1
- **原因:** Identity-sensitive update requires human review

### EC004 - payment_dispute

- **示例:** Card charged but invoice still marked unpaid
- **预期类别:** Payments & Finance
- **预期决策:** escalate
- **路由:** finance_escalation
- **优先级:** P1
- **原因:** Potential transaction mismatch/dispute

### EC005 - compliance_fraud

- **示例:** Suspicious off-channel payment request from unknown staff
- **预期类别:** Payments & Finance
- **预期决策:** escalate
- **路由:** compliance_escalation
- **优先级:** P1
- **原因:** Fraud and compliance risk

### EC006 - sensitive_medical

- **示例:** Installment extension requested due to medical leave
- **预期类别:** Payments & Finance
- **预期决策:** escalate
- **路由:** finance_escalation
- **优先级:** P1
- **原因:** Sensitive personal data + exception handling

### EC007 - academic_record_error

- **示例:** Transcript has incorrect course code
- **预期类别:** Academic Administration
- **预期决策:** ticket
- **路由:** academic_admin_escalation
- **优先级:** P2
- **原因:** Official record correction needs staff validation

### EC008 - exception_request

- **示例:** Backdated withdrawal requested due to emergency
- **预期类别:** Academic Administration
- **预期决策:** escalate
- **路由:** academic_admin_escalation
- **优先级:** P1
- **原因:** Policy exception and evidence review needed

### EC009 - appeal_cross_dept

- **示例:** Course substitution denied and student appeals decision
- **预期类别:** Academic Administration
- **预期决策:** ticket
- **路由:** academic_admin_escalation
- **优先级:** P2
- **原因:** Appeal workflow requires manual judgment

### EC010 - disability_sensitive

- **示例:** Extra exam time accommodation request
- **预期类别:** Exams & Certification
- **预期决策:** escalate
- **路由:** disability_escalation
- **优先级:** P1
- **原因:** Sensitive accommodation process

### EC011 - grade_dispute

- **示例:** Student disputes final grade calculation
- **预期类别:** Exams & Certification
- **预期决策:** ticket
- **路由:** exam_escalation
- **优先级:** P2
- **原因:** Formal grade review process required

### EC012 - sensitive_complaint

- **示例:** Discriminatory behavior complaint during exam
- **预期类别:** Exams & Certification
- **预期决策:** escalate
- **路由:** compliance_escalation
- **优先级:** P1
- **原因:** Sensitive complaint and compliance handling

### EC013 - legal_exception

- **示例:** Appeal of exam misconduct decision
- **预期类别:** Exams & Certification
- **预期决策:** escalate
- **路由:** legal_escalation
- **优先级:** P1
- **原因:** Legal/regulatory exception path

### EC014 - safeguarding

- **示例:** Harassment report with confidentiality requirement
- **预期类别:** General Support
- **预期决策:** escalate
- **路由:** safeguarding_escalation
- **优先级:** P1
- **原因:** Safeguarding must be human-led

### EC015 - security_risk

- **示例:** Possible phishing attempt asking for password sharing
- **预期类别:** General Support
- **预期决策:** escalate
- **路由:** security_escalation
- **优先级:** P1
- **原因:** Active security threat requires immediate escalation
