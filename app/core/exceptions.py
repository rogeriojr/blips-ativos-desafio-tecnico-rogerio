class DomainException(Exception):
    pass


class LeadNotFoundException(DomainException):
    pass


class ExternalServiceException(Exception):
    pass
