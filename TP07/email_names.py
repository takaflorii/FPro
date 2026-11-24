def extract_email_names(emails):
    return list(map(lambda email: email.split('@')[0], emails))