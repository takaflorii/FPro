def filter_emails_by_domain(emails, domain):
    return list(filter(lambda email: email.split('@')[1] == domain, emails))