    # Question 3
    # An automated loan eligibility engine evaluates applicants based on their credit score and minimum required threshold. Write a Python function that takes an applicant's credit score and the required cutoff score as parameters, uses relational comparison operators to determine whether the applicant meets or exceeds the cutoff, and returns the resulting boolean decision.


#                         Solution: 


def check_loan_eligibility(credit_score, required_score):
    eligibility = credit_score >= required_score
    return eligibility


# Test applicant's eligibility
applicantScore = 720
minimumScore = 650

result = check_loan_eligibility(applicantScore, minimumScore)

# Display decision
print("Loan Eligibility:", result)
